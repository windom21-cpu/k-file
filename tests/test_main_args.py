"""src.main.parse_initial_paths の単体テスト。

CLI 引数 → 事件タブとして開くフォルダ抽出 (K-SystemZ 連携の入口)。
"""
from __future__ import annotations

from pathlib import Path

from src.main import parse_initial_paths


def test_no_args_returns_empty():
    """argv に実行ファイル名だけ (引数なし) → 空リスト。"""
    assert parse_initial_paths(["k-file.exe"]) == []


def test_single_dir_arg(tmp_path: Path):
    d = tmp_path / "事件A"
    d.mkdir()
    result = parse_initial_paths(["k-file.exe", str(d)])
    assert result == [d]


def test_multiple_dir_args_preserve_order(tmp_path: Path):
    a = tmp_path / "A"
    b = tmp_path / "B"
    c = tmp_path / "C"
    a.mkdir()
    b.mkdir()
    c.mkdir()
    result = parse_initial_paths(["k-file.exe", str(a), str(b), str(c)])
    assert result == [a, b, c]


def test_file_arg_ignored(tmp_path: Path):
    """ファイルは事件フォルダではないので無視。"""
    d = tmp_path / "事件"
    d.mkdir()
    f = tmp_path / "scan.pdf"
    f.write_bytes(b"x")
    result = parse_initial_paths(["k-file.exe", str(f), str(d)])
    assert result == [d]


def test_nonexistent_arg_ignored(tmp_path: Path):
    """存在しないパスは無視 (黙ってスキップ)。"""
    d = tmp_path / "real"
    d.mkdir()
    missing = tmp_path / "does-not-exist"
    result = parse_initial_paths(["k-file.exe", str(missing), str(d)])
    assert result == [d]


def test_empty_string_arg_ignored():
    """空文字列引数は無視 (誤って渡されるケース)。"""
    assert parse_initial_paths(["k-file.exe", "", ""]) == []


def test_arbitrary_folder_accepted(tmp_path: Path):
    """case_code パターン (\\d_) に合致しない任意フォルダも受け入れる
    (汎用ファイラー化: 事件フォルダ以外も開ける)。"""
    folder = tmp_path / "Random Project"
    folder.mkdir()
    assert parse_initial_paths(["k-file.exe", str(folder)]) == [folder]


# ───────── _leave_install_dir (更新失敗ループ対策) ─────────


def test_leave_install_dir_moves_out_when_cwd_is_install_dir(tmp_path, monkeypatch):
    from src.main import _leave_install_dir

    inst = tmp_path / "k-file"
    inst.mkdir()
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.chdir(inst)
    assert _leave_install_dir(inst, fallback=home) is True
    assert Path.cwd().resolve() == home.resolve()


def test_leave_install_dir_moves_out_from_subdir(tmp_path, monkeypatch):
    from src.main import _leave_install_dir

    inst = tmp_path / "k-file"
    (inst / "_internal").mkdir(parents=True)
    home = tmp_path / "home"
    home.mkdir()
    monkeypatch.chdir(inst / "_internal")
    assert _leave_install_dir(inst, fallback=home) is True
    assert Path.cwd().resolve() == home.resolve()


def test_leave_install_dir_keeps_unrelated_cwd(tmp_path, monkeypatch):
    from src.main import _leave_install_dir

    inst = tmp_path / "k-file"
    inst.mkdir()
    other = tmp_path / "other"
    other.mkdir()
    monkeypatch.chdir(other)
    assert _leave_install_dir(inst, fallback=tmp_path) is False
    assert Path.cwd().resolve() == other.resolve()


def test_leave_install_dir_noop_in_dev_run(tmp_path, monkeypatch):
    from src.main import _leave_install_dir

    monkeypatch.chdir(tmp_path)
    assert _leave_install_dir() is False      # frozen でない = 何もしない
    assert Path.cwd().resolve() == tmp_path.resolve()


def test_parse_initial_paths_returns_absolute(tmp_path, monkeypatch):
    from src.main import parse_initial_paths

    (tmp_path / "sub").mkdir()
    monkeypatch.chdir(tmp_path)
    out = parse_initial_paths(["k-file.exe", "sub"])
    assert len(out) == 1 and out[0].is_absolute()
