"""事件タブが溢れたときの ◀ ▶ ボタンのテスト。

2026-12-18 追加。QTabBar 内蔵のスクロールボタンは元から有効だったが、既定の
描画が平坦で三角も数 px しかなく「タブが見切れる」とユーザー報告。Paint を
差し替えて Win95 風の raised ボタン + 大きい三角にした。ここでは
「溢れたら出る」「1 クリックで 1 タブ送る」「三角が実際に描かれる」を固定する。
"""
import os
import sys
from pathlib import Path

os.environ.setdefault("QT_QPA_PLATFORM", "offscreen")
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from PySide6.QtCore import Qt  # noqa: E402
from PySide6.QtWidgets import QApplication, QToolButton, QWidget  # noqa: E402

from src.ui.case_pane import _DropTabBar  # noqa: E402


def _app() -> QApplication:
    return QApplication.instance() or QApplication([])


def _make_bar(n_tabs: int, width: int = 300):
    _app()
    host = QWidget()
    host.resize(width, 40)
    bar = _DropTabBar(host)
    bar.setExpanding(False)
    bar.setUsesScrollButtons(True)
    for i in range(n_tabs):
        bar.addTab(f"2026-{i:03d} 山田太郎")
    bar.setGeometry(0, 0, width, 20)
    host.show()
    QApplication.processEvents()
    btns = {b.arrowType(): b for b in bar.findChildren(QToolButton)}
    return host, bar, btns[Qt.ArrowType.LeftArrow], btns[Qt.ArrowType.RightArrow]


def test_scroll_buttons_hidden_when_tabs_fit():
    host, bar, left, right = _make_bar(1, width=600)
    assert not left.isVisible()
    assert not right.isVisible()


def test_scroll_buttons_shown_when_tabs_overflow():
    host, bar, left, right = _make_bar(12)
    assert left.isVisible() and right.isVisible()
    assert left.toolTip() and right.toolTip()


def test_click_scrolls_by_one_tab():
    host, bar, left, right = _make_bar(12)
    bar.setCurrentIndex(0)
    QApplication.processEvents()
    assert bar.tabRect(0).left() >= 0          # 先頭が見えている
    assert not left.isEnabled()                # これ以上左へは送れない
    x_before = bar.tabRect(1).left()
    right.click()
    QApplication.processEvents()
    # ちょうど 1 タブぶん左へ流れる (= 先頭タブが隠れ、2 番目が先頭に来る)。
    assert bar.tabRect(0).left() < 0
    assert 0 <= bar.tabRect(1).left() < x_before
    assert left.isEnabled()
    # 選択中の事件は変わらない (見える範囲を送るだけ)。
    assert bar.currentIndex() == 0


def test_arrow_is_painted_bold():
    """三角が黒 (有効) / 灰 (無効) で、ボタン中央に 7px 高で描かれること。"""
    host, bar, left, right = _make_bar(12)
    bar.setCurrentIndex(0)
    QApplication.processEvents()

    def column_ink(btn, rgb):
        img = btn.grab().toImage()
        dpr = img.devicePixelRatio()
        best = 0
        for x in range(btn.width()):
            n = 0
            for y in range(btn.height()):
                c = img.pixelColor(int(x * dpr), int(y * dpr))
                if (c.red(), c.green(), c.blue()) == rgb:
                    n += 1
            best = max(best, n)
        return best

    assert column_ink(right, (0, 0, 0)) == 7          # 有効側 = 黒い三角
    assert column_ink(left, (128, 128, 128)) == 7     # 無効側 = 灰の彫り込み
    assert column_ink(left, (0, 0, 0)) == 0
