"""preview_pane の非同期読込ワーカー (_load_preview) のテスト。

フリーズ対策 (2026-05-29) で、X:(Dropbox) 上のファイルの stat/read を worker
スレッドへ逃がした。その worker 側の純 I/O 関数 `_load_preview` が、拡張子と
ファイル状態から正しい `_LoadResult.kind` と中身を返すことを確認する。

QImage を使うため offscreen の QGuiApplication を 1 つ用意する (表示はしない)。
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PySide6.QtGui import QGuiApplication  # noqa: E402

from src.ui.preview_pane import _load_preview  # noqa: E402

# QImage 生成のため最低限の Application を 1 度だけ作る (offscreen)。
_app = QGuiApplication.instance() or QGuiApplication([])


def test_missing_file_returns_missing(tmp_path):
    r = _load_preview(tmp_path / "does_not_exist.pdf", 1)
    assert r.kind == "missing"
    assert r.seq == 1


def test_directory_returns_missing(tmp_path):
    # ディレクトリは「通常ファイルでない」ので missing 扱い
    r = _load_preview(tmp_path, 2)
    assert r.kind == "missing"


def test_pdf_reads_bytes(tmp_path):
    f = tmp_path / "doc.pdf"
    f.write_bytes(b"%PDF-1.4 dummy bytes")
    r = _load_preview(f, 3)
    assert r.kind == "pdf"
    assert r.pdf_bytes == b"%PDF-1.4 dummy bytes"
    assert r.size == len(b"%PDF-1.4 dummy bytes")
    assert r.seq == 3


def test_text_reads_text(tmp_path):
    f = tmp_path / "memo.txt"
    # 改行は OS で \n / \r\n が変わりうるので、本文の有無で検証する
    f.write_bytes("こんにちは\nworld".encode("utf-8"))
    r = _load_preview(f, 4)
    assert r.kind == "text"
    assert r.text == "こんにちは\nworld"
    assert r.truncated is False


def test_json_kind(tmp_path):
    f = tmp_path / "data.json"
    f.write_text('{"a": 1}', encoding="utf-8")
    r = _load_preview(f, 5)
    assert r.kind == "json"
    assert r.text == '{"a": 1}'


def test_kphoto_treated_as_json(tmp_path):
    # K-SystemZ サブアプリの保存形式 (.kphoto) は JSON 整形対象
    f = tmp_path / "evidence.kphoto"
    f.write_text('{"k": "v"}', encoding="utf-8")
    r = _load_preview(f, 6)
    assert r.kind == "json"


def test_unsupported_ext(tmp_path):
    f = tmp_path / "thing.xyz"
    f.write_bytes(b"\x00\x01\x02")
    r = _load_preview(f, 7)
    assert r.kind == "unsupported"
    assert r.ext == ".xyz"


def test_text_truncated_over_cap(tmp_path):
    from src.ui.preview_pane import _TEXT_PREVIEW_CAP
    f = tmp_path / "big.txt"
    f.write_text("a" * (_TEXT_PREVIEW_CAP + 100), encoding="utf-8")
    r = _load_preview(f, 8)
    assert r.kind == "text"
    assert r.truncated is True


def test_cp932_fallback(tmp_path):
    # UTF-8 で decode できない CP932 のテキストもフォールバックで読める
    f = tmp_path / "sjis.txt"
    f.write_bytes("日本語テキスト".encode("cp932"))
    r = _load_preview(f, 9)
    assert r.kind == "text"
    assert "日本語" in (r.text or "")


def test_corrupt_image_returns_error(tmp_path):
    # 拡張子は画像だが中身が壊れている → QImage.isNull → error
    f = tmp_path / "broken.png"
    f.write_bytes(b"not a real png")
    r = _load_preview(f, 10)
    assert r.kind == "error"


# ───────── 横長 PDF でのスクロールバー振動フリーズ (2026-12-10) ─────────


def _landscape_pdf(pages: int = 2, w: int = 960, h: int = 540) -> bytes:
    """白紙の横長ページだけを持つ最小 PDF を組み立てる (外部ライブラリ不要)。"""
    objs = [b"<</Type/Catalog/Pages 2 0 R>>"]
    kids = b" ".join(b"%d 0 R" % (3 + i) for i in range(pages))
    objs.append(b"<</Type/Pages/Count %d/Kids[%s]>>" % (pages, kids))
    for _ in range(pages):
        objs.append(b"<</Type/Page/Parent 2 0 R/MediaBox[0 0 %d %d]>>" % (w, h))
    out = bytearray(b"%PDF-1.4\n")
    offsets = []
    for i, body in enumerate(objs, start=1):
        offsets.append(len(out))
        out += b"%d 0 obj\n" % i + body + b"\nendobj\n"
    xref = len(out)
    out += b"xref\n0 %d\n0000000000 65535 f \n" % (len(objs) + 1)
    for off in offsets:
        out += b"%010d 00000 n \n" % off
    out += b"trailer\n<</Size %d/Root 1 0 R>>\nstartxref\n%d\n%%%%EOF\n" % (
        len(objs) + 1, xref,
    )
    return bytes(out)


def test_landscape_pdf_does_not_oscillate_scrollbar(tmp_path):
    """横長 PDF + FitToWidth で縦スクロールバーが出たり消えたりを無限に
    繰り返し、メインスレッドが戻らなくなる不具合の回帰テスト。

    ペイン幅を 1px ずつ動かし、PDF ビューの viewport が 1 回の幅変更で
    何度もリサイズされない (= 振動していない) ことを確認する。修正前は
    高さ 800 で幅 650 付近から 1 万回規模のリサイズが発生し、その先でハングした。
    """
    from PySide6.QtCore import QEvent, QEventLoop, QObject, Qt
    from PySide6.QtPdf import QPdfDocument
    from PySide6.QtWidgets import QApplication

    from src.ui.preview_pane import PreviewPane, _LoadResult

    app = QApplication.instance()
    pane = PreviewPane()
    view = pane._pdf_view
    assert view.verticalScrollBarPolicy() == Qt.ScrollBarPolicy.ScrollBarAlwaysOn
    assert (
        view.horizontalScrollBarPolicy() == Qt.ScrollBarPolicy.ScrollBarAlwaysOff
    )

    class _Counter(QObject):
        n = 0

        def eventFilter(self, obj, event):  # noqa: N802 (Qt override)
            if event.type() == QEvent.Type.Resize:
                _Counter.n += 1
            return False

    counter = _Counter()
    view.viewport().installEventFilter(counter)

    pane.resize(600, 800)
    pane.show()
    p = tmp_path / "landscape.pdf"
    pane._render_pdf(_LoadResult(1, p, "pdf", pdf_bytes=_landscape_pdf()))
    assert pane._pdf_doc.status() == QPdfDocument.Status.Ready
    app.processEvents(QEventLoop.ProcessEventsFlag.AllEvents, 50)

    try:
        for width in range(600, 720):
            _Counter.n = 0
            pane.resize(width, 800)
            app.processEvents(QEventLoop.ProcessEventsFlag.AllEvents, 20)
            assert _Counter.n < 20, f"幅 {width}px でスクロールバーが振動"
    finally:
        pane.clear()
        pane.close()
        pane.deleteLater()
