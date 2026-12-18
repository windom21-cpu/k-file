"""Frameless ウインドウ用 リサイズグリップ (全辺・全角対応)

QSizeGrip は右下角しか掴めない。Win95 風 Frameless ウインドウの見た目を
保ったまま、四辺と四隅のどこからでもリサイズできるよう、
ウインドウ縁に「透明な細いグリップ widget」を重ねる。

- 各グリップは専用のリサイズカーソル (↔ / ↕ / ⤡ / ⤢) を表示
- 左ドラッグで `windowHandle().startSystemResize(edge)` を発火
  (title_bar の startSystemMove と同じ native 流儀。Win / Wayland 両対応)
- native API が使えない環境ではフレームジオメトリを直接いじる手動リサイズに
  フォールバック

ウインドウの中身は `_FRAME_MARGIN` px だけ内側へ寄せ、その帯を本物の Win95 と
同じ「サイズ変更枠」にする (2 段ベベル 2px + 灰色の面 2px)。グリップはこの枠の
上に載るので、タイトルバーの × ボタンや右端のスクロールバーとほぼ重ならず、
「縁を掴んだつもりが別の物が反応する」事故を防げる。上辺・上の両隅も他の辺と
同じ overlay グリップで処理する (以前は TitleBar 任せで、矢印カーソルが出ず
移動や × ボタンが反応していた)。上の両隅は L 字 (横腕 + 縦腕) にして、
タイトルバーのアイコンやボタンに被せない。

親ウインドウの resizeEvent から `reposition()` を呼んで縁に追従させる。
"""
from __future__ import annotations

from PySide6.QtCore import QRect, Qt
from PySide6.QtGui import QColor, QCursor, QMouseEvent, QPainter
from PySide6.QtWidgets import QWidget

# 辺グリップの厚み (px) と 隅グリップの一辺 (px)。
_MARGIN = 6
_CORNER = 16
# ウインドウの中身を内側へ寄せる幅 (px) = Win95 のサイズ変更枠の太さ。
# 外枠ベベル 2px + 灰色の面 2px。最大化中は 0 (本物も枠は画面外へ出る)。
_FRAME_MARGIN = 4

# Win95/98 風 raised ウインドウ外枠の色 (古典 3D システムカラー)。
# 本物の窓枠は「外側 1px + 内側 1px」の 2 段ベベルで、片側 1 色のベタ塗りでは
# なく 4 色で構成される。これが「ボタン」ではなく「窓」に見える肝。
#   上/左 = 明: 外側 3DLIGHT (#DFDFDF) → 内側 ハイライト白 (#FFFFFF)
#   下/右 = 暗: 外側 濃影 黒 (#000000) → 内側 影灰 (#808080)
_FRAME_LIGHT = QColor("#DFDFDF")     # 外側・上左 (3DLIGHT)
_FRAME_HILIGHT = QColor("#FFFFFF")   # 内側・上左 (BTNHIGHLIGHT)
_FRAME_DKSHADOW = QColor("#000000")  # 外側・下右 (3DDKSHADOW)
_FRAME_SHADOW = QColor("#808080")    # 内側・下右 (BTNSHADOW)
_FRAME_WIDTH = 2                     # 片側の総厚 (= 外側 1px + 内側 1px)


class _WindowFrame(QWidget):
    """ウインドウ全体に Win95 風の raised 外枠だけを描く透明オーバーレイ。

    Frameless ウインドウは OS の枠が無く、隣接ウインドウやデスクトップとの
    境界が見えない (特にプレビュー右端で顕著)。最前面に縁だけを描き、中身は
    透過 + マウスも透過させて操作・リサイズを一切妨げない。
    """

    def __init__(self, parent: QWidget) -> None:
        super().__init__(parent)
        # マウスは下のグリップ/中身へ素通り。背景も描かず縁だけ paint。
        self.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)

    def paintEvent(self, event) -> None:
        # drawLine は High-DPI で端の device pixel を取りこぼすため fillRect で
        # 1px 帯を 2 段重ねる (論理矩形を device pixel まで正確に塗り、DPR 2 でも
        # 端が欠けない)。本物の Win95 窓枠と同じ「外側 1px + 内側 1px」の raised
        # 2 段ベベル。上左 (明) を先・下右 (暗) を後に塗るので、右上/左下の隅は
        # 暗が明に勝ち、ボタンではなく「窓」に見える raised の陰影になる。
        p = QPainter(self)
        w, h = self.width(), self.height()
        # --- 外側リング (最端 1px): 上左 = 3DLIGHT, 下右 = 黒 ---
        p.fillRect(0, 0, w, 1, _FRAME_LIGHT)           # 上
        p.fillRect(0, 0, 1, h, _FRAME_LIGHT)           # 左
        p.fillRect(0, h - 1, w, 1, _FRAME_DKSHADOW)    # 下
        p.fillRect(w - 1, 0, 1, h, _FRAME_DKSHADOW)    # 右
        # --- 内側リング (端から 1px 内): 上左 = 白, 下右 = 影灰 ---
        p.fillRect(1, 1, w - 2, 1, _FRAME_HILIGHT)     # 上
        p.fillRect(1, 1, 1, h - 2, _FRAME_HILIGHT)     # 左
        p.fillRect(1, h - 2, w - 2, 1, _FRAME_SHADOW)  # 下
        p.fillRect(w - 2, 1, 1, h - 2, _FRAME_SHADOW)  # 右
        p.end()


class _ResizeGrip(QWidget):
    """ウインドウ縁に重ねる透明なリサイズハンドル。"""

    def __init__(self, parent: QWidget, edges: Qt.Edge, cursor: Qt.CursorShape) -> None:
        super().__init__(parent)
        self._edges = edges
        self.setCursor(QCursor(cursor))
        # 背景を描かない = 下のペイン内容がそのまま透けて見える。マウスイベント
        # だけは受け取る (WA_TransparentForMouseEvents は付けない)。
        self.setAttribute(Qt.WidgetAttribute.WA_NoSystemBackground, True)
        self.setAttribute(Qt.WidgetAttribute.WA_TranslucentBackground, True)
        # 手動リサイズ フォールバック用の状態。
        self._manual = False
        self._press_global = None
        self._start_geom: QRect | None = None

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() != Qt.MouseButton.LeftButton:
            super().mousePressEvent(event)
            return
        win = self.window()
        if win.isMaximized():
            return  # 最大化中はリサイズしない
        handle = win.windowHandle()
        if handle is not None and handle.startSystemResize(self._edges):
            event.accept()
            return
        # native が使えない環境 (一部 platform / offscreen): 手動リサイズへ。
        self._manual = True
        self._press_global = event.globalPosition().toPoint()
        self._start_geom = win.geometry()
        event.accept()

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        if not self._manual or self._start_geom is None:
            super().mouseMoveEvent(event)
            return
        win = self.window()
        delta = event.globalPosition().toPoint() - self._press_global
        g = QRect(self._start_geom)
        min_w = max(win.minimumWidth(), 1)
        min_h = max(win.minimumHeight(), 1)
        if self._edges & Qt.Edge.LeftEdge:
            g.setLeft(min(g.left() + delta.x(), g.right() - min_w))
        if self._edges & Qt.Edge.RightEdge:
            g.setRight(max(g.right() + delta.x(), g.left() + min_w))
        if self._edges & Qt.Edge.TopEdge:
            g.setTop(min(g.top() + delta.y(), g.bottom() - min_h))
        if self._edges & Qt.Edge.BottomEdge:
            g.setBottom(max(g.bottom() + delta.y(), g.top() + min_h))
        win.setGeometry(g)
        event.accept()

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        self._manual = False
        self._start_geom = None
        super().mouseReleaseEvent(event)


class ResizeGrips:
    """Frameless ウインドウの四辺 + 四隅にリサイズグリップを取り付ける。

    あわせてウインドウの contentsMargins を `_FRAME_MARGIN` にして、グリップの
    載る「サイズ変更枠」を確保する (最大化中は 0)。
    """

    def __init__(self, window: QWidget) -> None:
        self._window = window
        E, C = Qt.Edge, Qt.CursorShape
        # ウインドウ全体の外枠 (常時表示・最前面・マウス透過)。
        self.frame = _WindowFrame(window)
        self.left = _ResizeGrip(window, E.LeftEdge, C.SizeHorCursor)
        self.right = _ResizeGrip(window, E.RightEdge, C.SizeHorCursor)
        self.top = _ResizeGrip(window, E.TopEdge, C.SizeVerCursor)
        self.bottom = _ResizeGrip(window, E.BottomEdge, C.SizeVerCursor)
        self.bottom_left = _ResizeGrip(
            window, E.BottomEdge | E.LeftEdge, C.SizeBDiagCursor  # "/" 方向
        )
        self.bottom_right = _ResizeGrip(
            window, E.BottomEdge | E.RightEdge, C.SizeFDiagCursor  # "\" 方向
        )
        # 上の両隅は L 字: 横腕 (_h) と縦腕 (_v) の 2 枚で 1 つの隅を成す。
        tl, tr = E.TopEdge | E.LeftEdge, E.TopEdge | E.RightEdge
        self.top_left_h = _ResizeGrip(window, tl, C.SizeFDiagCursor)   # "\"
        self.top_left_v = _ResizeGrip(window, tl, C.SizeFDiagCursor)
        self.top_right_h = _ResizeGrip(window, tr, C.SizeBDiagCursor)  # "/"
        self.top_right_v = _ResizeGrip(window, tr, C.SizeBDiagCursor)
        self._grips = [
            self.left, self.right, self.top, self.bottom,
            self.bottom_left, self.bottom_right,
            self.top_left_h, self.top_left_v,
            self.top_right_h, self.top_right_v,
        ]
        self.reposition()

    def reposition(self) -> None:
        """ウインドウ縁に沿ってグリップ・外枠を再配置 (resizeEvent から呼ぶ)。"""
        w = self._window.width()
        h = self._window.height()
        m, c = _MARGIN, _CORNER
        maximized = self._window.isMaximized()
        # サイズ変更枠の分だけ中身を内側へ (値が同じなら Qt 側で no-op)。
        f = 0 if maximized else _FRAME_MARGIN
        self._window.setContentsMargins(f, f, f, f)
        # 外枠はウインドウ全体を覆う (最大化中も縁を見せる)。
        self.frame.setGeometry(0, 0, w, h)
        self.frame.raise_()
        # 最大化中はリサイズ不可なのでグリップは隠す (カーソルの誤表示も防ぐ)。
        if maximized:
            for g in self._grips:
                g.setVisible(False)
            return
        side_h = max(h - 2 * c, 0)
        mid_w = max(w - 2 * c, 0)
        self.left.setGeometry(0, c, m, side_h)
        self.right.setGeometry(w - m, c, m, side_h)
        self.top.setGeometry(c, 0, mid_w, m)
        self.bottom.setGeometry(c, h - m, mid_w, m)
        self.bottom_left.setGeometry(0, h - c, c, c)
        self.bottom_right.setGeometry(w - c, h - c, c, c)
        self.top_left_h.setGeometry(0, 0, c, m)
        self.top_left_v.setGeometry(0, m, m, c - m)
        self.top_right_h.setGeometry(w - c, 0, c, m)
        self.top_right_v.setGeometry(w - m, m, m, c - m)
        for g in self._grips:
            g.setVisible(True)
            g.raise_()
        # グリップは透過なので外枠より上に来ても縁は見えるが、確実に最前面へ。
        self.frame.raise_()
