# k-file 引き継ぎドキュメント

このファイルは AI セッション間でプロジェクトの現状を引き継ぐための master document。
**ユーザー明示依頼時のみ更新する。マイルストーン完了の都度自動更新しない。**

---

## 現状サマリ

> ### ✅ `v1.3.2` 正式リリース済 (2026-12-18)。ウインドウの縁の掴み直し + 事件タブの ◀ ▶
> v1.3.2 = ユーザー報告 2 点の修正。①**ウインドウの上下を縮めようとすると、矢印 (↕) は出ているのに
> ウインドウが移動してしまう** (上辺だけタイトルバー任せで、カーソル表示と実際の動作が食い違って
> いた) → 四辺四隅すべてを掴み専用の overlay グリップに統一し、周囲に **Win95 風のサイズ変更枠 4px**
> を新設 (ADR-50)。メインウインドウのタイトルバーは全面「移動」専用。②**事件タブをたくさん開くと
> 見切れる** → 溢れた時の ◀ ▶ (元から有ったが小さく平坦で気づけなかった) を Win95 風の目立つ
> ボタンに描き直し (ADR-51)。CI 全緑・repo の latest・アセット 5 点。
> **Win / Mac とも実機での確認は未実施** (矢印が出た場所で押せば必ずサイズ変更になること /
> 右上隅を斜めに掴めて × が反応しないこと / タブを溢れさせて ◀ ▶ で 1 つずつ送れること /
> 4px 枠の見た目)。**見た目の変化: 周囲に 4px の灰色枠が増えた**。詳細 §8 2026-12-18 セッション。
>
> ### (前版) `v1.3.1` 正式リリース (2026-12-10)。横長 PDF でプレビューが固まる不具合の hotfix
> v1.3.1 = **業務凍結級バグの修正 1 点のみ**。PowerPoint 出力など横長ページの PDF を選ぶと、
> プレビューペインの寸法次第で k-file が固まっていた (縦スクロールバーの表示/非表示が無限に
> 切り替わる。Dropbox 同期 I/O 系のフリーズ ADR-29/30 とは**別原因**、ローカルのファイルでも起きる)。
> PDF プレビューの縦バーを常時表示に固定して根治 (ADR-49)。CI 全緑・repo の latest・アセット 5 点。
> **Win / Mac とも実機での確認は未実施** (更新バナー → v1.3.1 → 問題の PDF を選んで固まらないこと、
> プレビュー表示中にペイン幅を変えても固まらないこと)。詳細 §8 2026-12-10 セッション。
>
> ### (前版) `v1.3.0` 正式リリース (2026-11-17)。ファンクションキー再編 + クイック起動の可変化
> v1.3.0 = クイック起動フォルダを追加・削除・並べ替え可能に (F6〜F9 + Shift 段) / F1 ごみ箱 /
> F11 削除 / Ctrl+O の既定を全件に (下記)。CI 全緑・Release は repo の latest、
> アセット 5 点 (Win zip / .sha256 / setup.exe / Mac zip / .sha256)。
> Win 機はいつも通り更新バナー → [更新...] で v1.3.0 へ。**Win 実機での見た目・操作確認は未実施**
> (設定ダイアログのクイック起動一覧 / F キーバーの表示名の収まり / Shift 段の切替)。
>
> **🔴 次回セッションでやること**: Mac 実機 (v1.2.1) で **最新版 (v1.3.2) へのアプリ内
> 自動アップデートが実際に動くか**を `docs/MAC.md` の「Phase 3 チェックリスト」に
> 沿って確認する (バナー表示 → DL → `ditto` 差し替え → 再起動適用 → Gatekeeper
> 警告なしで再起動、まで通しで。**Mac のアプリ内自動更新はこれが初の実機通し**。
> 2026-07-15 に v1.2.1 の手動導入は完了済 = 手動更新はもう不要)。
>
> **📋 将来の課題 (2026-08-29 棚卸し)** は §8 冒頭「将来の課題」を参照 (A 足元 / B K-SystemZ 連携 /
> C 単体拡張 / D やらないもの。推奨順 A-1 → B-1 → B-2 → C-1)。

- **現在地: `v1.3.2` 正式版を出荷 (2026-12-18)。ウインドウの縁の掴み直し + 事件タブの ◀ ▶。** ①ユーザー報告「ウインドウサイズを変更する掴みがうまくできない」。聞き取りで **Win 機 / 上辺と四隅 / 別の物が反応する**、最大の難点は「**上下を小さくしようとすると矢印は変わるのにウインドウが移動する**」と判明。原因は上辺だけ `TitleBar` が自前判定していたこと (ADR-32 の構成): ↕ カーソルは上端 6px に入った時に付くが、子の `QLabel` (タイトル文字) の上へ降りると TitleBar に move が届かず**カーソルが ↕ のまま残る**。一方 press は位置で判定するので 6px より下では `startSystemMove` = 移動になる。右上隅は掴む場所自体が無く (ADR-32 で非対応と割り切り) × ボタンが反応、左上隅は 6×6px しか無かった。修正 (`a7d7639`、ADR-50): `ResizeGrips` に上辺 + 上の両隅 (L 字 2 枚ずつ) を追加して**四辺四隅を overlay グリップに統一** (グリップ = 固定カーソル + その場で press を受ける widget なので、表示と動作が食い違い得ない)。あわせて `QMainWindow.setContentsMargins(4)` で**中身を 4px 内側へ寄せ**、その帯を Win95 のサイズ変更枠 (ベベル 2px + 灰色面 2px) にした = グリップ (厚み 6px) が × ボタン (y≥6, 右端 ≤ w-6) に一切重ならず、右端スクロールバーとの重なりも 6→2px。最大化中は margin 0 + グリップ非表示。メインウインドウは `TitleBar(self, top_resize=False)` で全面移動専用。**ダイアログ (設定/履歴/事件を開く等) の TitleBar は従来どおり上端リサイズ帯あり** — 同じ食い違いが起こり得るが、ユーザー判断で「いじらなくていい」(2026-12-18) ②ユーザー要望「事件をたくさん開くとタブが見切れる。溢れたら ◀▶ で 1 つずつ動かしたい」。`QTabBar` 内蔵のスクロールボタンは M5 期から有効 (`setUsesScrollButtons(True)`) だったが、幅 16px の平坦な灰色に数 px の三角で、無効側はほぼ見えず**存在に気づけなかった**のが実態。修正 (`68a9985`、ADR-51): `case_pane._TabScrollButtonPainter` (event filter) で内蔵ボタンの Paint だけ横取りし、raised ベベル + 幅 4×高さ 7px の黒三角 (無効側は灰 + 白影の彫り込み、押下で sunken) を描く。幅は QSS `QTabBar#caseTabBar::scroller { width: 36px }` (= 2 個合計、1 個 18px)。1 クリック 1 タブ送り・溢れた時だけ表示は Qt 標準のまま。ツールチップ付き。テスト 217→223 (`test_resize_grips.py` +2、`test_case_tab_scroll.py` 新規 4)。bump `cc154e4` → tag `v1.3.2` → CI 全緑・latest・アセット 5 点。**実機確認は Win / Mac とも未実施。**
- **(前版) `v1.3.1` 正式版を出荷 (2026-12-10)。横長 PDF のプレビューフリーズ hotfix。** ユーザー報告「特定のファイルを触るとフリーズする」(デスクトップ上の PowerPoint 出力 PDF、960×540pt の横長 2 ページ)。**ファイルは壊れておらず、PDFium の読込・描画も数 ms で正常**。原因は `QPdfView` の **FitToWidth + スクロールバー AsNeeded** の組合せ: 横長ページだと「バー無しでは高さが溢れる → 縦バーを出す → ビューポート幅が減り縮小されて収まる → バーを消す → 幅が戻ってまた溢れる」が Qt 内部で無限に回り、メインスレッドが戻らなくなる (ペイン寸法が境界に嵌った時だけ = 「特定のファイルで固まる」に見える)。実ファイル + 実 `PreviewPane` を offscreen で幅 1px 刻みに掃引して再現 (高さ 800 で幅 650 から viewport リサイズが 1 万回規模、654 でハング)。**修正 = 縦バー常時表示・横バー常時非表示** (`preview_pane._build_pdf_page`、ADR-49)。見た目の変化は「1 ページに収まる PDF でも右端に縦バーが出たまま」のみ。回帰テスト 1 件 (216→217)。fix `0a9ed01` → bump `5d09047` → tag `v1.3.1` → CI test→build→build-mac→Release 全緑。詳細 §8 2026-12-10 セッション
- **(前版) `v1.3.0` 正式版を出荷 (2026-11-17)。ファンクションキー再編 + クイック起動の可変化 + Ctrl+O 既定全件。** ①クイック起動フォルダを「表示名 + フォルダ」の並び順つきリストに (最大 14 件、`core/quick_launch.py`)。上から **F6/F7/F8/F9**、5 件目以降は **Shift+F6〜F9** → Shift+F1/F3/F4/F5/F11/F12。設定ダイアログに一覧表 (追加/削除/上へ/下へ/参照)。旧 F6 雑記録 / F7 一時保管は自動引継ぎ ②F キーバーに **Shift 段** (Shift 段に登録がある時だけ、Shift 押下中に表示が切り替わる) ③**削除を F8 → F11** へ移し、F11 キーでも動作 (従来 F8 はセルのクリックのみでキーは未結線だった) ④**F1 = ごみ箱を開く** (未実装のヘルプ枠を転用) ⑤**Ctrl+O の既定を全件表示**に、「現在進行中のみ」チェックで絞り込み (200 件上限到達時は件数欄で明示)。テスト 210→216。feat `334d25d` → bump `f59001b` → tag `v1.3.0` → CI test→build→build-mac→Release 全緑。詳細 §8 2026-11-17 セッション
- **(前版) `v1.2.2` 正式版を出荷 (2026-07-27)。F2 リネームの拡張子保護。** ユーザー報告「F2 で名前を変更するとき拡張子を消してしまうことがあり、そのまま登録が完了して拡張子なしファイルができる」への対応。F2 確定時、新しい名前に**拡張子らしい suffix** (ピリオド + 英数字 1〜10 文字で英字を含む: `.pdf` `.7z` `.kphoto` 等) が無ければ**従前の拡張子を自動付加**する (`core/file_ops.ensure_suffix`)。あえて `.txt` 等へ変更した場合はそのまま尊重。`報告書v1.2` の `.2` や `判決.控訴審` の `.控訴審` は名前の一部と判定して従前の拡張子を補う。適用は F2 の 2 箇所 (事件ペイン / Inbox) の**ファイルのみ** — フォルダ / Shift+F2 は対象外。テスト 204→210。bump `325d573` → tag `v1.2.2` → CI test→build→build-mac→Release 全緑 (prerelease=false / repo の latest / アセット 5 点)。**この v1.2.1→v1.2.2 更新が Mac アプリ内自動更新の初の実機テスト材料** (上記 🔴)。詳細 §8 2026-07-27 セッション
- **（前記録）`v1.2.1` 正式版を出荷 (2026-07-15)。Mac の①事件タブ文字化け (空タブ) 修正 ②アプリ内ワンクリック自動アップデート実装。** ①**タブに事件名が出ない** (Mac 実機報告) — 原因は **macOS の readdir が日本語ファイル名を NFC ではなく NFD (濁点分解: 「ダ」= 「タ」+ U+3099) で返す**こと。`_parse_case` が NFC リテラル `"文書フォルダ"` と照合していたため Mac だけ解析が丸ごと失敗し、case_code = フォルダ名全体 / 表示名 = 空 → 「枠だけで文字のないタブ」になっていた (パスバーにフォルダ名が丸ごと出る症状が決定打)。照合前に `unicodedata.normalize("NFC", ...)` する形に修正 (ADR-47、`5b13d35`)。同種の罠を持つ `case_repo.resolve_folder` も NFC 揃えで固め、`_tab_label` で「解析失敗でも空タブにしない」防御を追加 (Win でも潜在的に空タブになり得た経路を封鎖)。②**Mac 自動アップデート** (ADR-48、`7f24f30`) — Windows と同じ「起動時チェック → バナー → [更新...] → DL → 再起動して適用」を Mac でも有効化。実行系だけ差し替え (PowerShell → sh / フォルダ展開 → `.app` 差し替え / 展開は **`ditto -x -k`**、Python zipfile や unzip では実行権限・署名が落ちて .app が起動しなくなる)。**Gatekeeper の警告は出ない** — 検疫マークはブラウザ等の DL 品に付く印で、アプリ内 DL には付かないため、手動更新で必要だった `xattr -cr` が不要になる。Release に Win/Mac 両 zip が載るので asset は OS で選び分け (`platform_asset_name`)、fallback でも他 OS の zip / ハッシュを構造的に掴まない。CI の mac ジョブが `k-file-macos.zip.sha256` を出力・Release 同梱 (整合性検証が Mac でも効く)。副産物として **Mac の表示倍率変更後の自動再起動も修復** (従来は PowerShell を呼んで失敗し「再起動に失敗」警告)。テスト 188→204 (Mac 実機なしで壊れに気づけるよう、生成した sh を ditto/open/xattr の偽コマンドを PATH に置いて **実際に実行**し、差し替え・ロールバック・終了待ち・アポストロフィ入りパスを検証)。残: コード署名 (Win) / Mac 実機での Phase 3 チェック。詳細 §8 2026-07-15 セッション / `docs/MAC.md`。
- **（前記録）`v1.2.0` 正式版を出荷 (2026-07-10)。macOS (Apple Silicon) 対応を同日中に Phase 1〜3 (フォント) まで進めて出荷、Mac 実機で業務投入開始。** 内訳: ①**Phase 1** = CI `build-mac` ジョブ + spec の darwin 分岐 (.app BUNDLE)、Mac では自動更新チェック無効化 (`70c0fc3`、Linux 側) ②**Phase 2** = Mac 実機 (事務所 Mac) でチェックリスト全項目クリア (ユーザー確認、詳細 `docs/MAC.md`)。見つかったバグは「**ウインドウ内メニューバーが macOS で非表示**」1 件のみ — 親なし QMenuBar は cocoa でグローバルメニューバー扱いになり、一度 native 化すると `setNativeMenuBar(False)` 後もレイアウトに乗らないため、生成時に親 widget を渡して修正 (`4b21694`、Win/Linux 無影響)。Win でフリーズ前科 (ADR-29/30) のフォルダも Mac ではプレビュー問題なし ③**Phase 3 前半 = IPAゴシック同梱フォールバック** (`856cbd8`) — **ユーザー決定 (2026-07-10) でフォント方針を一部更新: システムに MS Gothic があればそれを優先、無い環境だけ同梱 IPAゴシックへ代替** (常時 IPA ではない)。この Mac は Office 由来の MS Gothic が実在しフォールバック不発 = 表示は従来と同一 (崩れが無かった理由も判明)。`v1.2.0` を正式リリース (prerelease=false / repo の latest、**アセット 4 点 = 従来 3 点 + `k-file-macos.zip` を Release に初同梱**)。Win 機は v1.1.1 の自動更新バナーから v1.2.0 へ。テスト 184→188。残: Mac 用自動アップデート (現状は手動差し替え) / コード署名 (Win)。次は v1.2.0 で Mac + Win 業務並走。詳細 §8 2026-07-10 セッション / `docs/MAC.md`。
- **（前記録）`v1.1.1` 正式版を出荷 (2026-07-08)。** 表示倍率の hotfix 版。v1.1.0 の「拡大した後 100% に戻して再起動しても 100% に戻らない」バグ (下記) を修正して `v1.1.1` を正式リリース (prerelease=false / repo の latest、3 アセット = zip / .sha256 / k-file-setup.exe、tag `v1.1.1` → CI test→build→Release)。**Win 実機確認も同日完了: ①この修正 (150%→100%→再起動で 100% 復帰) ②125〜200% のレイアウト崩れ — いずれも問題なし → v1.1.2 不要、v1.1 系クローズ。** 恒久の残課題はコード署名のみ。同日、将来の **Mac 対応の方向性を検討・確定** (mac ビルド一択 / WEB 版不採用 / フォントは IPAゴシック同梱案。着手未定、詳細 §8 2026-07-08 セッション)。次は v1.1.1 のまま業務並走。
- **（前記録）`v1.1.0` 正式版を出荷 (2026-07-01)。** v1.0.0 実務安定運用後、2026-07-01 セッションで **表示倍率 (UI scale) 機能** を追加 → `v1.1.0` を正式リリース (prerelease=false / repo の latest、3 アセット = zip / .sha256 / k-file-setup.exe、CI test→build→Release 全緑)。**ウインドウ・文字・全 widget をパーセンテージで一律拡大縮小** (表示メニュー → 表示倍率: 75/100/125/150/175/200% ラジオ + 拡大 Ctrl++ / 縮小 Ctrl+- / 標準 Ctrl+0)。実装は Qt の `QT_SCALE_FACTOR` をデバイスピクセル段で効かせる方式 = QSS も固定 px も一切書き換えず Win95 レイアウトの px 不変条件 (バナー/バー offset ADR-42 等) を比率のまま保つ (`src/core/ui_scale.py` は Qt 非依存の純ロジック)。倍率は kfile.db `ui_scale_percent` に永続化、`main._apply_ui_scale` が QApplication 生成前に `QT_SCALE_FACTOR` へ反映。**反映は再起動** (QT_SCALE_FACTOR は Qt が起動時に一度だけ読むため。updater の relaunch を流用し「旧プロセス消滅待ち→起動」で IPC 競合を避けて自動再起動、タブ/ウインドウサイズも復元)、100% では env を未設定に戻す = OS 倍率 (ADR-45 PassThrough) に無影響 (ADR-46)。
- **⚠ v1.1.0 の表示倍率バグを `v1.1.1` で修正・出荷済 (2026-07-08、fix commit `1f0ecc8`)。** ユーザー報告「拡大表示は問題ないが、拡大した後 100% に戻して再起動しても 100% に戻らない」。**原因**: 自己再起動 (`_relaunch_app`) は現プロセスの環境を `subprocess.Popen(powershell)` → `Start-Process` 経由で新 exe へ継承する。150% 起動時に `_apply_ui_scale` が現プロセスに立てた `QT_SCALE_FACTOR=1.5` がそのまま子プロセスへ流れるが、新プロセスの `_apply_ui_scale` は「100% では env を触らない」設計だったため継承値 `1.5` が残り、db=100 でも 150% 表示のまま起動していた。**修正**: `_apply_ui_scale` で倍率読取後に必ず一度 `os.environ.pop("QT_SCALE_FACTOR")` してから、100% 以外のときだけ再セットする (DB 読取失敗の既定 100% 経路でも継承値を捨てる)。回帰テスト 3 件追加。**現行 v1.1.0 で 150% のまま固まっている場合の応急復帰**: メニューで 100% を選び直しても (db は既に 100 で `_effective_zoom` も 100 のため) 再起動が走らず直らない → **k-file を完全終了してショートカット/インストーラから新規起動** すればコールドスタートで継承 env が無く 100% で立ち上がる。修正版が Win に載れば以降は再起動でも正しく戻る。
- **Win 実機確認 完了 (2026-07-08 ユーザー確認)**: ①hotfix (150%→100%→再起動で 100% 復帰) ②125〜200% のレイアウト崩れ (端の見切れ / ボタン内文字 / にじみ) — いずれも問題なし。v1.1.2 hotfix 不要、**v1.1 系はクローズ**。恒久の残課題はコード署名のみ。テスト 181→184 件 (`_apply_ui_scale` の env クリア回帰 3 追加。Win venv は symlink 2 件 skip、`test_ipc` 3 件は k-file 実機起動中だと単一インスタンスキー衝突で落ちる既知フレーク = 今回の変更と無関係)。
- **（前記録）`v1.0.0` 正式版を出荷 (2026-06-21)。** β.11 まで実務で安定運用 → 2026-06-21 セッションで v1.0 配布固め 3 点を実装: ①更新 zip の SHA256 整合性検証 (CI が `.sha256` サイドカー出力 → 展開前に照合、不一致は fail-closed で中止、ADR-43) ②Inno Setup インストーラ (`installer/k-file.iss`、ユーザー領域 `%LOCALAPPDATA%\Programs\k-file` に管理者権限なしで導入 → 既存 zip 上書き型 自動更新と両立、ADR-44) ③High-DPI 追従 (`main.py` で PassThrough、ADR-45)。`v0.1.0-beta.12` を切って Win 実機で「インストーラ動作 / 125-150% 表示 / β.11→β.12 自動更新 (バナー + SHA256 照合 + 適用) 全工程」をユーザー確認 → 実務運用で問題なしと判断し 1〜2 週間並走を待たず **`v1.0.0`** を正式リリース (prerelease=false / repo の latest、3 アセット = zip / .sha256 / k-file-setup.exe)。**残る課題はコード署名のみ** (未署名 = 新規インストール時に Win SmartScreen「発行元不明」警告が残る、いつでも追加可)。テスト 152→162 件。
- 経緯 (β 期): **2026-06-05 セッション後半でレイアウト崩れ 2 件を根治し `v0.1.0-beta.8` を切った。①F4 半幅時に INBOX と参照フォルダで「更新列」が片方だけ消えて Name (ファイル名) 列幅が半々にならない現象 (両ペインが別々の viewport で 30px 閾値を独立判定 → 数 px 差が閾値をまたぐと片方だけ更新列が消える。Linux でも幅 831〜835px で再現。MainWindow が両テーブルの実 viewport の小さい方を共通基準に配って判定を一致させる、ADR-38) ②プレビュー表示中に「たまに INBOX だけ極端に狭くなる」現象 (情報行 QLabel が折返し無し = minimumSizeHint が全文幅 → 長いファイル名でプレビューペイン最小幅が 316→993px に膨張し splitter が preview を広げて inbox の幅を奪う。横 SizePolicy=Ignored + 右省略表示に変更、ADR-39)。直前の到達点は 🎉「自動アップデート機構 (案②) が実機で全工程動作」を β.5→β.6 で初確認 + 更新通知バナーの見切れ修正 (β.7、ADR-37)。なお β.1/β.2 同梱 updater は「再起動後無反応」、β.3/β.4 は「再起動後ハング」(cmd を DETACHED 起動すると `tasklist | findstr` パイプがデッドロック) を経て、updater を `cmd バッチ` → `PowerShell + CREATE_NO_WINDOW` に全面作り直し (commit `aa732dc`、ADR-36) で β.5 実機エンドツーエンド成功。③その後さらに更新通知バナーの「インフォメーションバー見切れ」を 2 段で根治: β.9 でバナーの font を 9pt に明示固定 (起動時 `apply_bitmap_font_strategy` が QSS の 9pt を継承 12pt で焼き直していた問題を回避) → それでも Win で文字/ボタンが見切れたため β.10 でステータスバー自体を 16→20px・バナーボタンを 14→18px に拡張 (ADR-40)。2026-06-08 セッションで **(a) ファイルのコピー/切り取り/貼り付け (Ctrl+C/X/V + 右クリック、Explorer 相互運用 CF_HDROP、ADR-41、Win 実機確認済) を追加**、**(b) バナー見切れの真因を特定して根治** — β.10 はバナーとバーを共に 20px に揃えたため `QStatusBar` の上寄せ offset(≈3px) 分が相殺されず**まだ +2px はみ出していた** (= β.10 でも見切れ継続)。真因は「バー実高 ≥ バナー高 + offset + slack」(ADR-42)。バナーを 16px に戻しバー 20px で overflow −2px に。**(c) CI の終了時 segfault を回避** — clipboard テストがグローバルクリップボードを触り offscreen Qt が終了時に落ちていた (mime レベルテストに変更)。これらを束ねて `v0.1.0-beta.11` をタグ切り + Release 公開 (CI: test→build→Release upload 全緑、prerelease + `k-file-windows.zip` 51MB)。現在地は `v0.1.0-beta.11`。次の能動アクションは β.11 への自動更新で コピペ機能 + 既存 3 件 (F4 半幅の列ズレ / 長いファイル名プレビューの inbox squeeze / バナー見切れ) を Win 実機確認 + 業務並走。⚠ **自己更新 UI の宿命**: 「直ったバナーが実際に出る様子」を Win で見るには β.11 を稼働中にさらに新版 (β.12) が要る (バナーは走っている版が描くため)。CI にテスト実行ゲートを追加 (ubuntu で offscreen pytest → 緑時のみ Windows ビルド/Release、`build: needs: test`、commit `9f45d6e`) + セキュリティ評価を実施 (詳細 §8 冒頭)。GitHub 2FA 済 (Authy) / CI テスト済、更新 zip の SHA256 照合・インストーラ/コード署名・High-DPI 確認は今後の課題**
  - M1〜M5b 完了 → 2026-05-25 1 回目 Win 機本番テスト → M5c で業務凍結級バグ + 設計修正 → 2026-05-26 2 回目検証 → M5d で消化 → 2026-05-27 M5e で β 直前 polish + 自動アップデート機構 (案②) → `v0.1.0-beta.1` タグ切り → 2026-05-29 M5f Phase 1 で preview 読込を別スレッド化 → 2026-06-01 M5f Phase 2① で再発フリーズ (一覧走査が主因と判明) に対し folder_scanner を scandir 化 → 2026-06-04 実機でフリーズ再現なし確認 + UI 操作性改善 (リサイズ/外枠/F4/Inbox ソート) → 2026-06-04 外枠を 2 段 4 色 raised に polish + `v0.1.0-beta.2` タグ切り + M5f Phase 3 掃除 (error.log 誤記録 / IPC 非同期化) → 2026-06-05 自動アップデート実機検証で updater のハング根治 (cmd→PowerShell 化、ADR-36) → β.3〜β.6 を順次切り、β.5→β.6 で**案②が実機で全工程動作することを初確認** → バナー見切れ修正で β.7 → 2026-06-05 レイアウト崩れ 2 件 (F4 半幅の更新列同期 ADR-38 / プレビュー情報行の幅暴走 ADR-39) を根治して β.8 → 更新通知バナーの見切れを font 明示 9pt (β.9) + バー高さ 16→20px (β.10) で根治 (ADR-40) → 2026-06-08 ファイル コピー/切り取り/貼り付け (Explorer 相互運用、ADR-41) + バナー見切れの真因 (バー高 ≥ バナー高 + QStatusBar offset。β.10 はまだ +2px はみ出していた) を根治 (ADR-42) + CI 終了時 segfault 回避 → `v0.1.0-beta.11`
  - **フリーズの主因 = 事件フォルダ (= Dropbox を X ドライブにレジストリマウント) 上のファイルの同期 I/O がメインスレッドをブロック** (詳細 §15 ADR-29/ADR-30)。Inbox は全てローカルなので無傷で、事件 (X:) 側操作で固まる非対称と一致
  - **Phase 2① の知見 (ADR-30)**: Phase 1 で消えなかったのは、固まるのが「選択→プレビュー」(I/O 無し) ではなく **一覧の構築 = 事件フォルダ走査** だったため。`Path.iterdir()` + 個別 `stat/is_dir/is_symlink` で 1 事件あたり数千回の metadata 呼び出しが X: を直列ブロックしていた (「stat 単発は速いが stat の山は遅い」)。`os.scandir` 化で列挙数回に削減 (出力は完全同一・非同期化なし = 軸A「作業量を減らす」)
  - **同セッションで「文字の描画モード切替 (ガタガタ/中間/なめらか)」を追加** (commit `f5cbbe2`、フリーズとは独立): モニタ解像度の好みで手動切替 (1080p のドット感 vs 4K の滑らかさ)。**表示メニュー**から選択、**同フォント・同サイズのまま `QFont.StyleStrategy` だけ 3 段階**、kfile.db 永続、起動時復元、**既定はガタガタ=レトロ維持**。詳細 §15 ADR-31
  - 2 回目検証で .k-photo (= 実際は `.kphoto` / `.kevi`) プレビュー / デスクトップフォルダ移動 / IPC ウインドウ単一性 / 日本語名・case_code 衝突 系は **問題なし** と判明
  - **開発のメイン = Linux 本機 / 実際の挙動の修正 = Win 機** が原則 (2026-06-04 ユーザー確認)。実装・リファクタ・テスト・設計判断は Linux 本機で進めて push、Dropbox/X: フリーズ・フォント描画・リサイズの掴み心地など**実機でしか出ない挙動**の確認・修正は Win 機で行う (CLAUDE.md のワークフロー記述と一致)。※ M5f/M5g を Win 機中心で進めた時期に一時「本機 = Win」と記したが、原則は上記
- スタック: Python + PySide6、PyInstaller `--onedir` + zip 配布 (M5c で `--onefile` から切替、起動 3-10 秒→1 秒)
- UI 方針: Windows95/98 風 (**MS Gothic 12pt 埋め込みビットマップ** / 灰色 / beveled / 高密度業務アプリ感)。文字の描画は既定ビットマップ (ガタガタ)、表示→文字の描画 で 中間/なめらか に手動切替可 (ADR-31)。ウインドウは frameless だが Win95/98 風 **2 段 4 色 raised 外枠** (外側 #DFDFDF/#000000 + 内側 #FFFFFF/#808080) + 全辺/全角リサイズを自前実装 (ADR-32/33)
- リポジトリ: https://github.com/windom21-cpu/k-file (public)
- 配布: GitHub Releases (zip、`dist/k-file/` フォルダごと) + **自動アップデート機構 (案②)** で起動時通知 → 1 クリック DL → 再起動で新版反映
- テスト: **210 件** (2026-07-01 に ui_scale 19 件追加、2026-07-08 に `_apply_ui_scale` の env クリア回帰 3 件追加、2026-07-10 に font_fallback 4 件追加、2026-07-15 に case_parse (NFD) 5 件 + case_repo NFC 1 件 + updater_mac 10 件追加、2026-07-27 に file_ops `ensure_suffix` 6 件追加。Win venv は symlink 2 件 skip) (`tests/test_file_ops.py` / `test_undo_ops.py` / `test_inbox_watcher.py` / `test_case_repo.py` / `test_version.py` / `test_updater.py` / `test_updater_mac.py` / `test_preview.py` / `test_folder_scanner.py` / `test_font_strategy.py` / `test_resize_grips.py` / `test_ipc.py` / `test_pane_layout.py` / `test_clipboard_ops.py` / `test_ui_scale.py` / `test_font_fallback.py` / `test_case_parse.py`)。Win venv は symlink 2 件 skip、Linux python3 / CI / Mac では全 210 緑 (Mac は symlink テストも走る)。⚠ `test_updater_mac.py` は生成した sh を実行するため **Windows では全件 skip** (/bin/sh が無い。CI の test ジョブは ubuntu なので必ず走る)。`tests/conftest.py` で widget 対応 QApplication を 1 つ先に用意 (QGuiApplication との衝突で QWidget テストがクラッシュするのを回避)。ローカル実行: `QT_QPA_PLATFORM=offscreen .venv/Scripts/python.exe -m pytest`。**CI は test ジョブ (ubuntu/offscreen で pytest) → 緑時のみ build (`needs: test`、commit `9f45d6e`)** = 壊れた版は自動配布されない。⚠ `test_ipc.py` は本番と同じ単一インスタンスキー (`k-file-instance-v1`) を使うため、**k-file 実機が起動中だと衝突して落ちる** (テスト分離の TODO)。⚠ **offscreen の自動テストでグローバル `QApplication.clipboard()` を触ると終了時 segfault** するため、clipboard 系は mime レベル (`build_file_mime`/`parse_file_mime`) で検証 (ADR-41)

---

## 0. このドキュメントの読み方

最低限読む順:
1. このページ冒頭 (現状サマリ)
2. §1 プロジェクトの全体像
3. §2 設計思想と禁止事項
4. §3 協働方針 → `docs/COLLABORATION.md` も
5. §6 開発ロードマップ / マイルストーン
6. §15 確定した設計判断 (ADR)
7. §8 次にやること

---

## 1. プロジェクトの全体像

### 何を作るか
**案件ドキュメント作業台** — 法律実務に特化した **2/3 ペイン型ファイラー**。
未整理 PDF・画像・FAX 結果・スキャン文書 (Inbox 側) と複数の事件フォルダ (出ていく側) を横並びで一体表示し、Inbox から事件サブフォルダへの投入を最速で行う。同時に各事件フォルダタブは小型ファイラーとして機能し、ファイルの閲覧・既定アプリで開く・名前変更・削除・事件をまたぐ移動など **通常のファイル操作も完備** する。

「紙の机・事件棚・未処理トレー」をデジタル上で再構築する。Explorer の完全代替は目指さないが、**案件文脈の中では Explorer を開かなくても済む** 状態を維持する。そのため任意のフォルダもタブで開ける汎用ファイラー機能を併せ持つ (詳細 §2 / §15 ADR-2)。

### 想定運用
- 日常的に scan / Desktop / 作業フォルダに集積される未整理ファイルを、**統合 Inbox** で一覧
- 進行中の事件 (5〜15 件程度) を **タブで同時に開いておく** — 各事件フォルダは小型ファイラー
- Inbox から事件のサブフォルダ (`1_文書 / 2_発信 / 3_受信 / 4_資料 / 5_申立書類 / 6_訟務資料`) へ **Alt+0〜9 / 右クリックメニュー / D&D で投入** (rename ダイアログ → Enter 確定)
- 事件をまたぐ移動・事件内での整理・既定アプリで開く等もこのツール内で完結

事件フォルダ自体は既存事件管理システム **K-SystemZ** が管理しており、本ツールはこれを **読み取り専用で参照** する (詳細 §4)。本ツールは事件管理そのものは行わない。

### 何を作らないか
- Explorer の完全置換 (任意フォルダもタブで開けるが、フォルダ既定ハンドラの OS 乗っ取りはしない — §15 ADR-2)
- 事件管理機能 (K-SystemZ の領分)
- モダン Web 風 / ミニマル / マテリアル UI
- クラウド連携 (ローカル完結)
- 独自ファイル形式 (実ファイル主義)
- タッチ UI / アニメーション / 半透明 / ダークモード
- ツリービューによる事件フォルダ表示 (200 ファイル/事件規模で見にくいため禁止、サブフォルダタブ + フラット一覧で実装)

---

## 2. 設計思想と禁止事項

### 不変の制約
- **アクティブな事件タブ = 閲覧かつ投入先**。「投入先」を別概念として持たず、現在開いているタブそのものが投入先となる。これにより操作は最速 (タブ切替 = 投入先切替)。
- **誤投入対策は「可視化 + 回復」で担保** (「確認」ではない):
  - アクティブタブを強い色 (紺地白文字 + 事件ごと自動配色 + 太字) で目立たせる
  - タブ名そのものに事件名が出ているので、投入時の視覚的確認が常時成立
  - **投入履歴 (F12)** — サムネイル付きの全投入操作リスト。各行から個別 Undo 可能
  - **Ctrl+Z** で直前操作の Undo
- **6 分類は基本スキーマ**。事件フォルダ内のサブフォルダを **実フォルダから動的読み取り** し、`\d_.*` パターンの先頭 9 個を **Alt+1〜9 に順に繰り上げ割当** (欠番があれば次のものが上がる)。10 個目以降のサブフォルダは Alt 割当なし・クリック専用。
- **事件フォルダの中身はサブフォルダボタン + フラット一覧** で表示 (ツリー禁止、200 ファイル/事件規模で見にくいため)。サブフォルダボタンには件数バッジを付ける。
- **サブフォルダ操作は「左クリック＝閲覧 / Alt・右クリック＝投入」で分離** (詳細 §15 ADR-1):
  - 左クリック = そのサブフォルダの中身を表示するだけ (ファイルは動かさない)
  - Alt+0〜9 = 選択中の Inbox ファイルを投入。右クリックメニュー / D&D もマウス投入手段
- **「事件フォルダ直下」ビュー** (Alt+0、ボタン番号 0): どのサブフォルダにも入っていない事件フォルダ直下のファイルを表示。Explorer を開かず直下ファイルを扱えるようにする。
- **サブフォルダ内のネストフォルダはファイル一覧に「フォルダ行」として表示** (詳細 §15 ADR-3): 子フォルダを一覧先頭に行で並べ (フォルダアイコン + サイズ欄「フォルダ」)、ダブルクリックで中へ入る。戻るはパンくず (「事件フォルダ:」バーを拡張)。何階層でも可。縦一覧なので子フォルダが多くてもスクロールで対応。ツリービューではない (常に 1 フォルダのフラット一覧)。
- **投入操作は「Copy → 検証 → 元削除」を 1 アクション**: 途中失敗時は元ファイルが残るため安全。Undo で完全復元可能。
- **投入時にファイル名を rename** (Enter で確定、**Esc で「元名のまま投入」を確定**、最近使った名前を候補表示)。
- **ファイル名衝突は自動連番 + ステータスバー通知** (例: `受領書.pdf` 既存なら `受領書 (2).pdf`、通知「衝突を回避して (2) を付与」)。確認ダイアログは出さない。
- **削除は OS ごみ箱 + 自前履歴** のハイブリッド。Del キーで OS のごみ箱に送りつつ drop_history に経路記録、Ctrl+Z で復元試行 (失敗時は「OS のごみ箱から手動復元してください」と通知)。
- **事件をまたぐ D&D は Move** (Dropbox 30 日履歴 + 自前 Undo が保険)。
- **UI は Win95/98 業務アプリ感を絶対遵守** (詳細 `docs/UI-PRINCIPLES.md`)。タイトルバーも自作 (Frameless + 自前タイトルバーウィジェット)。
- **K-SystemZ DB は読み取り専用** (`mode=ro`)。k-file 自身の状態は別 DB (`kfile.db`) に持つ。

### Inbox 表示ルール
- デフォルトは PDF + 画像 (jpg/png/tiff) のみ。`.lnk` / `.txt` / フォルダ等は非表示。
- ファイル単位の「無視」フラグで個別除外 (実ファイルは触らない)。
- 更新日時フィルタを設定可能 (例: Desktop は「7日以内」)。
- 監視対象 (scan / Desktop / 作業フォルダ) は **(c) ハイブリッド**: デフォルトは統合一覧 + 出所列で識別、フィルタタブ (全て / scan / Desktop / 作業) で出所別に絞り込み可能。

### 事件フォルダの取得方針
- **K-SystemZ DB を読んで事件リスト** を持つ (案件名・case_code・依頼者名で検索)
- **タブ追加経路** (M5/M6 で実装):
  - 「事件を開く」ダイアログ (Ctrl+O) — 検索 → 選択
  - フォルダを k-file ウインドウに **D&D** で追加
  - コマンドライン引数: `k-file.exe "C:\path\to\folder"` — K-SystemZ や他ツールからの呼び出し用
  - Explorer 右クリック「k-file で開く」 — Windows シェル拡張で登録 (M6 polish)
- **K-SystemZ 側改修は必須ではない** (上記コマンドライン引数で十分連携可能)。

### 禁止事項
- HANDOVER.md の勝手更新 (明示依頼時のみ)
- レトロ UI 方針からの逸脱
- 確認ダイアログの追加 (Undo・履歴で対処)
- K-SystemZ DB への書き込み (RO 厳守、Dropbox 同期下のため競合リスク)
- 独自ファイル形式の導入 (実ファイル主義)
- ツリービューでの事件フォルダ表示 (常に「サブフォルダボタン + フラット一覧」、ネストはフォルダ行 + ドリルダウン)
- サブフォルダボタンのクリックでの投入 (クリックは閲覧専用、誤投入防止 — §15 ADR-1)
- 巨大な抽象化 (MVP は単純さ優先)

---

## 3. ユーザーとの協働方針

詳細 → `docs/COLLABORATION.md`

要点:
- 素人前提・先回り提案・趣旨読み取り
- 長期目的を見失わない (architecture-first)
- 「分かりやすい説明」と「妥協した実装」を取り違えない

---

## 4. アーキテクチャ詳細

### レイヤ構成
- `src/ui/` — PySide6 widget 群 (Qt 依存)
- `src/core/` — ドメインロジック (Qt 非依存、ユニットテスト可能)
- `src/infra/` — 永続化・OS 連携 (SQLite、ファイル操作、外部 DB 連携)

### UI レイアウト (主画面)
```
┌─ 自作タイトルバー (Win95 風: 紺地白文字 + システムメニュー + 最小化/最大化/×) ─┐
├─ メニューバー (ファイル / 編集 / 表示 / ツール / ヘルプ) ───────────────────┤
├─ 事件タブ: ▶[A 山田 損害賠償]◀  [B ㈱A 売買]  [C 鈴木 離婚]  +  [全事件…]─┤
├──────────┬───────────────────────────────────┬────────────────────┤
│          │ R060200042 山田太郎 損害賠償      │                     │
│  Inbox   │ ─────────────────────────────    │                     │
│          │ [1_文書][2_発信][▶3_受信(5)◀]    │   プレビュー        │
│ 全/scan  │ [4_資料][5_申立][6_訟務(12)]      │   (PDF / 画像)      │
│ /Desk/作業│ ──────────────────────────       │                     │
│ ──────── │ 検索 [______]  並び順 [日付↓ ▼]  │   M2 で実装         │
│ • a.pdf  │ Name        更新日       サイズ   │                     │
│ • b.pdf  │ • 受領書    5-20    2.3MB ←選択  │                     │
│ • c.pdf  │ • 連絡書    5-19    1.1MB         │                     │
│ • d.pdf  │ • FAX結果   5-19    340KB         │                     │
│          │                                    │                     │
├──────────┴───────────────────────────────────┴────────────────────┤
│ ステータスバー: 直近 — 受領書.pdf → 3_受信 (Ctrl+Z で取消)            │
└──────────────────────────────────────────────────────────────────┘
```

### 状態モデル
- **事件タブ = 閲覧 + 投入先 (一体)**。アクティブタブの事件が常に投入先。タブ切替で投入先も切替。
- **タブ強調**: アクティブタブは紺地白文字 + 太字 + 事件ごとの自動配色枠で誤認防止。
- **同時に開くタブ**: 5〜15 が想定。100 事件の全件は「事件を開く」ダイアログで検索 (Ctrl+O)。
- **Inbox**: (c) ハイブリッド構成 — デフォルトは統合一覧 + 出所列、フィルタタブで scan/Desktop/作業 別表示。

### 主要操作
| 操作 | 方法 |
|---|---|
| サブフォルダの中身を見る | サブフォルダボタンを左クリック (閲覧のみ・投入しない) |
| Inbox → サブフォルダ投入 | Inbox で選択 → Alt+0〜9 (rename ダイアログ → Enter 確定 / Esc で元名のまま投入) |
| Inbox → サブフォルダ投入 (マウス) | サブフォルダボタンへ D&D、右クリック →「ここへ投入」、中央コマンドストリップ ▶▶ |
| Inbox 選択を無視 / 解除 | 右クリック → 「無視」、または中央コマンドストリップ ✕ |
| 親フォルダへ戻る (ネスト中) | ファイル一覧最先頭の `..` 行をダブルクリック、もしくはパンくず |
| 既定アプリで開く | ファイルでダブルクリック / Enter |
| ファイル名変更 | F2 |
| 事件フォルダ自体の名前変更 | Shift+F2 |
| プレビュー開閉 (1:1 ↔ 1:2:2) | F3 |
| 削除 | Del (確認なし、OS ごみ箱 + 自前履歴) |
| 別事件タブへ移動 | D&D = Move (Dropbox 30 日履歴 + 自前 Undo が保険) |
| Undo | Ctrl+Z |
| 投入履歴 (サムネ付) | F12 |
| 事件を開く (ダイアログ) | Ctrl+O |
| フォルダ D&D で事件タブ追加 | k-file ウインドウへフォルダを D&D |
| サイズ列 KB/MB 切替 | サイズ列ヘッダーを右クリック → メニュー |
| 列ソート | ヘッダー左クリック (両ペインとも) |

### K-SystemZ 連携
- **読み取り専用 DB 参照**: 起動時に `ksystemz.db` を `mode=ro` で開き、`cases` (case_code, case_name, status, case_type 等) と `office_info` (`doc_root_path` / `doc_root_path_mac`) を読む。
- **事件 → 実フォルダ解決**: `doc_root_path` 直下を `{case_code}*` で前方一致検索 (K-SystemZ の `GET /api/cases/{id}/open-folder` と同じロジック)。
- **タブ追加経路**:
  - 「事件を開く」ダイアログ (Ctrl+O) — ksystemz.db から事件検索 → 選択
  - フォルダを k-file ウインドウに D&D
  - コマンドライン: `k-file.exe "C:\path\to\folder"` (外部ツールからの呼び出し用、K-SystemZ 改修なしで連携可)
  - Explorer 右クリック「k-file で開く」 (M6 でシェル拡張を登録)
- **K-SystemZ 側改修は必須ではない**。任意で K-SystemZ の `os.startfile(path)` を `subprocess.Popen(["k-file.exe", path])` に変えれば自動連携できるが、必須ではない (M6 polish 扱い)。
- **書き込み厳禁**: ksystemz.db は Dropbox 同期下にあるため、k-file は絶対に書き込まない。k-file 自身の状態は別 DB (`kfile.db`) に持つ。

### コンポーネント分離 (予定)
- `core/case_repo.py` — K-SystemZ DB の RO 読み出し + 事件→実フォルダ解決
- `core/file_ops.py` — Copy→検証→元削除、Move (cross-case)、自動連番衝突回避、send2trash 削除、Undo 用履歴
- `core/inbox_watcher.py` — 監視対象フォルダの変更検知 (QFileSystemWatcher)
- `core/folder_scanner.py` — 事件フォルダ内のサブフォルダ動的取得 + `\d_.*` パターンの先頭 9 個を Alt+1〜9 に繰り上げ割当 + ネストフォルダ走査
- `infra/kfile_db.py` — k-file 専用 SQLite (kfile.db) ラッパー
- `ui/title_bar.py` — Win95 風自作タイトルバー (Frameless + 自前。minimal モードでダイアログにも流用)
- `ui/main_window.py` — メインウインドウ全体組立
- `ui/pane_header.py` — ペイン見出し (タイトル + 上下の彫り込み線) ※実装済
- `ui/inbox_pane.py` — 左 Inbox ペイン (出所フィルタ + 統合一覧)
- `ui/case_pane.py` — 中央事件フォルダペイン (サブフォルダボタン + フラット一覧)
- `ui/preview_pane.py` — 右プレビューペイン
- `ui/about_dialog.py` — Win95/98 風バージョン情報ダイアログ ※実装済
- `ui/history_view.py` — 投入履歴 (F12) サムネ付き

---

## 5. 技術スタック

| 領域 | 採用 | 備考 |
|---|---|---|
| 言語 | Python 3.11+ | Win11 標準 / 配布 runner と揃える |
| GUI | PySide6 (LGPL) | PyQt6 ではなく PySide6 (Qt for Python 公式) |
| パッケージング | PyInstaller | `--onedir` + zip 配布 (M5c で確定) + Inno Setup インストーラ (ADR-44) |
| CI | GitHub Actions (windows-latest) | k-pdf3 と同じ流儀。test (ubuntu/offscreen) → build (needs: test) |
| 配布 | GitHub Releases | インストーラ + zip。**自動アップデート (案②、ADR-27) + SHA256 検証 (ADR-43)** 実装済 |

---

## 6. 開発ロードマップ / マイルストーン

詳細 → `docs/VERSION-BUMPING.md`

- **M1 スケルトン (✅ 2026-05-22 完了)**: PySide6 起動 + Win95 QSS + 自作タイトルバー (14px) + 事件タブ (アクティブ強調、中央ペイン内) + 3 ペイン 1:2:2 (Inbox / 事件フォルダ / プレビュー) + 中央ペイン左右の sunken 縦枠で視覚分離 + サブフォルダボタン + 件数バッジ + 行高 14px + ステータスバー (全てダミーデータ)
- **M2 実ファイル接続 + プレビュー (✅ 2026-05-22 完了)**: 事件フォルダ実読込 (`core/folder_scanner.py`)、Inbox 実読込 + QFileSystemWatcher 自動更新 (`core/inbox_watcher.py`)、PDF/画像プレビュー + 複数ページのページ送り (QPdfView / QPixmap)、PDF + 画像フィルタ、kfile.db + 無視機能 (`infra/kfile_db.py`)、ネストフォルダのフォルダ行表示。残: 更新日時フィルタ (設定ダイアログ要・M3 以降)
- **M2 補強 — UI 詰め 2 (✅ 2026-05-23 完了)**: `..` 行 / 下部ファンクションキーバー / Shift+F2 事件フォルダ rename / F3 プレビュー開閉トグル / 動的レイアウト (Inbox 幅 ≒ ファイル一覧幅) / 中央コマンドストリップ / Inbox 列を参照フォルダに統一 + ソート / サイズ KB 統一 + 右クリックで KB/MB / Inbox 右枠と CasePane 左枠を sunken 対称化。詳細 §7
- **M3 投入 + cross-case 移動 (✅ 2026-05-23 完了)**: `core/file_ops.py` (Copy→検証→元削除 / Move / 衝突自動連番 / send2trash)、Alt+0〜9 / 右クリック / D&D で即時投入 (rename ダイアログを挟まない — ADR-7)、**F2 = 単独 rename ダイアログ** + recent_names 候補、cross-case D&D Move (同名サブフォルダ自動マッピング)、`drop_history` 記録、ステータスバー反映、Inbox 更新日時フィルタ (cutoff_days)。詳細 §7
- **M4 Undo + 削除 + 履歴 (✅ 2026-05-23 完了)**: Del / F8 / − ボタン → OS ごみ箱 (`file_ops.trash`) + 履歴記録、Ctrl+Z Undo (inject/move/rename — trash は除外 ADR-13)、↶ ボタン enable 状態管理、F12 投入履歴ビュー (テキスト版、各行から個別 Undo)、「ごみ箱を開く」(編集メニュー) で Windows ネイティブ Recycle Bin を起動。サムネは後回し
- **M5 K-SystemZ 連携 + 設定 + セッション復元 (✅ 2026-05-23 完了)**: 「事件を開く」ダイアログ (Ctrl+O) で `core/case_repo.CaseRepo` 経由の RO 検索 (cases + case_persons + persons join、active_only フィルタ)、複数事件タブ同時開き、セッション復元 (`open_tabs` テーブル)、フォルダ D&D で事件タブ追加 (mainwindow への drop イベント)、設定ダイアログ (`ui/settings_dialog.py` Inbox 監視先 / ksystemz.db パス 編集)、事件ショートカット (B 内の A symlink) のダブルクリックで A タブへ切替 (ADR-16)。起動時タブ自動 load 撤去 (ADR-15)。**ksystemz.db 本体は持ち出さずモック (`tests/fixtures/build_mock_ksystemz_db.py`) で Linux 実装 → Win 機検証フロー** (詳細 §8)。Win 機検証完了で **β タグ** (v0.1.0-beta.1) 開始予定
- **M5b UX polish (✅ 2026-05-24 完了)**: β 配布前の磨き込みセッション。詳細 §7 (M5b セクション)。主要点:
  - **MS Gothic 12pt 埋め込みビットマップを全 widget に強制適用** — Qt 既定のベクトル AA を上書き (ADR-17)
  - **複数選択対応** (両テーブル ExtendedSelection): Shift/Ctrl で多選択 → D&D / Del / Alt 投入が batch 化
  - **D&D 視覚フィードバック**: ドラッグ中の黄色付箋 + drop ターゲット強調
  - **F6 雑記録 / F7 一時保管** クイック起動 (kfile.db settings)
  - **タブキーで Inbox ↔ 中央ファイル一覧 を往復**、Enter キー / ダブルクリックで OS 既定アプリ起動
  - **ファイル一覧/タブ右クリックメニュー** (Explorer で開く / フルパスコピー / 他を閉じる 等)
  - **プレビュー上部固定ヘッダー** (ファイル名 / サイズ / 更新日 / ページ数)
  - **ステータスバー 2 分割** (左 = showMessage / 右 = 選択ファイル フルパス)
  - **ウインドウサイズ永続化**、Inbox/中央ファイル名列の幅同期 (ADR-18)、孫フォルダへ Inbox D&D 投入、KB/MB 切替時にソート維持、サブフォルダボタン末尾省略 (…)
  - **UI 整理**: 半角カタカナ メニュー (ﾌｧｲﾙ / ﾂｰﾙ / ﾍﾙﾌﾟ) と「参照ﾌｫﾙﾀﾞ」、タイトルバー = `K-FILE`、`<DIR>` (フォルダ行)、`.PDF` 大文字拡張子、削除ボタン (無視と分離)、「他事件へ」→ `↗` アイコン化、ダイアログは 9pt + raised 外縁 2px 内側マージン
- **M5c 本番テスト対応 + polish (✅ 2026-05-25 完了)**: 1 回目 Win 機本番テスト報告
  (`/home/sk/デスクトップ/260525k-fileテスト結果.txt`) を受けた緊急対応。詳細 §7。主要点:
  - **プレビューファイルロック解放**: `QPdfDocument` がファイルハンドルを保持して
    削除/移動/リネームが失敗していた業務凍結級バグ。`PreviewPane.clear()` で
    明示 close + 操作前 / F3 閉 / ウインドウ非アクティブ / Inbox↔参照フォルダ
    間 focus 切替で呼ぶ (ADR-22)
  - **タブ氏名抽出**: `R08020011文書フォルダ(田中太郎)売買` 形式の事件フォルダ
    名から「依頼者名 + 事件名」を抜き出してタブ表示 (半角/全角括弧両対応、
    旧スペース区切りも後方互換)
  - **単一インスタンス + IPC (M6b)**: `QLocalServer/QLocalSocket` (`src/ipc.py`) で
    2 つ目以降は primary にパス送信 → exit。K-SystemZ から連打しても 1 ウインドウ
    にタブ集約 (ADR-20)
  - **Inbox 設計転換**: ホワイトリスト撤去 → ブラックリスト方式
    (`.tmp/.DS_Store/Thumbs.db/desktop.ini` 等のみ除外、`.k-*` は明示的に通す)。
    フォルダも Inbox に出して Alt+0〜9/D&D/右クリックで事件サブフォルダに丸ごと
    移動可能 (`file_ops.inject` にフォルダ分岐)。Inbox フォルダ行ダブルクリックで
    事件タブとして開く (ADR-19)
  - **0KB スキャン抑制**: 0 バイト & 更新 5 秒以内は書き込み中扱いで非表示。
    `InboxWatcher` に 700ms debounce + 5.5 秒後 follow-up refresh
  - **重複ソース dedupe**: `list_inbox_files` で resolve 済みパス重複を排除
    (ユーザー設定で Desktop 行が 2 件並んで 2 倍表示される事故への保険)
  - **テキスト/JSON プレビュー**: `.txt/.log/.md/.csv/.tsv/.ini/.cfg/.json/.k-photo`
    を QPlainTextEdit で表示。JSON は indent=2 整形、64KB cap、UTF-8 → CP932 →
    latin-1 文字コードフォールバック
  - **更新列 = YY-MM-DD HH:MM** に統一 (両ペイン)、列幅 110 → 130
  - **サイズ列 = カンマ区切り + ヘッダー単位** (`ｻｲｽﾞ (KB)` / `ｻｲｽﾞ (MB)` 動的切替)
  - **K-SystemZ 連携技術対応**: ksystemz.db RO 接続と kfile.db に `PRAGMA busy_timeout=5000`、
    起動致命例外を `%APPDATA%\k-file\error.log` に追記、PyInstaller を `--onedir` 化
    + CI で zip 化して artifact / Release upload (ADR-21)
- **M5d Win 2 回目検証フォロー + cross-case Copy + K-SystemZ 連携詰め (✅ 2026-05-26 完了)**:
  2026-05-26 Win 機 2 回目検証で見つかった追加バグの修正と、ユーザー要望の
  新機能を追加。詳細 §7 (M5d セクション)。主要点:
  - **F2 リネーム Win ファイルロック根治 (ADR-23)**: M5c の `QPdfDocument.close()` だけでは
    Win 上で PDFium がファイルハンドルを保持し続けるケースが残っており、F2 → OK 時に
    「別のプロセスが実行中です」エラーで rename 失敗。`QBuffer` 経由で bytes を
    in-memory 読込みする方式に変更 → Qt 側にファイルハンドルを持たせない
  - **F2 中の preview 維持**: `_internal_modal_count` フラグで `changeEvent` の
    `ActivationChange` 経由 preview clear をスキップ。「プレビューを見ながら
    リネーム」操作を実現 (ADR-22 補足)
  - **選択ドリフト修正 (ADR-24)**: Inbox / CasePane の `_populate` で「rebuild 前
    に選択 path 集合を保存 → rebuild + sort 後に同 path を再選択」する処理を追加。
    Inbox auto refresh や rename refresh で「同じ row index = 別ファイル」になり
    意図と違うファイルを操作する事故を防ぐ。multi-select 対応
  - **cross-case Copy 動線 2 系統 (ADR-25)**: 事件 A → 事件 B にファイルをコピー
    する動線が無かった。Ctrl+D&D (Win Explorer 流儀、自動マッピング) + 右クリック
    「他事件へコピー / 移動 → サブフォルダ明示」の 2 系統で追加。`file_ops.copy`
    新設、`undo_ops` に "copy" 対応 (Ctrl+Z で dst を OS ごみ箱へ)、MainWindow に
    共通ヘルパ `_do_cross_case_op(op, target_case_root, resolver, src_paths)`
    でロジック集約
  - **K-SystemZ サブアプリ拡張子対応**: 実拡張子は `.kphoto` / `.kevi` (ハイフン
    無し) と判明 (`.k-photo` は誤称)。Inbox は既存ブラックリスト方式で問題なく
    通過するが、dotfile 例外パターンを `.k-` 始まり → `.k` 始まりに緩和、
    プレビュー JSON 対象に `.kphoto` / `.kevi` を追加 (`.k-photo` も後方互換維持)
  - **K-SystemZ 側の追従対応 (k-file 側変更不要)**: `_is_kfile_running()` 撤去
    + `psutil` 依存削除 (ADR-20 IPC 前提)、`--onedir` 配布対応マニュアル更新、
    サブアプリ JSON は絶対パス記憶なし設計で堅牢 (返信書: `X:\K-system\k-systemz向け_k-file連携状況_260526.md`)
  - **2 回目検証で問題なしと確認できた項目**: `.kphoto`/`.kevi` プレビュー、デスクトップ
    フォルダの Inbox → 事件サブフォルダ移動、IPC によるウインドウ単一性、日本語
    フォルダ名 (㈱、㊗ 等) のパス解決、case_code 前方一致衝突 — いずれも実環境で
    支障なし。残るは β タグ + 自動アップデート機構の検討のみ
- **M5e β タグ準備 polish + 自動アップデート (✅ 2026-05-27 完了、`v0.1.0-beta.1` タグ切り)**:
  Win 機 β 配布前の最終 polish と、ユーザー要望「自分で DL + 古いの消すのがだるい」を
  受けた自動アップデート機構 案② の実装。詳細 §7 (M5e セクション)。主要点:
  - **自動アップデート機構 案② 実装 (ADR-27)**: 起動時に裏で GitHub Releases API
    チェック → 新版あれば status bar に通知バナー → 「更新...」クリックで zip 自動 DL
    (進捗ダイアログ) → 「再起動して適用」で updater バッチ生成 + detached 起動 +
    k-file 終了 → updater が旧フォルダ退避 + zip 展開 + 新版起動 + .old 削除
  - **`v0.1.0-beta.1` タグ切り (1ff5e87)**: CI 成功で Releases に prerelease として
    `k-file-windows.zip` upload 済。これ以降の更新は自動アップデート通知が走る
  - **ファイル名 絞込検索 (Ctrl+F、ADR-26)**: 中央ペイン breadcrumb 右端に 🔍 アイコン
    + 折り畳み式 LineEdit。空白区切り AND 検索 (大小無視 部分一致)、件数表示
    「N / M 件」、サブフォルダ/タブ切替で自動クリア
  - **defensive preview clear の撤回 (ADR-28)**: ADR-22 で多数置いた防御 clear() を
    ADR-23 (QBuffer in-memory) で不要になった箇所から撤去。`changeEvent` の
    ActivationChange と F3 close で preview を維持 → ウインドウ外クリックや別アプリ
    切替で preview が消えなくなり業務感が向上
  - **選択追従 + プレビュー連動 修正**: `_restore_selection_by_paths` を bool 返却化
    + 旧選択クリア、`_populate` に「同 row index 隣接行」フォールバック (削除/移動後)、
    `select_path_in_table` / `select_path` を `_restore_selection_by_paths` に統一
    (= 点線囲いのみ・濃紺なし事故の根治)、`_on_selection` / `_on_table_selection`
    で選択 0 件なら必ず "" emit (clearSelection 後の stale path 再 emit 防止)
  - **Inbox→事件投入後の focus 設計検討**: 当初「移動先 case_pane に focus 追従」で
    実装 → 実際使ってみるとキーボード連続さばきで Tab 戻りが煩雑と判明 → **「ソース
    側 (Inbox) で隣接行に fallback」に転換** (より高頻度の workflow を優先)
  - **Name 幅同期の補強 (ADR-18)**: `case_pane.subfoldersChanged` /
    `inbox_pane.inboxChanged` を `_apply_pane_layout` にフック (リネーム/移動後に
    bal 崩れが起こり得るケースの保険)
  - テスト: 67 → 102 件 (version 23 + updater 12 追加) 全緑
- **M5g UI 操作性 + 外枠 polish + Phase 3 + β.2 (✅ 2026-06-04 完了、`v0.1.0-beta.2` タグ切り)**: 全辺/全角リサイズ + Win95 風外枠 + F4 半幅 + Inbox 名前順 (M5g、ADR-32/33/34) → 外枠を 2 段 4 色 raised に作り直し (ADR-33 更新) → M5f Phase 3 掃除 (正常終了の error.log 誤記録停止 + IPC 受信非ブロック化、ADR-35) → M5f 根治 + M5g + 外枠を束ねて `v0.1.0-beta.2` prerelease。詳細 §7 (M5g/M5h)。テスト 102 → 138 (resize_grips/font_strategy/folder_scanner/preview/ipc 追加)
- **M6 配布**: コマンドライン引数 `k-file.exe "path"` 対応 (M6a 完了)、Explorer 右クリック「k-file で開く」シェル拡張、任意フォルダをタブで開く汎用ファイラー化 (M6a 完了)、PyInstaller `--onedir` + GitHub Actions ビルド (M5c 完了)、**自動アップデート機構 案② (M5e で実装済)**、Win 機で業務並走 → v1.0 stable
  - ※フォルダ既定ハンドラの OS 乗っ取りは行わない (§15 ADR-2)。literal な「Explorer ダブルクリック→k-file」は、やるとしても Win 実機実験 → 上級者向け自己責任トグル止まり
- **M6c 自動アップデート機構 (✅ M5e で案② を実装完了)**: 起動時 GitHub Releases
  API チェック → 通知 → 自動 DL + 自動適用 + 再起動。詳細 §15 ADR-27。差分更新 (案③)
  は法律実務系業務アプリでリスク高 (アップデート途中で起動不能) のため v1.0 安定期まで保留
- **M7 v1.0 配布固め + 正式リリース (✅ 2026-06-21、`v1.0.0` 出荷)**: 更新 zip の SHA256 整合性検証 (ADR-43) + Inno Setup ユーザー領域インストーラ (ADR-44) + High-DPI PassThrough (ADR-45) を実装。`v0.1.0-beta.12` で Win 実機確認 (インストーラ動作 / 拡大率 125-150% / β.11→β.12 自動更新の全工程) → 実務運用で問題なしと判断し `v1.0.0` を正式リリース (prerelease=false、repo の latest)。残課題はコード署名のみ。テスト 152→162。
- **M8 表示倍率 (UI scale) + 正式リリース (✅ 2026-07-01、`v1.1.0` 出荷)**: ウインドウ・文字・全 widget をパーセンテージで一律拡大縮小する機能 (ADR-46)。Qt の `QT_SCALE_FACTOR` をデバイスピクセル段で効かせ QSS/固定 px を無改変のまま比率スケール、反映は updater relaunch 流用の自動再起動。表示メニュー → 表示倍率 (75/100/125/150/175/200% + Ctrl++/-/0)。`v1.1.0` を正式リリース (prerelease=false、repo の latest)。テスト 162→181。**残: Win 実機で 125〜200% のレイアウト崩れ確認** (崩れたら v1.1.1 hotfix)。**2026-07-08: 「100% に戻して再起動しても拡大が残る」バグ (自己再起動時の `QT_SCALE_FACTOR` 環境変数継承) を `_apply_ui_scale` で毎回 pop する形に修正 (commit `1f0ecc8`) → `v1.1.1` として正式リリース出荷。同日 Win 実機確認 (hotfix 復帰 + 125〜200% 崩れなし) 完了 → v1.1 系クローズ。詳細は現状サマリ冒頭を参照。**
- **M10 Mac 実務投入の詰め + 正式リリース (✅ 2026-07-15、`v1.2.1` 出荷)**: ①事件タブが空になるバグを修正 (macOS の NFD ファイル名、ADR-47) ②**Mac 用アプリ内自動アップデート** (.app 差し替え型 sh updater、ADR-48) — Phase 3 の積み残しを解消し、Mac も Win と同じワンクリック更新に。CI mac ジョブに SHA256 サイドカーを追加。テスト 188→204。**Mac は v1.2.1 だけ手動導入が必要** (更新機構を積んだ版自体は自動では入らないため。コマンドは現状サマリ冒頭)
- **M9 macOS (Apple Silicon) 対応 + 正式リリース (✅ 2026-07-10、`v1.2.0` 出荷)**: Phase 1 = CI `build-mac` + spec darwin 分岐で `k-file.app` 生成 → Phase 2 = Mac 実機チェック全項目クリア (メニューバー非表示バグ修正 `4b21694` のみ) → Phase 3 前半 = IPAゴシック同梱フォールバック (`src/ui/font_fallback.py`、システムフォント優先・欠落環境のみ代替、ライセンス全文同梱)。`v1.2.0` 正式リリース (latest、`k-file-macos.zip` 初同梱)。詳細 `docs/MAC.md`。残: Mac 用自動アップデート (シェルスクリプト版 updater) / コード署名 (Win)

### 確定したショートカット体系 / サブフォルダ操作 (原仕様の F1〜F6 から変更済)
- **サブフォルダボタン 左クリック**: そのサブフォルダの中身を表示 (閲覧のみ・ファイルは動かさない)
- **Alt+0〜9**: 選択中の Inbox ファイルを投入 (0=事件フォルダ直下 / 1〜9=サブフォルダ先頭 9 個)。Inbox 未選択時は閲覧のみ。即時投入 (ダイアログなし)
- **サブフォルダボタン 右クリック**: 投入メニュー (D&D 以外のマウス投入手段)
- **中央ストリップ `>1`〜`>0`**: Alt+N 相当の動的ボタン群 (現在事件のサブフォルダ構成に追従)
- **中央ストリップ `<<`**: 中央選択ファイル → OS デスクトップへ戻す (一時保留)
- **F2**: ファイル/フォルダ名変更 (Windows 標準) — 中央 / Inbox 両方で動く
- **Shift+F2**: 事件フォルダ自体の rename ダイアログ (滅多に使わない用途、case_code 変更時は警告)
- **F3**: プレビュー開閉トグル (1:1 二カラム ↔ 1:2:2 三カラム、初期は二カラム)
- **F5**: Inbox 更新 (Windows 標準)
- **Del / F11**: 選択ファイル/フォルダを OS ごみ箱へ送る (中央 / Inbox 両方)。v1.3.0 で F8 → F11 へ移動
- **F1**: OS のごみ箱を開く (v1.3.0〜。編集→ごみ箱を開く と同じ)
- **F6 / F7 / F8 / F9**: クイック起動フォルダ 1〜4 件目をタブで開く。5 件目以降は **Shift+F6〜F9** →
  Shift+F1/F3/F4/F5/F11/F12 (v1.3.0〜。登録はツール→設定、割当表は `core/quick_launch.SLOTS`)
- **F12 / 編集→投入履歴**: 投入履歴ビュー (各行から個別 Undo)
- **編集→ごみ箱を開く**: OS のごみ箱ウインドウを起動 (削除の復元動線)
- **Ctrl+O**: 事件を開くダイアログ (ksystemz.db 検索 + 事件タブ追加)
- **Ctrl+Z / 編集→元に戻す**: Undo (inject/move/rename。trash は OS ごみ箱右クリックに委譲 — ADR-13)
- **Ctrl+Q**: 終了
- 下部ファンクションキーバー (DOS ファイラー風) に F1〜F12 を全 12 枠表示、未実装は薄色グレー (v1.3.0 時点: F10 以外すべて割当済。F6〜F9 はクイック起動の登録状況で enable)

---

## 7. 実装済み機能カタログ

### M1 (2026-05-22 完了)
- ✅ PySide6 6.11 / Python 3.12 起動
- ✅ Win95 高密度 QSS (`resources/style/win95.qss`、14-16px 統一、文字ぴったり行高)
- ✅ 自作タイトルバー (`src/ui/title_bar.py`、14px、紺色、最小化/最大化/×、startSystemMove で Wayland 対応)
- ✅ メニューバー (ファイル/編集/表示/ヘルプ、ショートカット結線)
- ✅ 事件タブ (`src/ui/case_pane.py` 上端、複数案件同時、アクティブ強調、× 閉じ、D&D 並替)
- ✅ 3 ペイン splitter (1:2:2、handle 4px、ドラッグ可変)
- ✅ Inbox ペイン (`src/ui/inbox_pane.py`、出所フィルタタブ + Name 列のみ、ダミー 7 ファイル)
- ✅ 事件フォルダペイン (左右 sunken 縦枠で視覚分離、サブフォルダ縦ボタン、件数バッジ、3 列ファイル一覧 Name/更新/サイズ)
- ✅ プレビューペイン (`src/ui/preview_pane.py`、M2 までプレースホルダ)
- ✅ ステータスバー (Inbox 件数 / Undo 段数 / 直近操作通知)
- ✅ サブフォルダ操作のダミー反映 (左クリック=閲覧表示 / Alt・右クリック=投入ダミーメッセージ。実投入は M3)
- ✅ PyInstaller spec (`k-file.spec`、--onefile、`sys._MEIPASS` 対応で resources バンドル)
- ✅ GitHub Actions ワークフロー (`.github/workflows/build.yml`、main push で .exe artifact、v* タグで Releases)
- ✅ GitHub 公開リポジトリ作成 (`windom21-cpu/k-file`、public、CI 分数無制限)

### M1 補強 — UI/操作 設計詰めセッション (2026-05-22 同日)
- ✅ メニューバー表示バグ修正 (QMenuBar の高さ固定で全項目がオーバーフローに追い出されていた)
- ✅ 「ツール」メニュー新設 (設定… プレースホルダ)、未実装メニュー項目をグレーアウト表示
- ✅ ヘルプ→「k-file について」を Win95/98 風ダイアログ化 (`src/ui/about_dialog.py`、Frameless + 自作タイトルバー)
- ✅ 3 ペインにタイトル見出し (INBOX / 参照フォルダ / プレビュー)、見出しを上下の彫り込み線で挟む (`src/ui/pane_header.py`)
- ✅ 中央ペインの凹み枠を左右の縦枠のみに (上下撤去、見出しの彫り込み線が担当)
- ✅ 「事件フォルダ:」パス表示をペイン全幅・中央揃え
- ✅ サブフォルダボタン: 左クリック=閲覧 / Alt+0〜9・右クリックメニュー=投入 に分離 (§15 ADR-1)
- ✅ 「0 事件フォルダ直下」ボタン追加 (どのサブフォルダにも入っていない直下ファイル)
- ✅ TitleBar に minimal モード追加 (ダイアログ用、× ボタンのみ)

### M2 補強 — UI 詰めセッション 2 (2026-05-23 完了)
- ✅ ファイル一覧の最先頭に `..` 行 (`src/ui/case_pane.py` の `_NameItem.is_parent`)。物理的に親階層がある時のみ表示 (サブフォルダトップ・事件フォルダ直下では非表示) — §15 ADR-2 と整合
- ✅ 下部ファンクションキーバー (`src/ui/function_keys_bar.py`、DOS ファイラー風)。F1〜F12 全枠表示、未実装は薄色 + clickable=False
- ✅ Shift+F2 = 事件フォルダ自体の rename ダイアログ (Win 禁則文字 + 衝突 + case_code 変更警告)
- ✅ F3 = プレビュー開閉トグル (1:1 二カラム ↔ 1:2:2 三カラム、初期は二カラム)
- ✅ 動的レイアウト計算 (`MainWindow._apply_pane_layout`): 2 カラム時に「Inbox 幅 ≒ 中央のファイル一覧幅」が成立するよう毎回算出。3 カラム時は従来 1:2:2
- ✅ 中央コマンドストリップ (`src/ui/command_strip.py`、Inbox と参照フォルダの間に縦バー、幅 28px)。ボタン縦中央自動センタリング
  - `▶▶` 投入 (Inbox 選択 → アクティブサブフォルダ、M3 までダミー)
  - `✕` 無視 (Inbox 選択を表示から除外/解除トグル、実機能)
  - `↶` Undo (M4 まで disabled)
- ✅ Inbox 右枠と CasePane 左枠を sunken 対称化 (両側「ペインの暗 2px + ストリップの明 1px」)。splitter handleWidth=0 (動的計算で配置するため drag 不要)
- ✅ Inbox 列構成を参照フォルダと統一 (出所列削除 → Name / 更新 / サイズ、列幅 Stretch/90/70)
- ✅ サイズ列 KB 統一 (整数 `121KB` 表示) + ヘッダー**右クリック**メニューで KB/MB 切替 (両ペイン独立) — §15 ADR-4
- ✅ Inbox にソート追加 (ヘッダー**左クリック**、既定は更新降順 = 新着順)。サイズはバイト数で正しくソート、行参照は UserRole パス埋込で破綻防止

### M2 実ファイル接続 + プレビュー (2026-05-22 完了)
- ✅ `core/folder_scanner.py` — 事件フォルダ実読込 (サブフォルダ動的取得・`\d_` 繰り上げ割当・直下ファイル・ネスト検出)。Qt 非依存
- ✅ 中央ペイン: ダミー廃止、実フォルダ表示。事件タブ/サブフォルダボタンを実フォルダから動的構築
- ✅ ネストフォルダをファイル一覧に「フォルダ行」表示、ダブルクリックで descend、パンくずで戻る (§15 ADR-3)
- ✅ `core/inbox_watcher.py` — Inbox 監視対象の実読込 + QFileSystemWatcher 自動更新。PDF/画像のみフィルタ
- ✅ 左 Inbox: 実ファイル表示 (Name + 出所列)、出所フィルタタブ、F5 手動更新、ステータスバー実件数
- ✅ `infra/kfile_db.py` — kfile.db (settings/ignored_files/drop_history/recent_names/open_tabs)。OS ごとの app data に配置
- ✅ 「無視」機能 — 右クリックで個別除外、表示メニューで再表示・解除 (可逆)
- ✅ `src/ui/preview_pane.py` — QPdfView (PDF) / QPixmap (画像) プレビュー。複数ページはページ送りバー。読込失敗は graceful
- ✅ ファイル選択 → プレビュー連動 (Inbox / 中央 両方から)

### M3 投入 + cross-case Move (2026-05-23 完了)

#### コア (Qt 非依存)
- ✅ `core/file_ops.py` — `inject` (Copy→検証→元削除) / `move` (cross-case) / `rename` / `trash` (send2trash) / `validate_name` (Win 禁則文字) / `resolve_collision` (自動連番 `name (2).ext`)。各操作は `OpResult` (ok/action/src/dst/renamed_to/collided/error) を返す
- ✅ `core/inbox_watcher.py` 拡張 — `InboxSource` dataclass に `cutoff_days` 追加 (Desktop は実 7 日フィルタ)。`list_inbox_files` 切り出し (Qt 非依存)
- ✅ `tests/test_file_ops.py` 22 件、`tests/test_inbox_watcher.py` 6 件 — 純関数を網羅

#### infra
- ✅ `infra/kfile_db.py` 拡張 — `record_history` / `add_recent_name` / `recent_names` / `recent_history` API
- ✅ `infra/folder_shortcut.py` — Linux/Mac はシンボリックリンク、Win は PowerShell COM 経由の `.lnk`。事件→他事件 root への集約マーカ用 (`create_folder_shortcut`)
- ✅ `requirements.txt` に `Send2Trash==1.8.3` 追加

#### UI
- ✅ Alt+0〜9 / 右クリック / D&D 投入を `file_ops.inject` に実接続。**rename ダイアログなしの即時投入** (ADR-7)。衝突は自動連番、ステータスバー通知
- ✅ `ui/rename_dialog.py` — Win95 風 frameless ダイアログ、`mode='inject'/'rename'` でラベル + Esc 動作切替。recent_names 候補 combobox、stem 部分のみ選択 (Windows 流儀)。raised 外縁 (QSS)
- ✅ `F2` — 中央 / Inbox のどちらでも単独 rename ダイアログ
- ✅ `Shift+F2` — 事件フォルダ自体の rename (case_code 変更警告つき)
- ✅ `ui/dnd.py` — `text/uri-list` + `application/x-kfile-source` で起点 (inbox / case) を識別
- ✅ Inbox table → サブフォルダボタン D&D 投入 (rename なし、即時)
- ✅ 中央 file table → 別事件タブ D&D Move (同名サブフォルダ自動マッピング、なければ事件 root)
- ✅ `ui/command_strip.py` 改修 — `▶▶` を廃止、**現在事件のサブフォルダに対応した動的 `>1`〜`>0` ボタン群** + `<<` (実 Desktop 戻し) + `✕` (無視) + `↶` (Undo、M4 まで disabled)。区切り線で 3 ブロック
- ✅ ストリップ数字ボタンは Inbox 未選択時 = 閲覧のみ、選択中 = 投入 + そのサブフォルダを開く
- ✅ ストリップ `<<` — 中央選択ファイルを実 OS デスクトップに移動 (ADR-9: round-trip 用)
- ✅ Inbox 監視対象に **実 ~/デスクトップ** を Desktop ラベルで合流 (同名ラベルは同じフィルタタブにマージ、`cutoff_days=7` で古い PDF 自動非表示)
- ✅ CasePane: サブフォルダ列下に **`+ 追加`/`− 削除`** ボタン (新規サブフォルダ作成 / 表示中サブフォルダを OS ごみ箱へ)
- ✅ CasePane: パス行右に **「他事件へ」ボタン** — 開いている他事件タブをメニュー表示 → 選択した事件 root に現事件フォルダのショートカットを置く (ADR-11: AB 集約運用)
- ✅ About ダイアログ: raised 外縁 QSS + 内側 QWidget ラッパ撤去 (border 表示のため)

### M4 Undo + 削除 + 履歴 (2026-05-23 完了)

#### コア
- ✅ `core/undo_ops.py` — `undo_action(row)` で drop_history 1 行を逆実行。inject/move は dst → src を `shutil.move`、rename は dst → src を `rename`、trash はファイル名込みの動線案内メッセージで失敗扱い (Win Recycle Bin に委譲)
- ✅ `tests/test_undo_ops.py` 7 件 — inject/move/rename の成功・dst 欠落・src 衝突・trash 動線案内・未対応 action を網羅

#### infra
- ✅ `infra/kfile_db.py` 拡張 — `last_undoable_entry` / `undoable_count` / `mark_undone` API。**`action != 'trash'` を SQL で除外** (ADR-13)
- ✅ `infra/recycle_bin.py` — `open_recycle_bin()` で OS ネイティブのごみ箱を起動 (Win: `explorer.exe shell:RecycleBinFolder`)

#### UI
- ✅ `Del` / `F8` — 中央 / Inbox のどちらでも選択行を OS ごみ箱へ (`file_ops.trash` + drop_history 記録)。−ボタン (サブフォルダ削除) も同経路に統一
- ✅ `Ctrl+Z` / 編集→元に戻す / `↶` ボタン — 最新の Undoable 履歴 (trash 除く) を逆実行。失敗時はエラーメッセージ、成功時は両ペイン refresh
- ✅ `↶` ボタンと「元に戻す」メニュー、ステータスバー `Undo N 段` の自動連動 (`_record_history` wrapper で必ず refresh)
- ✅ `ui/history_view.py` — F12 投入履歴ビュー (frameless モーダル、最近 200 件、各行に `戻す` ボタン)。trash 行を「戻す」と動線案内メッセージが出る
- ✅ 編集→ごみ箱を開く — Windows ネイティブの Recycle Bin ウインドウを開く動線

### M5 K-SystemZ 連携 + 設定 + セッション復元 (2026-05-23 完了)

#### コア (Qt 非依存)
- ✅ `core/case_repo.py` — `CaseRepo` クラス。`sqlite3.connect(..., uri=True, mode=ro)` で ksystemz.db を RO 接続、`doc_root()` で OS 別パス取得、`search(keyword, active_only)` で cases ⨯ case_persons ⨯ persons を JOIN して検索、`resolve_folder(case_code)` で doc_root 直下を前方一致して実フォルダを返す
- ✅ `core/folder_scanner.py` 拡張 — `FileEntry.is_link` フィールド追加 (Linux symlink / Win .lnk を検出)。`scan_case_folder` で symlink は **左ボタン列のサブフォルダにせず root_files に入れる** (別事件への入口扱い、ADR-16)
- ✅ `tests/test_case_repo.py` 14 件 — RO 接続/active_only フィルタ/keyword 各種 (case_code/姓名/法人名/case_name)/CaseRecord 表示/resolve_folder/書き込み拒否/欠落 db 例外
- ✅ `tests/fixtures/build_mock_ksystemz_db.py` — 引き継ぎ書 v22 スキーマでモック生成 (架空 6 事件 + office_info)。本物の ksystemz.db は Win 機限定で持ち出さない (ADR-14)

#### infra
- ✅ `infra/kfile_db.py` 拡張 — `open_tab_codes()` / `save_open_tabs(codes)` API (セッション復元用)
- ✅ `infra/folder_shortcut.py` 拡張 — `resolve_shortcut(path)` で Linux symlink / Win .lnk のターゲット解決 (Win は PowerShell の COM 経由)

#### UI
- ✅ `ui/open_case_dialog.py` — Win95 風 frameless モーダル。検索ボックス + 「現在進行中のみ」チェック + 結果テーブル (Code / 依頼者 / 種別 / 状態 / 事件名)。Enter / ダブルクリック / 「開く」で accept、Esc / Cancel で reject。`Ctrl+O` で起動
- ✅ `ui/settings_dialog.py` — Inbox 監視先テーブル (ラベル / パス / 古さ制限、+/− 追加削除 + 参照ボタン) + ksystemz.db パス指定 + kfile.db 場所表示 (情報のみ)。OK 押下で kfile.db settings に JSON 保存 + Inbox 監視器再構築 + ksystemz cache 破棄。`ツール→設定…` で起動
- ✅ `case_pane.py` 拡張 — `add_case_tab(path)` (重複は既存タブに切替)、`casePathsChanged` シグナル、`caseShortcutActivated` シグナル (B 内の A symlink ダブルクリック)、`set_doc_root_getter(getter)` (事件ショートカット判定用)、「0 事件フォルダ直下」ビューに symlink を含めるフィルタ
- ✅ `case_pane._load_case_tabs` の起動時自動 load を撤去 (ADR-15) — 初期状態は空タブ、Ctrl+O / セッション復元 / フォルダ D&D 経由で意識的に開く
- ✅ `case_pane`: 事件ショートカット行に `↗` プレフィックス + `.lnk` 拡張子を表示から除去
- ✅ `case_pane._on_table_double_click`: ショートカット行は `_try_activate_case_shortcut` で target を doc_root 直下と照合 → 該当ならタブ切替 (`caseShortcutActivated` 発火)、不該当なら通常 descend にフォールバック
- ✅ `inbox_pane.py` 拡張 — `__init__(sources=...)` で設定ダイアログから渡された監視先を受け取る、`reload_sources(sources)` で動的差し替え
- ✅ `main_window.py` 拡張 — `Ctrl+O` で OpenCaseDialog 起動 + 選択事件のタブ追加、`ツール→設定…` で SettingsDialog 起動、起動時 `_restore_session()` で `open_tabs` 復元、`casePathsChanged` → `_save_open_tabs` で永続化、`dragEnterEvent`/`dragMoveEvent`/`dropEvent` で外部フォルダの D&D を受けて事件タブ追加 (内部 D&D とは `x-kfile-source` MIME で識別)、`caseShortcutActivated` → `add_case_tab` で事件ショートカット動線

#### About 修正
- ✅ Win95 raised 外縁適用 (内側 QWidget ラッパを撤去、QSS border が見えるように)、バージョン表示を M5 に更新

### M5b UX polish (2026-05-24 完了)

β 配布前にユーザー (sk21) と 1 セッション集中で磨き込んだ項目。実機ワーク
フロー (法律実務) でのリズムを保つことを優先。コード行数は増えていない
箇所も多いが、利用者体感は段違いに向上 (M5 完了時 → β 直前)。

#### フォント / 描画
- ✅ **MS Gothic 12pt 埋め込みビットマップを全 widget に強制** (ADR-17): `src/ui/_font_strategy.py`
  に `apply_bitmap_font_strategy(root, point_size=None)` を新設、`QFont.StyleStrategy(PreferBitmap | NoAntialias)`
  を MainWindow + 全ダイアログの widget tree に walking 適用。QSS で
  font-family を指定すると Qt が strategy をリセットするため、表示後に
  Python 側で再付与する必要があった (Qt 既定はベクトル + AA で「滑らかな
  MS Gothic 風」になり、当時の質感が出ない)
- ✅ **QSS フォント宣言を `*` グローバル 1 箇所に集約** — 個別 rule から
  font-family / font-size: 12pt 重複を全削除し継承で表現。例外サイズ (9pt
  ステータスバー / タイトルバーボタン等) のみ残置。font 変更は QSS の 1 箇所だけ
- ✅ **ツールチップも同じ MS Gothic 12pt ビットマップ** (`QToolTip.setFont` +
  QSS の `QToolTip` Win95 風クリーム色)
- ✅ **ダイアログは 9pt + 専用 QSS スコープ** (`#aboutDialog *, #renameDialog *`)
  で本体 12pt と差別化。raised 外縁 2px を尊重するため outer マージン 2px に統一

#### 複数選択 (両テーブル multi-select)
- ✅ Inbox / 中央テーブルを ExtendedSelection モードに (Shift で範囲 / Ctrl で個別)
- ✅ `make_kfile_mime_data(source, paths: Path | list[Path])` で D&D MIME を
  多パス対応に拡張、startDrag は全選択をのせる
- ✅ MainWindow に `_batch_inject(srcs, target_dir, category, suffix)` ヘルパを抽出 —
  4 つの inject / cross-case Move ハンドラを batch ループ化、1 件成功時は
  従来通り個別名、複数成功時は `N ファイル → A 事件 / 1_文書 に投入 (衝突回避 X 件)`
- ✅ Del / 削除ボタン / Alt+0〜9 / ストリップ数字ボタン / 無視 全てが全選択対応

#### D&D 視覚フィードバック
- ✅ `src/ui/dnd.py` に `make_drag_pixmap(names)` 追加 — ドラッグ中にカーソル右下に
  Win95 風黄色付箋でファイル名 (複数なら「先頭名 他 N 件」)
- ✅ drop ターゲットの hover 強調 — drag enter で背景黄色 + 紺色枠、leave / drop で復帰
  (サブフォルダボタン / 中央テーブル)
- ✅ **テーブル全体への drop = 現在表示中フォルダに投入** (孫フォルダ含む) —
  フォルダ行ピンポイント不要、孫階層に降りた状態で投げれば孫に入る

#### キーボード操作
- ✅ **Tab / Shift+Tab で Inbox ↔ 中央ファイル一覧 を往復** (移動先で未選択時は
  先頭行を自動選択 → 即操作開始)
- ✅ **Enter / Return** で選択ファイルを OS 既定アプリ起動 (両テーブル)。
  case_pane では Enter でフォルダ descend / `..` で上 / ショートカットで事件タブ切替 もサポート
- ✅ **F6 雑記録 / F7 一時保管** クイック起動 — `kfile.db` settings (`quick_notes_path`
  / `quick_temp_path`) で各フォルダを設定、ファンクションキーバーが動的に
  enable / label / tooltip 切替、F キー or セルクリックで `add_case_tab(path)` (任意フォルダタブ機構を流用)

#### 右クリックメニュー拡張
- ✅ Inbox: 既定アプリで開く / Explorer で開く / フルパスをコピー (+ 既存の無視トグル)
- ✅ 中央テーブル: 同上 (ファイル) / Explorer で開く (フォルダ)
- ✅ 事件タブ: このタブを閉じる / 他のタブを閉じる / すべて閉じる / Explorer で開く / フルパスをコピー

#### プレビュー固定ヘッダー
- ✅ `preview_pane.py` 上部に `previewInfo` QLabel 常設 — ファイル名 / サイズ /
  更新日時 / 追加情報 (PDF=N ページ, 画像=W×H px) を `/` 区切りで 1 行表示。
  プレビュー本体より目立たないよう本体と同じ 12pt MS Gothic ビットマップ

#### ステータスバー 2 分割
- ✅ 左 = 通常 `showMessage` (移動/投入の動的通知)、右 = 選択ファイルのフルパス
  (`path_status_label`、addPermanentWidget、9pt、sunken 区切り線付き)
- ✅ 複数選択時は右側が `<複数選択>` に切替 (selectionModel.selectionChanged 監視)

#### ウインドウ / レイアウト
- ✅ **ウインドウサイズ永続化** — `closeEvent` で `window_width` / `window_height` /
  `window_maximized` を kfile.db settings に保存、起動時に復元
- ✅ **Inbox 幅 ≒ 中央ファイル名列幅 を完全同期** (ADR-18) — splitter の
  `setStretchFactor` を撤去、`resizeEvent` で `QTimer.singleShot(0)` 経由
  で `_apply_pane_layout` を再計算 (Qt のレイアウトパス後に setSizes 適用)。
  両テーブルとも vertical scrollbar 常時表示で viewport 幅一致
- ✅ プレビュー 3 カラム時も同公式で Inbox = case_table = preview/2 を成立
- ✅ レスポンシブ列幅: 更新列は viewport 余地に応じて 110→0 まで縮み、30px 未満なら自動非表示 (Name 列優先)
- ✅ **タブが多数で見えなくなる問題** を Qt 標準動作 (setUsesScrollButtons=True +
  Expanding=False + setSizePolicy(Expanding, Fixed)) に整理

#### ファイル列 (Name + EXT 分離)
- ✅ Name 列は **stem 表示** (拡張子除去) + 別列 **拡張子** (大文字 `.PDF` `.JPEG`)
- ✅ 列幅: Name (Stretch) / EXT 60 / 更新 110 / サイズ 90
- ✅ 行間に細いグレー線 (`border-bottom: 1px solid #D8D8D8`) で alternating row と併用
- ✅ ソート: 初回のみ既定 (case=Name 昇順 / Inbox=更新降順) を適用、以降は
  sortIndicator を尊重 — KB/MB 切替やリフレッシュで「勝手に既定順に戻らない」(ユーザー要望)
- ✅ プレビュー展開時 (3 カラム) は EXT / 更新 / サイズ を自動非表示 → Name のみ
- ✅ `<DIR>` (フォルダ行サイズ列、`..` 行含む)、フォルダアイコン廃止 (DOS ファイラー風)

#### UI ラベル整理
- ✅ メニューバー: `ﾌｧｲﾙ(F) 編集(E) 表示(V) ﾂｰﾙ(T) ﾍﾙﾌﾟ(H)` (カタカナ語は半角、漢字は維持)
- ✅ 「参照ﾌｫﾙﾀﾞ」 (パンくず・テーブル列ヘッダーは漢字維持)
- ✅ タイトルバー: `K-FILE` のみ (副題撤去)、アプリ名表示は `K-FILE` で統一
  (About のタイトル / ヘルプメニュー も `K-FILE` に統一、内部識別子 `k-file` は維持)
- ✅ パスバーから「事件フォルダ:」プレフィックス削除 → `R060200044 鈴木花子 離婚 › 1_文書` のみ
- ✅ 「他事件へ」ボタン → `↗` アイコンのみ (ツールチップで説明)
- ✅ 中央ストリップの `✕` → 「無視」テキスト、削除ボタンを別途追加 (誤認防止)
- ✅ サブフォルダボタンに hover で末尾省略 (…) — fontMetrics.elidedText、ツールチップでフル名
- ✅ 高さ統一: タイトルバー / メニューバー / ファンクションキー / タブを 12pt が窮屈にならない 18〜22px に揃え、ボタン間に 2px のすき間

#### 孫フォルダへの Inbox D&D
- ✅ `_DragCaseTable` を `DragDropMode.DragDrop` に変更 — 自身からの drag-OUT
  (cross-case Move) + Inbox からの drop-IN を同居
- ✅ `inboxDropToFolderRequested(target_dir: str, src_paths: list[str])` 新シグナル
  → `_on_inbox_drop_to_folder` で `_batch_inject` を呼ぶ
- ✅ 孫フォルダ・曾孫フォルダ等、サブフォルダボタンに割当のない深い階層への
  投入手段 (操作: 親サブに入って、孫に降りて、Inbox から drag drop)

### M5c 本番テスト対応 + polish (2026-05-25 完了)

1 回目 Win 機本番テスト報告 (`/home/sk/デスクトップ/260525k-fileテスト結果.txt`)
を受けた緊急対応セッション。業務凍結級バグ + 設計修正 + 連携技術対応の三本立て。

#### 業務凍結級 (削除/移動/リネーム不能の原因)
- ✅ プレビューファイルロック解放 (ADR-22): `PreviewPane.clear()` で
  `QPdfDocument.close()` を明示。削除/移動/リネーム/F3 閉/ウインドウ非アクティブ
  /Inbox↔参照フォルダ間 focus 切替 で呼ぶ。`eventFilter(FocusIn)` で相手側選択も
  `clearSelection + setCurrentCell(-1,-1)` (ユーザー要望: フォーカスが離れた
  ペインは選択も離れる)
- ✅ タブ氏名抽出 (`_parse_case` 拡張): `R08020011文書フォルダ(田中太郎)売買`
  → ("R08020011", "田中太郎 売買")。半角/全角括弧両対応、旧スペース区切り形式も
  後方互換
- ✅ 単一インスタンス + IPC (M6b、ADR-20): `src/ipc.py` の `IpcServer` /
  `try_send_to_primary`。2 つ目以降は QLocalSocket でパス送信 → 自分は exit、
  primary 側で `add_case_tab` + raise/activateWindow

#### Inbox 設計転換 (ADR-19)
- ✅ ホワイトリスト撤去 → ブラックリスト方式: `INBOX_EXCLUDE_EXTENSIONS = {.tmp,
  .part, .crdownload, .download}` / `INBOX_EXCLUDE_NAMES = {.DS_Store, Thumbs.db,
  desktop.ini}` + ドット隠し (`.k-*` は明示通過)
- ✅ `InboxFile.is_dir` 追加でフォルダも Inbox に出す。`<DIR>` 表示、Alt+0〜9 /
  D&D / 右クリックで事件サブフォルダに丸ごと移動可能
- ✅ `file_ops.inject` にフォルダ分岐 (`shutil.move` 一発、サイズ検証は省略)
- ✅ Inbox フォルダ行ダブルクリックで `openFolderRequested` 発火 →
  `add_case_tab` で事件タブとして開く (M6a 汎用ファイラーと整合)
- ✅ `list_inbox_files` で resolve 済みパス重複を排除 (Desktop 行 2 件並びの
  2 倍表示事故への保険)
- ✅ dev デフォルト整理: Desktop 2 件 → 1 件 (本番テストで両方変えると重複事故)

#### 業務上ストレス
- ✅ 0KB スキャン抑制: `_INCOMPLETE_GRACE_SEC = 5.0`、`InboxWatcher.DEBOUNCE_MS
  = 700` + follow-up timer 5.5 秒後で書き込み完了後の再走査
- ✅ Office 系拡張子追加 (.docx/.xlsx/.pptx/.txt 等) ※ブラックリスト方式に
  転換したので結果として自動的に含まれる
- ✅ 更新列: `%y-%m-%d %H:%M` (西暦下 2 桁 + 月日 + 時分) で Inbox/参照フォルダ
  共通フォーマット、列幅 110 → 130 (初期表示で省略されない)
- ✅ サイズ列: `format_size` から単位文字 (KB/MB) を外し 3 桁カンマ区切り
  (`12,345` / `12.0`)、ヘッダーラベルを `ｻｲｽﾞ (KB)` / `ｻｲｽﾞ (MB)` 動的切替
  (半角カタカナ、KB/MB 切替メニュー追従)
- ✅ ファイル名 tooltip: Inbox / 中央 Name セルにフル名 (拡張子込み) + Inbox は
  出所ラベルも併記
- ✅ テキスト/JSON プレビュー: `.txt/.log/.md/.csv/.tsv/.ini/.cfg/.json/.k-photo`
  を QPlainTextEdit で表示。JSON は indent=2 整形、parse 失敗は生表示、64KB cap、
  UTF-8 → UTF-8 BOM → CP932 → latin-1 文字コードフォールバック

#### K-SystemZ 連携技術対応
- ✅ SQLite `PRAGMA busy_timeout = 5000` を ksystemz.db RO 接続 + kfile.db
  両方に設定 (K-SystemZ 側書込との競合 5 秒待ち)
- ✅ 起動致命例外を `%APPDATA%\k-file\error.log` に追記 (`src/main.py` の
  `_log_startup_error` ヘルパ + `if __name__ == "__main__"` の try/except)
- ✅ PyInstaller `--onedir` 化 (ADR-21): `k-file.spec` を `EXE(exclude_binaries
  =True) + COLLECT()` 構成へ、CI で `Compress-Archive` で `dist/k-file/` を
  `k-file-windows.zip` に固めて artifact / Release に upload

#### テスト
- ✅ 67 件 pass (M5c 追加: 0KB 抑制 / フォルダ inject 2 件 / blacklist 1 件 /
  `InboxFile.is_dir` 1 件 / dedupe 1 件)

### M5d Win 2 回目検証フォロー + cross-case Copy + K-SystemZ 連携詰め (2026-05-26 完了)

2026-05-26 Win 機 dev 実機 (Python 3.14.3 + PySide6 6.11.1) で 2 回目本番テスト相当を
実施した結果、M5c 残バグの修正と新機能要望を消化した一日。コミット 4 本
(`86ec399` / `b2375f5` / `01b7499` 系)。

#### F2 リネーム周りの根治 (ADR-23 + ADR-22 補足)
- ✅ **QBuffer 経由 PDF 読込み**: `QPdfDocument.load(path)` を直接呼ぶと Win 上で
  PDFium が `close()` 後もファイルハンドルを保持し、F2 → OK 時に
  「別のプロセスが実行中です」エラーで rename 失敗する事象が残っていた。
  `preview_pane.py::_show_pdf` を「`p.read_bytes()` → `QByteArray` → `QBuffer` →
  `pdf_doc.load(buffer)`」に変更 → Qt 側はファイルハンドルを保持しない。
  `read_bytes()` 完了時点で OS のファイルハンドルは閉じるので、以降ファイルは
  外部から自由に rename/delete/move 可能 (ADR-23)
- ✅ **`_internal_modal_count` フラグ**: `MainWindow` 起動時に `int = 0` を仕込み、
  `_on_rename_in_case` / `_on_rename_in_inbox` の `dlg.exec()` を try/finally で
  囲んで増減。`changeEvent` の `ActivationChange` ハンドラがこのカウンタを見て、
  > 0 の時は `preview_pane.clear()` を skip → 「プレビューを見ながらのリネーム」
  を実現。**外部アプリ切替時の release は維持** (ADR-22 不変)

#### 選択ドリフト修正 (ADR-24)
- ✅ Inbox / CasePane の `_populate` で「rebuild 前に選択 path 集合を保存
  (`_collect_selected_paths`) → rebuild + sort 完了後に同 path を再選択
  (`_restore_selection_by_paths`)」する処理を追加
- ✅ multi-select 対応。currentIndex を先に動かしてから select を一括適用する
  ことで、`itemSelectionChanged` 経由のプレビュー連動が新しい currentRow を
  見るよう順序を保証 (選択 vs プレビュー食い違い対策)。Inbox auto refresh、
  rename refresh、KB/MB 切替などすべての populate 経路で恩恵あり

#### cross-case Copy 動線 (ADR-25)
- ✅ **`file_ops.copy`** 新設: `shutil.copy2` (ファイル) / `shutil.copytree`
  (フォルダ) ベース。衝突自動連番、`validate_name` 流用、`OpResult` 返却で
  既存 inject / move / rename / trash と同じ責務分離
- ✅ **`undo_ops` に "copy" 対応**: Ctrl+Z で dst を `send2trash` で OS ごみ箱
  へ送るのみ (src は手付かず)。永久削除回避の保険
- ✅ **A 案: Ctrl+D&D = cross-case Copy**: 事件タブへの D&D = Move を維持しつつ、
  Ctrl 押下中の D&D を Qt の `proposedAction == CopyAction` で判定して Copy に
  分岐。CasePane に `caseTabDropCopyRequested` シグナル、`_DropTabBar.dropEvent`
  で proposedAction 読取
- ✅ **B 案: 右クリック「他事件へコピー / 移動 → サブフォルダ明示」**: 中央
  ファイル右クリックメニュー末尾に動的サブメニュー (他事件タブ一覧 → そのサブ
  フォルダ一覧 + 「0 事件フォルダ直下」)。multi-select 対応、`scan_case_folder`
  で各事件のサブフォルダを動的取得、`caseExplicitCrossCaseRequested(op,
  target_dir, src_paths)` シグナルで MainWindow に通知
- ✅ **MainWindow 共通ヘルパ `_do_cross_case_op`**: `op` ("copy"|"move") +
  `target_case_root` + `target_dir_resolver: Callable[[Path], Path]` +
  `src_paths` を受ける Strategy パターン。D&D 経路は `_automap_resolver`
  (同名サブフォルダ自動マッピング)、明示経路は固定 `lambda _src: target_dir`
  で resolver を渡し分け。Move/Copy / 自動・明示 の 4 経路を 1 つのループで賄う
- ✅ ステータスバー通知文言は op によって自動切替 (「コピー」「移動」、「→」「を」)

#### K-SystemZ サブアプリ拡張子対応 (.kphoto / .kevi)
- ✅ 実拡張子は **`.kphoto`** (K-photo) と **`.kevi`** (K-evi 証拠説明書スタンプ)
  と判明 (ハイフン無し、`.k-photo` は HANDOVER 上の仮称だった)
- ✅ Inbox はブラックリスト方式のため通常ファイル名 (`evidence_2026.kphoto`
  等) は既存実装で問題なく表示。検証コードで visible=True を確認済
- ✅ `inbox_watcher._is_visible_in_inbox` の dotfile 例外を `.k-` 始まり →
  **`.k` 始まり** に緩和。将来 K-SystemZ が dotfile 形式の設定ファイルを
  採用しても自動対応 (`.kphoto-config` 等)
- ✅ `preview_pane._JSON_EXTS` に `.kphoto` / `.kevi` を追加。JSON 整形プレビュー
  (indent=2、64KB cap、UTF-8/CP932/latin-1 フォールバック) が効く。
  `.k-photo` も後方互換で残置

#### K-SystemZ 側の追従対応 (k-file 側変更不要、確認のみ)
- ✅ `_is_kfile_running()` + psutil 依存撤去 (ADR-20 IPC 前提) — K-SystemZ 側は
  毎回 `subprocess.Popen([kfile_exe, *paths])` で OK、ウインドウは k-file 側 IPC
  が集約。返信書 `X:\K-system\k-systemz向け_k-file連携状況_260526.md` 参照
- ✅ `--onedir` 配布対応マニュアル更新 (「k-file.exe だけを別フォルダにコピー禁止」
  注意書き含む)
- ✅ サブアプリ JSON は絶対パス記憶なし設計と判明 (Blob → ブラウザ a.download、
  読込は input + FileReader)。k-file でリネーム / 移動 / 削除しても K-SystemZ
  サブアプリ側に不具合発生せず

#### 2 回目検証で「問題なし」と確認した項目
- ✅ `.kphoto` / `.kevi` プレビュー (上記対応で JSON 整形表示)
- ✅ デスクトップフォルダの Inbox → 事件サブフォルダ移動 (ADR-19 ブラックリスト
  + フォルダ inject で対応済)
- ✅ K-SystemZ から「フォルダを開く」連打 → タブが増えるだけで **ウインドウは
  1 つに集約** (ADR-20 単一インスタンス + IPC)
- ✅ 日本語フォルダ名 (㈱、㊗、機種依存文字) のパス解決
- ✅ case_code 前方一致衝突 (R060200042 vs R0602000420 のような並走) — 実環境で
  問題なし

#### 配布物との対応
- DL 用 zip artifact は CI が main push トリガで毎回再ビルド
- 最新コミット `01b7499` 時点での CI artifact 名: `k-file-windows.zip` (49 MB、
  90 日保持)
- ユーザー差し替え手順: `C:\Users\sk21l\Desktop\k-file-windows\` フォルダごと
  削除 → 新 zip 展開で同名フォルダ再作成。設定は `%APPDATA%\k-file\kfile.db`
  に残るので引き継ぎ自動

#### テスト
- ✅ 67 件 pass (M5d で構造変更 = テスト追加なし。新規 `file_ops.copy` /
  `undo_ops._undo_copy` / 選択保持ヘルパ / 共通 cross-case ヘルパ にテスト追加
  すれば 70+ に増やせる、後続セッションでの課題)

### M5e β タグ準備 polish + 自動アップデート機構 案② (2026-05-27 完了)

β 配布前の最終 polish と、M6c 自動アップデート機構の案② 実装。`v0.1.0-beta.1`
タグ切りまで完了。詳細 §15 ADR-26〜28。

#### 主要点

- ✅ **自動アップデート機構 案② 実装 (ADR-27)**:
  - `src/__version__.py` 新設 (`VERSION = "0.1.0-beta.1"`)、`app.setApplicationVersion(VERSION)` 設定
  - `src/core/version.py` — SemVer ライク比較 (`compare_versions` / `is_newer`、
    dev < alpha < beta < rc < stable、23 unit test)
  - `src/core/updater.py` — GitHub Releases API (`urllib`) + zip asset 選択 +
    `default_updates_dir()` + `write_updater_batch()` + `install_dir_from_exe()`
    (12 unit test、`urllib.request.urlopen` を `unittest.mock.patch` で差し替え)
  - `src/ui/update_banner.py` — `UpdateBanner` (status bar 常駐) + `UpdateManager`
    (QThread で check → QNetworkAccessManager で DL → `subprocess.Popen` で
    updater detached 起動 → `self._main_window.close()`)
  - `src/ui/settings_dialog.py` — 「自動アップデート」セクションに
    「起動時にアップデートを確認する」QCheckBox (DB key
    `auto_update_check_enabled`)
  - `src/ui/main_window.py` — `update_banner` を status bar に
    `addPermanentWidget`、起動 1.5 秒後に `update_manager.check_async()`
  - updater バッチ (Win cmd.exe): `tasklist` で k-file.exe 消滅待ち (最大 30 秒)
    → `ren` で旧フォルダを `.old` 化 → PowerShell `Expand-Archive` で zip 展開 →
    `start ""` で新版起動 → `rmdir /S /Q` で `.old` 削除。CP932 encoding + CRLF
- ✅ **`v0.1.0-beta.1` タグ切り (1ff5e87)**: CI 成功で GitHub Releases に
  prerelease として `k-file-windows.zip` upload 済。これ以降の `v0.1.0-beta.X`
  タグで自動アップデート機構が初発火する
- ✅ **ファイル名 絞込検索 (Ctrl+F、ADR-26)**:
  - 中央ペイン breadcrumb 行右端に 🔍 アイコン (常時表示、checkable QPushButton)
  - クリック or Ctrl+F で QLineEdit (max-width 180px) がインライン展開、自動フォーカス
  - Esc で解除 + 折り畳み、サブフォルダ/タブ切替で自動クリア
  - 空白区切り AND 検索 (大小無視 部分一致)。`受領 田中` で「田中受領書.pdf」
    「受領書(田中).pdf」両方ヒット。拡張子も検索対象 (`pdf` で絞れる)
  - 件数表示「N / M 件」をフィルタ中だけ入力欄右に表示
- ✅ **defensive preview clear の撤回 (ADR-28)**:
  - `MainWindow.changeEvent` の `ActivationChange` 時 `preview_pane.clear()` 撤去
    (ウインドウ外クリックでも preview 維持、ADR-23 で file lock 不要)
  - `MainWindow._toggle_preview` の F3 close 側 `preview_pane.clear()` 撤去
    (F3 再表示で前ファイル即表示)
  - `_internal_modal_count` 連動コード (init / increment / decrement / changeEvent
    での skip) を削除 (用途消失)
  - rename/inject/delete/`<<` 直前の `preview_pane.clear()` は維持 (操作後の
    preview 切替準備として有用)
- ✅ **選択追従 + プレビュー連動 修正**:
  - `_restore_selection_by_paths` を bool 返却化、マッチ 0 件で `clearSelection`
    を呼んで旧 row index に残った selected フラグを除去
  - `_populate` 末尾に「全部消えたら同 row index 隣接行を選択」フォールバック
    (両ペイン)。`prev_current_row` を rebuild 前に保存しておき、復元に失敗したら
    `_select_adjacent_row(prev_current_row)` で隣接行を選択
  - `select_path_in_table` / `select_path` を `setCurrentCell` から
    `_restore_selection_by_paths({str(path)})` に統一 (= ADR-24 と同じ
    `setCurrentIndex(NoUpdate)` → `select(ClearAndSelect|Rows)` パターン)。
    「点線囲いのみ・濃紺なし」事故の根治
  - `_on_selection` (inbox) / `_on_table_selection` (case) で **選択 0 件なら必ず
    `fileSelected.emit("")` 発火**。`clearSelection` 後の currentRow に残った
    stale path がプレビューに戻る事故を防ぐ
- ✅ **Inbox→事件投入後の focus 設計検討と決着**:
  - 当初の問いは「Inbox の隣ファイルではなく**移動先 case pane の移動ファイル
    そのもの**に focus が追従してほしい」 → `case_pane.focus_on_destination()` を
    実装、view 切替 + select + setFocus 順序を `_apply_pane_layout` 〜
    `setFocus` 〜 `_restore_selection_by_paths` の順 (= eventFilter による
    inbox.clearSelection を間に挟むことで preview を正しく更新)
  - **再度のユーザー検証で方針転換**: 実際使うと Inbox を連続でさばく workflow が
    高頻度 → 毎回 case pane に focus が飛ぶと Tab で戻す手間が大きい →
    `focus_on_destination` 撤去、`_populate` フォールバック (= Inbox 隣ファイル
    自動選択) のみで運用
- ✅ **Name 列幅同期の補強 (ADR-18 補強)**:
  - `case_pane.subfoldersChanged` シグナル → `_apply_pane_layout` 直接接続
    (refresh_current_view の都度発火するので、リネーム/移動後に再計算が走る)
  - `inbox_pane.inboxChanged` → `_on_inbox_changed` 経由で `_apply_pane_layout`
    を呼ぶよう追加
  - リネーム/操作で table viewport が微妙にずれるケースの保険

#### テスト
- ✅ 102 件 pass (67 + version 23 + updater 12)。後続課題: M5e の UI 追加分
  (UpdateBanner / 検索フィルタ / 選択 fallback) は手動検証のみ、ヘッドレス
  unit テストを追加するなら別セッションで対応

#### 配布
- ✅ `v0.1.0-beta.1` prerelease in GitHub Releases、CI artifact
  `k-file-windows.zip` 添付済
- ユーザー差し替え (β.1 初回): Win 機で zip DL → 展開 → 起動
- ユーザー差し替え (β.2 以降): 起動済 k-file の通知バナーから 1 クリック → 自動 DL
  → 確認 → 再起動で完了

### M5g UI 操作性改善 — β 試用フィードバック反映 (2026-06-04 完了)

β 業務並走でフリーズが収まった (M5f Phase 2① の実機効果測定で再現なし確認) のを
受け、操作感のフィードバック 3 点を反映したセッション (commit `1a8113e`、CI 成功 =
artifact `k-file-windows`)。詳細 §15 ADR-32/33/34。

#### ① ウインドウの全辺/全角リサイズ + Win95 風外枠 (ADR-32 / ADR-33)
- ✅ `src/ui/resize_grips.py` 新規。Frameless ウインドウの縁に透明グリップ
  (左/右/下の辺 + 左下/右下の隅) を重ね、`windowHandle().startSystemResize(edge)`
  で native リサイズ (title_bar の startSystemMove と同流儀、Win/Wayland 両対応)。
  native 不可環境はフレームジオメトリ直接操作にフォールバック。
- ✅ 上辺 + 左上隅は `title_bar.py` が処理 (上端 6px 帯 = リサイズ、それ以外 = 移動)。
  **右上隅だけは × ボタンがあるため非対応** (右辺 + 上辺で代替、多くのアプリと同じ)。
- ✅ 右下角のみだった `QSizeGrip` は撤去。最小ウインドウサイズ 700×460 を設定。
- ✅ ウインドウ全体に Win95 風 2px raised 外枠 (`_WindowFrame`、最前面オーバーレイ、
  マウス透過)。プレビュー有画面で右端の境界が消える問題を解消。`fillRect` で
  High-DPI (DPR=2) でも端の device pixel が欠けない。
- ✅ `MainWindow.resizeEvent` でグリップ・外枠を縁に追従 (`ResizeGrips.reposition`)。
  最大化中はグリップを隠す (外枠は表示維持)。

#### ② F4 でウインドウ幅を半分にトグル (高さ維持)
- ✅ `MainWindow._toggle_half_width`: 1 回目で現在幅を記憶して半分に縮小、2 回目で
  元の幅に復帰。高さは変えない。最大化中はまず通常表示に戻す。最小幅は尊重。
- ✅ ファンクションキーバーに「半幅」(F4) を追加、`_on_fn_key` に結線。

#### ③ Inbox 既定ソートを Name 昇順に変更 (新着が下)
- ✅ `inbox_pane._populate` 末尾の初回既定を「更新降順」→「**Name 昇順**」に変更。
  scan ファイルは `yyyymmddhhmm` 形式が多く、名前順 = 時系列順で新しいファイルほど
  下に並ぶ。`_sort_initialized` フラグで初回のみ適用 = **手動ヘッダーソートは維持**。

#### テスト / 確認
- ✅ `tests/test_resize_grips.py` 6 件新規 (グリップ配置 / 辺・カーソル / 最大化時 hide /
  外枠生成・マウス透過 / 外枠 bevel 描画 / タイトルバー上辺判定)。`tests/conftest.py`
  新規 (widget 対応 QApplication を先に用意し QGuiApplication 衝突クラッシュを回避)。
  全 134 件中 Win venv 132 passed / 2 skipped。
- ✅ **Win 実機チェックは「クリア」とユーザー判断 (2026-06-04)**。四辺/四隅リサイズ・F4 半幅・
  Inbox 順は問題なし。外枠の見た目だけは下記 M5h で 2 段 4 色に作り直したので β.2 で再確認。

### M5h 外枠 polish + Phase 3 掃除 + `v0.1.0-beta.2` (2026-06-04 完了)

M5g の後、外枠の見た目を本物の Win95/98 窓枠に寄せ、ADR-29 で予告した Phase 3 掃除を
β.2 が Win で焼ける間に Linux 本機で前倒しし、M5f 根治 + M5g + 外枠を束ねて β.2 を切った。
**「開発 = Linux / 挙動修正 = Win」の原則どおりの分担**で進めたセッション。

#### ① 外枠を Win95/98 風 2 段 4 色 raised に作り直し (commit `00f159a`、ADR-33 更新)
- ✅ 初版 `_WindowFrame` は片側 1 色 (上左 #FFFFFF / 下右 #404040) の 2px ベタ塗りで「Win95 と
  違う感じ」とフィードバック。古典 3D システムカラーで「外側 1px + 内側 1px」の 2 段ベベルに:
  上/左 = #DFDFDF→#FFFFFF、下/右 = #000000→#808080。明 (上左) を先・暗 (下右) を後に塗り、
  右上/左下の隅は暗が勝つ = ボタンではなく「窓」に見える raised 陰影。
- ✅ `test_resize_grips.py` の bevel テストを 4 色 2 段に更新。コーナー拡大レンダリングで目視検証。

#### ② M5f Phase 3 掃除 (commit `6d5feb1`、ADR-35)
- ✅ `main.py`: `sys.exit()` を try の外へ。正常終了 (`SystemExit:0`) や secondary→primary 転送の
  `return 0` まで error.log に記録していた副次バグを停止 (実機 error.log の 4 件の痕跡を確認)。
- ✅ `ipc.py`: primary 受信を `waitForReadyRead/waitForDisconnected` の同期ブロック (最大 0.7 秒/
  接続) → `readyRead`/`disconnected` シグナルの非同期方式に。K-SystemZ 連打の累積ブロック対策。
- ✅ `tests/test_ipc.py` 4 件新規 (IPC は従来未テスト)。全 134 → 138 passed。実プロセス間でも
  secondary exit 0 + error.log の SystemExit 不増を確認。

#### ③ `v0.1.0-beta.2` タグ切り (commit `62c09c1`)
- ✅ M5f フリーズ根治 + M5g UI 操作性 + 外枠 polish を 1 本に束ねた prerelease。CI 成功で
  Releases に `k-file-windows.zip` (約 48.7MB) upload 済。**β.1 が Win 稼働中なら自動アップデート
  (案②) の本番初発火確認になる**。
- ⚠ **Phase 3 (②) は β.2 タグより後の commit `6d5feb1` なので β.2 には未同梱** — IPC/error.log
  の実機確認は β.3 を切ってから。

---

## 8. 次にやること

### 将来の課題 (2026-08-29 整理、K-SystemZ 側セッションでユーザーと合意して記録)

v1.2.2 出荷後の「業務並走・報告ベースの小改修」段階を踏まえ、改善・発展の余地を棚卸しした。
**着手順の推奨は A-1 → B-1 → B-2 → C-1**。いずれも未着手・未決 (ユーザーの GO が出てから)。
設計思想 (レトロ UI / ローカル完結 / 確認ダイアログ禁止 / ksystemz.db 読み取り専用) の範囲内で
成立するものだけを載せ、禁止事項に触れるものは D にまとめた。

#### A. 足元の完成度
1. **Mac 自動更新の実機消込** — v1.2.1→v1.2.2 の通し (`docs/MAC.md` Phase 3 チェックリスト) は
   2026-08-29 時点で **まだ記録なし** = Mac のアプリ内自動更新は一度も実機で通っていない。
   Mac を災害時復旧端末と位置づける以上、最優先。ついでに F2 拡張子保護も実機確認
2. **コード署名 (Windows)** — 年 1〜4 万円。実害は「新規 PC 導入時の SmartScreen 警告」のみなので
   PC 増設予定がなければ保留のままで合理的 (v1.0 からの恒久残課題、方針変更なし)
3. **`test_ipc` の実機衝突分離** — 単一インスタンスキー `k-file-instance-v1` をテスト時だけ
   環境変数で差し替える小物
4. **依存棚卸し** — K-SystemZ 本体の四半期点検 (次回 2026-10、OSV.dev + Web 検索、熟成 2 週間) に
   k-file の `requirements.txt` (PySide6 / pypdf 等) も組み込む。外部ファイルを直接開くアプリなので
   優先度は本体の PyMuPDF と同等

#### B. K-SystemZ との連携を深める (発展余地が最も大きい)
現状の連携は「本体 → k-file にフォルダパスを渡す」の一方向のみ。k-file は Inbox → 事件投入時に
**必ず rename ダイアログを通る**ので、ここが本体の各機能への入口になる。すべて ksystemz.db を
**読むだけ**で成立するよう設計する (RO 厳守)。
1. **投入時 rename の命名規約プリセット (推奨・効果大)** — 本体の送受信記録台帳
   (`backend/mail_log.py`) は `YYMMDD【送】タイトル（依頼者）相手先.pdf` をファイル名パースで
   索引化している。投入先が `２　発信` / `３　受信` のとき `260829【送】` / `260829【受】` を
   rename の初期値に差し込み、`（依頼者）` を ksystemz.db の `case_persons` から補完する。
   確認ダイアログを増やさず既存 rename 画面の初期値を賢くするだけ。台帳の取りこぼし
   (旧式名・括弧なし) が減る。**要事前決定**: ①依頼者 = `case_persons.role` のどれか
   (本体の FAX 保存名ロジックと揃える) ②日付 = 今日 or ファイル更新日
2. **K-search → k-file の 1 ボタン** — K-search (本体衛星・5004) の検索結果行に
   「k-file で開く」(親フォルダを `k-file.exe "path"` で渡す) を追加。k-file 側改修ゼロ、
   K-search 側 1 ボタン。検索 → 整理が一続きになる
3. **Inbox 行の推定事件表示** — ファイル名に含まれる事件名/依頼者名から `cases.case_name` と
   部分一致で推定事件を薄く表示 (誤投入対策「可視化 + 回復」方針と整合)。精度が出ないと邪魔に
   なるため **B-1 で命名が揃ってから**
4. **K-OCR / k-retapa との接続** — scan フォルダの OCR 未処理 PDF に Inbox 行マーク + 右クリック
   「K-OCR にかける」(K-OCR は exe 化済、引数渡しの確認要)。レターパック追跡記録
   (`{送付日}追跡_`、送信フォルダに【送】と対で保存) を同一日付のペアで隣接表示

#### C. k-file 単体の機能拡張 (設計思想の範囲内)
1. **Word / Excel のテキストプレビュー** — 現在 PDF / 画像 / テキスト / JSON のみ。PySide6 単体では
   描画不可。①K-search `extractor.py` (COM 経由で本文抽出済) の方式で**テキストだけ**表示、
   ②Word→PDF 変換して QPdfView (Word 起動が要り重い)。①が現実的、依存追加なしで可
2. **F12 投入履歴のサムネ版** — 従来からの改善候補。PDF 1 頁目サムネは preview_pane の仕組みを
   流用、履歴が多いと重いので遅延生成
3. **Inbox への「保留」動線** — 中央 → Inbox 方向の戻し (`<<`) は一時保留のまま (§15 の検討
   (a)〜(d) 未決)。誤投入の戻し / 別事件へ運ぶ需要が実運用であるか次第
4. ~~未割当ファンクションキー~~ — **v1.3.0 (2026-11-17) で解消**。F1 = ごみ箱 / F6〜F9 = クイック起動 /
   F11 = 削除 に割当済 (F10 は Windows 標準のメニュー用)。追加の空きは Shift 段のみ
5. **事件フォルダ雛形の作成** — `1_文書 … 6_訟務資料` の生成を本体 / k-file のどちらも持って
   いなければ、Ctrl+O で「フォルダ未作成の事件」を選んだ時に雛形生成する案。本体側 `open-folder`
   の挙動を先に確認
6. **.icns アプリアイコン (Mac)** — 従来からの改善候補

#### D. 「やらない」を維持するもの
- Explorer 既定ハンドラの乗っ取り / ツリービュー / ダークモード / クラウド連携 / 確認ダイアログ追加
  (§2 禁止事項。レトロ UI と最速投入という価値の根)
- 差分更新 (案③) — 業務アプリでは更新途中の起動不能リスクが勝る。zip 全体更新 + SHA256 で十分
- ksystemz.db への書き込み — Dropbox 同期下で競合。B-1〜B-4 も読むだけで成立させる

### 2026-12-18 セッション: ウインドウの縁の掴み直し + 事件タブの ◀ ▶ → `v1.3.2` 正式リリース

**この日やったこと** (WSL 側セッション、Win venv でテスト・offscreen 描画確認。すべてユーザー報告/要望):

#### ① ウインドウのリサイズが掴みにくい (ADR-50、`a7d7639`)
- **ユーザー報告**: 「ウインドウサイズを変更する掴みがうまくできない」。聞き取り結果 =
  **Win 機 / 上の辺と四隅 / 別の物が反応する**。追って「**上下を小さくしようとすると、矢印は
  変わるのにウインドウが移動してしまうのが最大の難点**」と補足
- **原因** (コード読みで特定。実マウスでの再現はしていない): ADR-32 では左/右/下だけ overlay
  グリップで、上辺と左上隅は `TitleBar` の mouseMove/mousePress が自前で判定していた
  1. **矢印なのに移動**: TitleBar は上端 6px に入った move で `setCursor(↕)` するが、タイトル文字の
     `QLabel` (子 widget、mouse tracking なし) の上に降りると TitleBar に move が届かなくなり
     `unsetCursor` されない = ↕ が残る。press は子から伝播して位置判定されるので、6px より下なら
     `startSystemMove`。**カーソル表示と press 判定が別経路**だったのが本質
  2. **右上隅**: 掴む場所が無い (× に被せないため ADR-32 で非対応と割り切り) → 最小化/最大化/× が反応
  3. **左上隅**: 6×6px のみ (下の隅は 16×16px)
- **修正**:
  - `ResizeGrips` に `top` / `top_left_h,v` / `top_right_h,v` を追加し**四辺四隅を overlay に統一**。
    上の両隅は L 字 (横腕 16×6 + 縦腕 6×10) で、タイトルバーのアイコン・ボタンに被せない。
    左右辺グリップは y=16 から (旧: タイトルバー高さ 22 から)。`top_inset` 引数は廃止
  - `reposition()` 内で `window.setContentsMargins(f,f,f,f)` (`_FRAME_MARGIN = 4`、最大化中 0)。
    中身が 4px 内側へ寄り、その帯が Win95 のサイズ変更枠になる (外枠ベベル 2px は従来の
    `_WindowFrame`、残り 2px は QMainWindow の灰色地)。グリップ厚 6px = 枠 4px + 中身側 2px
  - `TitleBar.__init__(..., top_resize=True)` を追加。メインウインドウは `False` (全面移動専用)。
    **ダイアログは既定 True のまま = 従来挙動**。ユーザーに「ダイアログも移動のみにするか」確認 →
    「いじらなくていい」
- **検証**: offscreen で実 `MainWindow` を描画して 4px 枠の見た目を目視 (本物の Win95 窓枠に近い)。
  `test_resize_grips.py` 6→8 件 (配置を四辺四隅に更新 / margin の確保と最大化時 0 /
  `top_resize=False` で帯が無効)。**実ドラッグ (startSystemResize) は platform 依存で未検証**

#### ② 事件タブが溢れると見切れる (ADR-51、`68a9985`)
- **ユーザー要望**: 「たくさん開くとタブが見切れる。あふれたら ◀▶ を出して 1 つずつ動かしたい」
- **実態**: `setUsesScrollButtons(True)` は以前から有効 (§M5 期「タブが多数で見えなくなる問題」で
  対応済のつもりだった)。offscreen で 9 タブ開いて描画すると、右端に幅 16px の**平坦な灰色 +
  数 px の三角**が出ているだけで、無効側はほぼ不可視 = 機能はあるが気づけない
- **修正**: `case_pane._TabScrollButtonPainter(QObject)` を `_DropTabBar` 内蔵の 2 つの
  `QToolButton` に installEventFilter し、**Paint だけ横取り**して Win95 のスクロール矢印風に描く
  (面 #C0C0C0 / 白・#404040 の 1px ベベル / 4×7px の三角を fillRect の縦線 4 本で = アンチ
  エイリアス無し / 無効側は #808080 + 白影 / 押下で sunken + 1px ずらし)。幅は QSS
  `::scroller { width: 36px }` (⚠ **この値は 2 個の合計**。20px と書いたら 1 個 10px になった)
- **不採用**: ①QSS だけで装飾 (ベベルは付くが三角は Windows スタイル任せで小さいまま。矢印画像を
  `::left-arrow { image }` で差す手は、QSS から相対 URL を引く仕組みが今は無く PyInstaller 同梱も
  絡むので見送り) ②`setArrowType(NoArrow)` + 文字 "◀" (QTabBar が layout のたびに arrowType を
  戻す懸念) ③自前ボタンを別に置いて内蔵を隠す (enabled/visible の同期が要り過剰)
- **検証**: `tests/test_case_tab_scroll.py` 新規 4 件 (収まれば非表示 / 溢れたら表示 + ツールチップ /
  ▶ 1 クリックで先頭タブ 1 つ分だけ流れ currentIndex は不変 / 三角が黒 7px・無効側は灰 7px)

#### リリース
- fix `a7d7639` + fix `68a9985` → bump `cc154e4` → tag `v1.3.2` → CI test→build→build-mac→Release
  全緑。アセット 5 点、prerelease=false / repo の latest。テスト 217→223
- 環境メモ: 例によって WSL から Win venv でのテストは `test_font_fallback` 1 件 + `test_ipc` 3 件が
  落ちる (修正前から同じ・CI は緑)。offscreen で実 `MainWindow` を出す時は、**APPDATA を WSL 側
  パスに向けると sqlite が `database is locked`** になる → Windows 側 (`%LOCALAPPDATA%\Temp` 配下) の
  使い捨てフォルダを APPDATA に渡す (実 kfile.db も汚さない)

**残る課題**:
1. **Win 実機で v1.3.2 を確認** — ①上辺・下辺で高さを縮める (矢印の場所で押せば必ずサイズ変更)
   ②右上隅を斜めに掴める・× が誤反応しない ③事件を 6〜7 個開いて ◀ ▶ で 1 つずつ送れる
   ④4px 枠の見た目 (気に入らなければ枠なし + 帯だけの案に戻せるが、帯が × の端に被る)
2. **Mac 実機のアプリ内自動更新 Phase 3 チェック** (`docs/MAC.md`) — 依然未実施。v1.2.1 → v1.3.2 で通す
3. v1.3.1 (横長 PDF) / v1.3.0 (F キー再編) の Win 実機確認も未実施のまま
4. ダイアログの TitleBar 上端リサイズ帯 (矢印と動作の食い違いが残る) — ユーザー判断で据え置き
5. コード署名 (Windows) — 恒久の残課題

---

### 2026-12-10 セッション: 横長 PDF のプレビューフリーズ修正 → `v1.3.1` 正式リリース (hotfix)

**この日やったこと** (WSL 側セッション、Win venv でテスト・再現実行):

- **ユーザー報告**: 「特定のファイルを触るとフリーズする」。対象はデスクトップ (ローカル、Inbox 監視下)
  の PDF 1 本。PowerPoint 2021 出力、2 ページ、**960×540pt の横長 (16:9)**、465KB、暗号化なし
- **切り分け** (この順で潰した):
  1. ファイル破損 / PDFium が解析で固まる説 → **否定**。Win venv の PySide6 6.11.1 で
     `QPdfDocument.load` 5ms、400/800/1600px 幅の `render` も各 2〜15ms、テキスト抽出も正常
  2. Dropbox 同期 I/O 説 (ADR-29/30) → **否定**。ファイルはローカル
  3. **表示側 (`QPdfView`) のレイアウト振動説 → 的中**。実 `PreviewPane` に実ファイルを表示し、
     offscreen でペイン幅を 1px ずつ動かしながら viewport の Resize イベントを数えた。
     高さ 800 のとき幅 649 までは 1 回、**650 で 9,817 回、652 で 19,667 回、653 で 39,337 回 (5 秒)、
     654 で 15 秒待っても戻らず** (= 実機の「固まって強制終了」)
- **原因**: FitToWidth は「ビューポート幅 → 拡大率 → 文書の高さ」が連動する。スクロールバーが
  AsNeeded (Qt 既定) だと、横長ページで「バー無し = 溢れる / バー有り = 収まる」の境界寸法に
  嵌った瞬間に表示/非表示が無限に切り替わる。境界は概ね「ペイン高さ ≒ ページ数 × 幅 × (縦/横)」
  付近で、横長 2 ページだと高さ ≒ 幅 × 1.1 = **プレビューペインがほぼ正方形の時** = 普段のレイアウトで
  普通に踏む。縦長 A4 は 1 ページで必ず溢れるので踏まない (= これまで顕在化しなかった理由)
- **修正** (`0a9ed01`、ADR-49): `_build_pdf_page` で `setVerticalScrollBarPolicy(ScrollBarAlwaysOn)` +
  `setHorizontalScrollBarPolicy(ScrollBarAlwaysOff)`。ビューポート幅がバーの有無で変わらなくなり
  連鎖が起きない。修正後、幅 250〜1400 × 高さ 500/800/1000 の全掃引で Resize は常に 1 回
- **回帰テスト** (`tests/test_preview.py::test_landscape_pdf_does_not_oscillate_scrollbar`、216→217):
  白紙の横長 2 ページ PDF を bytes で手組み (依存追加なし) → `PreviewPane._render_pdf` → 幅 600〜719 を
  掃引して Resize が 20 回未満であること + バーポリシーの assert。⚠ 修正を外すとポリシー assert で
  落ちることは確認したが、**白紙 PDF で振動そのものが再現するかは未確認** (実ファイルでは再現済)
- **`v1.3.1` を正式リリース**: fix `0a9ed01` → bump `5d09047` → tag `v1.3.1` → CI test→build→
  build-mac→Release 全緑。アセット 5 点、prerelease=false / repo の latest
- 環境メモ: 前回同様、WSL から Win venv でのテストは `test_font_fallback` 1 件 + `test_ipc` 3 件
  (k-file 実機起動中) が落ちる。いずれも修正前から同じで CI は緑
- **再現手法メモ (次に「特定のファイルで固まる」が来たら)**: ①`QPdfDocument` 単体で load/render を
  計時 (エンジン起因か) → ②実 `PreviewPane` を offscreen で出し、寸法を掃引しつつ
  `faulthandler.dump_traceback_later` でハング検出 (表示起因か)。WSL からは
  `QT_QPA_PLATFORM=offscreen WSLENV=QT_QPA_PLATFORM .venv/Scripts/python.exe` で Win 側 Qt を直接叩ける

**残る課題**:
1. **Win 実機で v1.3.1 を確認** — 更新バナー → [更新...] → 問題の PDF を選んで固まらない /
   プレビュー表示中にウインドウ・ペイン幅を動かしても固まらない / 常時表示の縦バーの見た目
2. **Mac 実機のアプリ内自動更新 Phase 3 チェック** (`docs/MAC.md`) — 依然未実施。v1.2.1 → v1.3.1 で通す
   (同じ不具合は Mac でも起こり得るので更新推奨)
3. v1.3.0 の Win 実機見た目確認 (下記 2026-11-17 の残課題 1) も未実施のまま
4. コード署名 (Windows) — 恒久の残課題

---

### 2026-11-17 セッション: ファンクションキー再編 + クイック起動の可変化 → `v1.3.0` 正式リリース

**この日やったこと** (WSL 側セッション、Win venv でテスト実行。すべてユーザー要望):

- **クイック起動フォルダの可変化**: 要望「クイック起動フォルダを増やしたい。表示名やフォルダを
  追加削除できるように。今は 1 つ追加したいが、将来 Shift+F キーで増やせるように」
  - 従来は F6 雑記録 / F7 一時保管 の 2 枠固定 (表示名はコード直書き)。これを
    「表示名 + フォルダ」の並び順つきリストにした。**並び順 = キー割当** (`core/quick_launch.SLOTS`):
    1〜4 件目 F6/F7/F8/F9、5〜8 件目 Shift+F6〜F9、9 件目以降 Shift+F1/F3/F4/F5/F11/F12 (最大 14 件)。
    Shift+F2 (事件フォルダ名変更) と Shift+F10 (Windows 標準) は避けている
  - 保存先 = `kfile.db.settings` の `quick_folders_json`。旧キー (`quick_notes_path` /
    `quick_temp_path`) は新キーが無い時だけ読み替えて引継ぎ、消さない (旧版へ戻しても壊れない)
  - 設定ダイアログ: 2 行の入力欄 → 一覧表 (キー / 表示名 / フォルダ) + 追加 / 削除 / 上へ / 下へ / 参照。
    キー列は並び順から自動。ダイアログ高さ 700 → 780
  - **不採用にしたもの (ユーザー判断)**: メニューから開く方式 (「一発に意味がある」)、
    タブ右クリックからの登録 (さしあたり不要)
- **FunctionKeysBar の Shift 段**: Shift 段に登録が 1 つでもある時だけ、Shift 押下中にバー全体が
  Shift 段表示に切り替わる (空なら切り替えない = Shift+クリック複数選択でのちらつき防止)。
  Shift 検知は MainWindow のアプリ全体 eventFilter (KeyPress/KeyRelease の Key_Shift、
  WindowDeactivate で必ず通常段へ戻す)。`keyTriggered` は `(int, bool)` に変更。
  Shift 段を使っている間は Shift+F2「事件名変」も Shift 段に表示
- **削除 F8 → F11**: クイック起動を F6〜F9 に固めるため移動。**従来 F8 はセルのクリックのみで
  キーは未結線だった** (ドキュメント上は「Del / F8」) → F11 はキーでも動くようにした。
  キー / セルとも `_on_strip_delete` (Inbox 選択優先 → 中央)
- **F1 = ごみ箱を開く**: 「ヘルプにショートカットは不要」とのユーザー判断で未実装のヘルプ枠を転用
  (一度 F9 に置いたが、クイック起動 4 枠を確保するため F1 へ)
- **Ctrl+O の既定を全件に**: 「現在進行中のみ」チェックの既定を ON → OFF (開くたびに全件、記憶しない)。
  `CaseRepo.search` の上限 200 件 (事件番号の新しい順) は据え置きで、到達時は件数欄に
  「新しい順に 200 件まで表示 (検索で絞り込めます)」と明示
- テスト 210→216 (`tests/test_quick_launch.py` 6 件)。オフスクリーン起動のスモークで、旧設定引継ぎ /
  追加・並べ替え・削除 / F6〜F9・Shift+F6 起動 / Shift 段切替 / F11・F1 / Ctrl+O 既定を確認
- **`v1.3.0` を正式リリース**: feat `334d25d` → bump `f59001b` → tag `v1.3.0` → CI test→build→
  build-mac→Release 全緑。アセット 5 点、prerelease=false / repo の latest
- 環境メモ: WSL から Win venv でのテストは前回同様 `test_font_fallback` 1 件が環境固有で落ちる
  (CI では緑)。`test_ipc` 3 件は実機で k-file 起動中だと落ちる (将来の課題 A-3)

**残る課題**:
1. **Win 実機で v1.3.0 の見た目・操作確認** — 設定ダイアログのクイック起動一覧、F キーバーの表示名の
   収まり (全角 4 文字程度が目安、長い名前は切れる)、Shift 段の切替
2. **Mac 実機のアプリ内自動更新 Phase 3 チェック** (`docs/MAC.md`) — 依然未実施。v1.2.1 → v1.3.0 で通す。
   **Mac では F11 が macOS 標準の「デスクトップを表示」に取られる可能性** (Del とセルのクリックは使える)
3. Ctrl+O の 200 件上限を引き上げるかは未決 (全件既定で届きやすくなった。要望が出たら)
4. コード署名 (Windows) — 恒久の残課題

---

### 2026-07-27 セッション: F2 リネームの拡張子保護 → `v1.2.2` 正式リリース

**この日やったこと** (WSL 側セッション、Win venv でテスト実行):

- **F2 リネームの拡張子保護**: ユーザー報告「F2 で名前を変更するとき拡張子を消してしまうことがある。
  そのまま登録が完了してしまい、拡張子なしのファイルができてしまう」
  (F2 ダイアログは stem のみ初期選択だが、全選択して打ち直すと拡張子ごと消えたまま確定できた)
  - 対応: F2 確定時、新しい名前に**拡張子らしい suffix が無ければ従前の拡張子を自動付加**。
    「あえて拡張子を変更した」場合 (`.txt` 等が付いている) はそのまま尊重する (ユーザー指定の仕様)
  - 「拡張子らしい」判定 = ピリオド + 英数字 1〜10 文字で英字を 1 つ以上含む。
    `報告書v1.2` の `.2` や `判決.控訴審` の `.控訴審` は名前の一部とみなし、従前の拡張子を補う
  - 実装: `core/file_ops.ensure_suffix` (Qt 非依存の純ロジック) + `main_window` の F2 確定 2 箇所
    (`_on_rename_in_case` / `_on_rename_in_inbox`) で **is_dir でないときだけ** 適用。
    フォルダの F2 / Shift+F2 (事件フォルダ rename) は対象外
  - テスト 204→210 (`test_file_ops.py` に `ensure_suffix` 6 件)
- **`v1.2.2` を正式リリース**: bump `325d573` → tag `v1.2.2` → CI test→build→build-mac→Release
  全緑。アセット 5 点 (`k-file-windows.zip` / `.sha256` / `k-file-setup.exe` / `k-file-macos.zip` /
  `.sha256`)、prerelease=false / repo の latest。Win/Mac とも次回起動時に更新バナーが出る
- 環境メモ: このセッションは **WSL 側から Win venv (`.venv/Scripts/python.exe`) でテスト実行**。
  `test_font_fallback.py` の 1 件 (`test_no_substitution_when_preferred_exists`) はこの組合せだと
  変更前の main でも落ちる環境固有の失敗 (CI ubuntu では緑)

**残る課題** (前回から変わらず + 本件):
1. **Mac 実機で v1.2.1 → v1.2.2 のアプリ内自動更新を Phase 3 チェック** (`docs/MAC.md`) —
   Mac 自動更新の初の実機通し。ついでに F2 拡張子保護の動作も実機確認
2. **コード署名 (Windows)** — 恒久の残課題 (v1.0 から継続)
3. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版 / .icns アプリアイコン

---

### 2026-07-15 セッション: Mac タブ空白バグ修正 + Mac アプリ内自動アップデート → `v1.2.1` 正式リリース

**次の能動アクション (最優先)**: **Mac 機に v1.2.1 を手動で入れる案内を、セッション冒頭でユーザーに出す。**
コマンドは現状サマリ冒頭の 🔴 ブロックにコピペ完成形で置いてある。これが「最後の 1 回の手動更新」で、
以後 Mac もアプリ内のボタン 1 つで更新できる。入れたら `docs/MAC.md` の **Phase 3 チェックリスト**
(自動更新の実機確認) を次の版 (v1.2.2 以降) を出したときに回してもらう。

**この日やったこと** (すべて Linux 側セッション。Mac 実機確認は未実施 = 次回):

- **① 事件タブの文字が出ない (Mac) を修正** (`5b13d35`、ADR-47)
  - ユーザー報告「mac で開くとタブの文字が表示されず、どの事件ファイルを開いているか分からない」
  - **フォント/描画の問題ではなかった**。Mac の readdir が日本語名を **NFD (濁点分解)** で返すため、
    `_parse_case` の NFC リテラル `"文書フォルダ"` と一致せず解析が丸ごと失敗 → 表示名が空文字 →
    「枠だけで文字のないタブ」。切り分けはユーザーに **パスバーの表示**を聞いて確定
    (フォルダ名が丸ごと出る = 解析失敗の裏付け。フォント問題なら他の文字も崩れるはず、が崩れていない)
  - 修正: 照合前に `unicodedata.normalize("NFC", path.name)`。同種の罠がある
    `case_repo.resolve_folder` も NFC 揃え。`_tab_label` で「解析失敗でも空タブにしない」防御を追加
    (命名規則から外れたフォルダで **Win でも空タブになり得た** 潜在バグも封鎖)
  - 既知の副作用: **Mac で記録済の F12 履歴は case_code 欄にフォルダ名全体が入っている**
    (今後の記録は正しい)。履歴からの事件フォルダ復帰は前方一致なので実害なし、表示が長いだけ
- **② Mac 用アプリ内自動アップデート** (`7f24f30`、ADR-48) — Phase 3 の積み残しを解消
  - ユーザー要望「手動更新は構わないが、せめてアプリ内でボタン一つで更新したい」
  - フローは Win と同一、実行系だけ差し替え: sh スクリプト + `ditto -x -k` で `.app` まるごと差し替え
    (`write_mac_updater_script`)。PID 消滅待ち → 展開 → 旧 `.app` を `.old` 退避 → 設置 → `open`、
    失敗時はロールバックして旧版を起動。`~/.config/k-file/updates/updater.log` に経緯
  - **Gatekeeper 警告は出ない** (検疫マークはブラウザ DL 品に付く印。アプリ内 DL には付かない)
    = 更新のたびの `xattr -cr` が不要になる
  - Release に Win/Mac 両 zip が載るので asset は OS で選び分け、fallback でも他 OS のものを掴まない
  - CI mac ジョブに `k-file-macos.zip.sha256` を追加 (整合性検証が Mac でも効く)
  - 副産物: **Mac の表示倍率変更後の自動再起動も修復** (従来は PowerShell を呼んで失敗し警告)
  - 検証: Mac 実機が無いため、**生成した sh を Linux 上で実際に実行** して確認
    (`tests/test_updater_mac.py`、ditto/open/xattr を偽コマンドに差し替え)。テスト 188→204
- **`v1.2.1` を正式リリース**: bump → tag `v1.2.1` → CI test→build→build-mac→Release。
  アセット 5 点 (`k-file-windows.zip` / `.sha256` / `k-file-setup.exe` / `k-file-macos.zip` /
  **`k-file-macos.zip.sha256` を初同梱**)。Win 機は v1.2.0 の自動更新バナーから v1.2.1 へ

**残る課題**:
1. **Mac 実機での確認 (次回)** — v1.2.1 手動導入 → タブに事件名が出るか → 次版で自動更新の Phase 3 チェック
2. **コード署名 (Windows)** — 恒久の残課題 (v1.0 から継続)
3. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版 / .icns アプリアイコン

---

### 2026-07-10 セッション: macOS 対応 Phase 1〜3 (フォント) → `v1.2.0` 正式リリース

**この日やったこと** (Phase 1 は Linux 側、Phase 2 以降は Mac 実機セッション):
- **Phase 1 (Linux 側)**: CI に `build-mac` ジョブ (macos-latest/arm64、`needs: test`) + spec の
  darwin 分岐 (.app BUNDLE、NSHighResolutionCapable)、Mac では自動更新チェック無効化
  (updater が PowerShell 前提のため)、`docs/MAC.md` 新設 (`70c0fc3`)
- **Phase 2 (Mac 実機、事務所 Mac / Apple Silicon)**: チェックリスト**全項目クリア** (ユーザー確認)。
  結果詳細は `docs/MAC.md` に記録。要点:
  - 見つけて直したバグは 1 件のみ: **ウインドウ内メニューバーが macOS で非表示** (`4b21694`)。
    親なし `QMenuBar()` は cocoa でグローバルメニューバー扱いになり、一度 native 化すると
    `setNativeMenuBar(False)` を後から呼んでもレイアウトに乗らず非表示のまま。
    生成時に親 widget を渡して回避 (Windows/Linux 無影響)
  - この Mac は **Office 由来の MS Gothic / MS UI Gothic が実在** (QFontDatabase で確認) =
    表示崩れが無かった理由。frameless リサイズ / 投入 (Option+数字, D&D, 右クリック) / Undo /
    F12 / Del→Finder ゴミ箱 / プレビュー / コピー→Finder 貼り付け すべて問題なし
  - **Win でフリーズ前科 (ADR-29/30) のフォルダを開いてプレビューしても発生せず** (ユーザー確認)。
    オンラインのみファイルの DL 遅延だけ業務並走で継続観察
  - ksystemz.db は `~/Library/CloudStorage/Dropbox/K-system/ksystemz/ksystemz.db`、
    `office_info.doc_root_path_mac` が実パスと一致することを sqlite RO で確認済
- **Phase 3 前半 = IPAゴシック同梱フォールバック (`856cbd8`)**: **ユーザー決定 (2026-07-10) で
  フォント方針を一部更新 — 「常時 IPA」ではなく「システムに MS Gothic があればそれを優先、
  無い環境だけ同梱 IPAゴシックへ代替」**。`src/ui/font_fallback.py` の `ensure_gothic_fallback`
  (QFontDatabase 判定 → `addApplicationFont` + `QFont.insertSubstitution`、main.py が QSS 適用前に
  呼ぶ)。`resources/fonts/` に ipag.ttf (v003.03) + IPA フォントライセンス v1.0 全文を同梱
  (再配布条件)、spec の datas に追加。テスト 4 件追加 (184→188、両経路を monkeypatch で強制)
- **`v1.2.0` を正式リリース**: bump `7cb5b26` → tag `v1.2.0` → CI test→build→build-mac→Release
  全緑。prerelease=false / repo の latest、**アセット 4 点 (`k-file-macos.zip` を Release に初同梱)**。
  Win 機は v1.1.1 の自動更新バナーから v1.2.0 へ
- **Mac 実機の開発環境を構築**: `~/Desktop/k-file` (clone + `.venv`、Python 3.14 + PySide6 6.11.1)。
  テスト 188 全緑 (Win の symlink skip 2 件も Mac では走る)。ソース起動は
  `.venv/bin/python -m src.main`。ビルド版は `~/Applications/k-file.app` (v1.2.0 リリース版を
  `xattr -cr` で検疫解除して設置)。**Mac は自動更新が無いため、新版は Release の
  `k-file-macos.zip` を手動 DL → 差し替え → `xattr -cr`** (Phase 3 後半で解消予定)

**残る課題**:
1. **Mac 用自動アップデート** (Phase 3 残り) — PowerShell updater のシェルスクリプト +
   .app 差し替え版への書き直しが最大の作業 (2026-07-08 見積どおり)
2. **コード署名 (Windows)** — 恒久の残課題 (v1.0 から継続)
3. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版 / .icns アプリアイコン

**次の能動アクション**: `v1.2.0` で Mac + Win 業務並走。Mac で要望・不具合が出たら
Mac 実機セッションでも「修正 → push → CI → リリース」を一通り回せる (今回のセッションで実証済)。

---

### 2026-07-08 セッション: `v1.1.1` hotfix 出荷 + Win 実機確認完了 + Mac 対応方針の検討

**この日やったこと**:
- **`v1.1.1` hotfix を出荷** (詳細は現状サマリ冒頭)。v1.1.0 の「拡大後 100% に戻して再起動しても
  拡大が残る」バグ (自己再起動の `QT_SCALE_FACTOR` env 継承) を `_apply_ui_scale` の毎回 pop で修正
  (commit `1f0ecc8`)。回帰テスト 3 件追加 (181→184)。
- **Win 実機確認を完了 (ユーザー確認)**: ①hotfix (150%→100%→再起動で 100% 復帰) ②125〜200% の
  レイアウト崩れ — いずれも問題なし。v1.1.2 不要、**v1.1 系はクローズ**。
- **将来の Mac 対応の方向性を検討・確定** (着手時期は未定、結論のみ確定):
  - **方式は mac ビルド (PySide6 クロスビルド) 一択。WEB 版ファイラー衛星は不採用** —
    ブラウザはローカルファイル操作 (フォルダ監視 / 移動 / 既定アプリ起動 / ごみ箱) が原理的に
    できず、実用にはローカル常駐エージェントが必要 = 二重開発で本末転倒。守秘 (ローカル完結原則)
    とも相反し、F12/Ctrl+W 等キーボード体系もブラウザと衝突するため。
  - **繋ぎは Parallels 等の Win 仮想環境** (開発ゼロで現行 Win 版がそのまま動く)。Mac が主力と
    確定した時点でビルド着手。
  - **自分専用なら Apple 署名・公証 (年 $99) は不要**: Gatekeeper の審査は DL 品の初回起動のみ。
    初回だけ「このまま開く」(or `xattr -d com.apple.quarantine`)。アプリ自身が DL する自動更新
    zip には検疫マークが付かないため、以後の自動更新は警告なしの見込み。事務所内配布を始める
    段になったら課金検討。
  - **フォント方針 (ユーザー決定)**: PixelMplus 等ドット絵風フォントの同梱は「ガタガタしすぎて
    極端」なので**避ける**。第一候補 = **IPAゴシック同梱** (MS Gothic 寸法互換で px レイアウト
    見切れリスク最小 / IPA フォントライセンスで同梱再配布可 / Win 版「なめらか」モードに近い顔)
    + Mac では描画モード「中間/なめらか」既定 (「ガタガタ」はビットマップ字形が無く成立しない
    ため無効化)。ヒラギノは異常時フォールバックの保険のみ (モダンな顔 + 寸法差で主役にしない)。
    レトロ感は beveled 外枠・灰色・高密度側で維持。
  - **着手時の主作業 (見込み順)**: ①updater の Mac 対応 (PowerShell → シェルスクリプト +
    .app 差し替え) が最大 ②Finder 連携 (CF_HDROP コピペ `ui/clipboard_ops.py` / Explorer で開く /
    ごみ箱 `infra/recycle_bin.py`) ③フォント同梱 (上記)。パス解決は `case_repo.py` が
    `doc_root_path_mac` 対応済で土台あり。X: は Mac に無いので Inbox 等のパス設定は Mac 用に
    持ち直し (設定ダイアログで吸収)。

**残る課題**:
1. **コード署名 (Windows)** — 恒久の残課題 (v1.0 から継続)。
2. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版。差分更新 (案③) は当面保留。

**次の能動アクション**: `v1.1.1` のまま業務並走。要望・不具合が出たら同じ流れ
(実装 → push → CI → 自動更新) で対応。Mac 対応は必要性が確定した時点で上記方針から着手。

---

### 2026-07-01 セッション: 表示倍率 (UI scale) → `v1.1.0` 正式リリース

**この日やったこと**:
- **表示倍率 (UI scale) 機能を実装** (ADR-46)。ウインドウ・文字・全 widget をパーセンテージで
  一律拡大縮小。Qt の `QT_SCALE_FACTOR` をデバイスピクセル段で効かせる方式 = QSS も固定 px も
  書き換えず、Win95 レイアウトの px 不変条件 (ADR-42 等) を比率のまま保つ。
  - `src/core/ui_scale.py` (新規、Qt 非依存): 倍率の正規化 (clamp/parse) + 段階移動 (step_up/down)
    + `scale_factor_str` (QT_SCALE_FACTOR 用文字列)。SETTING_KEY=`ui_scale_percent`、SCALE_STEPS=
    75/100/125/150/175/200。
  - `main._apply_ui_scale`: QApplication 生成前に kfile.db の倍率を読み `os.environ["QT_SCALE_FACTOR"]`
    へ反映。100% では env に不干渉 (= OS 倍率 ADR-45 に無影響)。
  - 表示メニュー → 表示倍率: ラジオ (75〜200%) + 拡大 Ctrl++ / 縮小 Ctrl+- / 標準 Ctrl+0。
    倍率変更時は現状と違えば再起動を促し、承認で自動再起動 (`_relaunch_app`)。
  - `updater.write_relaunch_script`: 更新の relaunch を流用した「旧プロセス消滅待ち→起動」だけの
    PowerShell (zip 展開なし)。IPC 単一インスタンスロック解放を待ってから起動するので競合しない。
  - 高倍率で復元ウインドウが画面外に出ないよう `_restore_window_size` を availableGeometry でクランプ。
  - テスト: `tests/test_ui_scale.py` 19 件追加 (162→181)。
- `v1.1.0` を **正式版** として push + タグ → CI test→build→Release 全緑、prerelease=false / repo の
  latest / 3 アセット。稼働中の v1.0.0 は起動時に v1.1.0 を検知して更新バナーを出す。

**残る課題 (v1.1 以降)**:
1. **Win 実機で 125〜200% のレイアウト崩れ確認** (今回の最優先の検証)。ADR-45 で「拡大時の見え方は
   実機要確認」とされていた唯一の残リスク。端の見切れ / ボタン内文字の収まり / にじみを各倍率で確認し、
   崩れたら該当固定 px を個別調整して v1.1.1 hotfix。※ビットマップ字形は 100% で最もシャープ、非 100%
   では中間/なめらか寄りに滲む (「表示 → 文字の描画」で切替可)。
2. **コード署名** (恒久の残課題、v1.0 から継続)。未署名 = 新規インストール時に Win SmartScreen 警告。
3. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版。差分更新 (案③) は当面保留。

**次の能動アクション**: Win 実機で表示倍率 (125〜200%) の崩れを確認。問題があれば固定 px 調整で
v1.1.1、無ければそのまま業務並走。

---

### 2026-06-21 セッション: v1.0 配布固め → `v1.0.0` 正式リリース

**この日やったこと**:
- 更新 zip の SHA256 整合性検証を実装 (ADR-43)。CI が `k-file-windows.zip.sha256` (sha256sum 形式)
  を出力 → `update_banner._verify_checksum` が DL 後・展開前に照合、不一致は fail-closed で適用中止。
- Inno Setup インストーラ (`installer/k-file.iss`) を新規追加 (ADR-44)。ユーザー領域
  (`%LOCALAPPDATA%\Programs\k-file`) に管理者権限なしで導入 → 既存 zip 上書き型 自動更新と両立。
  CI が choco で Inno を入れ ISCC でビルド、`k-file-setup.exe` を Release/artifact に追加。
- High-DPI 追従 (ADR-45)。`main.py` で `HighDpiScaleFactorRoundingPolicy=PassThrough`。
- CI バグ修正: VERSION 抽出を行頭アンカー化 (docstring 内の例行を誤検出していた)。
- `v0.1.0-beta.12` を切って Win 実機で全確認 (インストーラ動作 / 125-150% 表示 / β.11→β.12
  自動更新の全工程 = バナー + SHA256 照合 + 適用) → いずれも OK。
- 実務運用で問題なしとのユーザー判断で 1〜2 週間並走を待たず **`v1.0.0`** を正式リリース
  (prerelease=false / repo の latest、3 アセット添付)。テスト 152→162 件。

**残る課題 (v1.0 以降)**:
1. **コード署名** (唯一の残課題)。未署名のため新規インストール時に Win SmartScreen「発行元不明」
   警告が出る (zip より .exe インストーラの方が強く出る)。有料証明書 (年 ¥1〜4 万) の費用対効果で
   判断。署名すれば警告解消 + 自動更新経路 (唯一の遠隔攻撃面) の本命防御にもなる (SHA256 では塞げない)。
2. 改善候補: `test_ipc` の実機衝突分離 / F12 投入履歴のサムネ版。差分更新 (案③) は当面保留。

**次の能動アクション**: `v1.0.0` を業務並走で使い込み、要望・不具合が出たら同じ流れ
(実装 → push → CI → 自動更新) で対応。大きな機能追加が要れば M8 として起票する。

---

### 2026-06-05 セッション成果 + 今後の課題 (セキュリティ / 配布 / 改善)

**この日やったこと**:
- レイアウト崩れ 2 件根治 → β.8 (F4 半幅の更新列同期 ADR-38 / プレビュー情報行の幅暴走 ADR-39)
- 更新通知バナーの「インフォメーションバー見切れ」根治 → β.9 (font 明示 9pt) + β.10
  (ステータスバー 16→20px / バナーボタン 14→18px、ADR-40)
- **CI にテスト実行ゲート追加** (commit `9f45d6e`、上記 §15 末の記録参照)。
- セキュリティ評価を実施 (法律実務=守秘の観点)。**良い点**: ローカル完結で外部送信なし /
  ksystemz は RO / `shell=True`・`os.system`・`eval`・`pickle` 不使用 (外部コマンドは全て list 形式
  = コマンド注入面なし) / 通信は TLS 検証あり。**唯一の遠隔攻撃面 = 自動アップデート経路**
  (乗っ取られると依頼者ファイルを持つ PC で任意コード実行になり得る)。

**今後の課題 (優先順)**:
1. ~~GitHub アカウント 2FA~~ → **済み (Authy、ユーザー確認 2026-06-05)**。自動更新の信頼の根。
   補足: GitHub リカバリーコードを Authy とは別に保管 / フィッシング (偽ログイン画面) に注意。
2. ~~CI でテスト実行~~ → **済み (今セッション)**。
3. **更新 zip の完全性検証 (SHA256、多層防御の保険)**: CI で zip の SHA256 を計算して Release
   本文に載せ、アプリ側 (`update_banner._on_dl_finished` の展開前) で照合する。未着手。
4. **配布の本格化 (M6 / v1.0 に向けて)**: インストーラ化 (Inno Setup 等、案: 現 zip 上書き →
   installer silent 実行、メモ `project_install_update_direction`)、**コード署名** (未署名のため
   Win SmartScreen が「発行元不明」警告。証明書は有料 ≒ 年 1〜4 万円で費用対効果判断)、
   Explorer 右クリック「k-file で開く」シェル拡張。
5. **改善候補**: High-DPI / 画面スケーリング (125%/150%) 表示の確認 (ビットマップ font + 固定 px
   前提のため崩れる恐れ。今回の F4/列幅バグもピクセル手調整起因)、`test_ipc` の実機衝突分離、
   F12 投入履歴のサムネ版。

**次の能動アクション**: `v0.1.0-beta.11` (= コピペ機能 ADR-41 + バナー見切れ真因根治 ADR-42 +
既存の F4 列ズレ/inbox squeeze/バナー を同梱、Release 公開済) を業務並走で使い込み、業務凍結級
バグが出なければ v1.0 stable へ。とくに **コピペ (Ctrl+C/X/V + 右クリック、Explorer 双方向)** を
実業務で叩く + **バナーがバー内に収まっているか**を Win 実機で確認 (ただし「直ったバナーが出る様子」を
見るには β.11 稼働中に β.12 が要る ＝ 自己更新 UI の宿命)。上記 3〜5 は v1.0 までの課題として随時着手。

---

### M5f フリーズ根治 Phase 1 (2026-05-29) + Phase 2① (2026-06-01) 完了 → 実機効果測定 完了 (2026-06-04 再現なし=根治見込み) → Phase 2② は封印

β.1 配布後、ユーザー業務並走で「**ファイルをクリックした時 / 移動・リネームした
直後にアプリが固まり、強制終了せざるを得ない**」フリーズが頻発と報告。調査の結果、
症状は「見た目は普通だが無反応」= **メインスレッドが同期 I/O でブロック**される
典型 (例外クラッシュではない。`error.log` は `SystemExit:0` のみで crash 痕跡なし)。

**根本原因** (詳細 §15 ADR-29):
- 事件フォルダは **Dropbox をレジストリで X ドライブにマウント**して X: 経由参照。
  Dropbox の「オンラインのみ (placeholder)」ファイルは **read した時に** hydrate
  完了まで長時間ブロックする (stat だけなら比較的速い)。
- preview_pane が PDF/画像/テキストの read+デコードを**メインスレッドで同期実行**
  していた = ファイルをクリックする度に最高頻度で X: read。これが主犯。
- Inbox は全てローカルなので無傷。「事件 (X:) 側操作でだけ固まる」非対称と一致。

**Phase 1 (完了・push 済 commit `5a46013`)**: preview の読込を `QThreadPool` worker
へ全面的に逃がした (ADR-29)。stat/read/QImage デコードは worker、main は結果から
GUI 構築のみ。seq 採番で連打 stale 破棄、150ms 超で「読込中...」表示。テスト
`tests/test_preview.py` 10 件追加 (全 112 件 green)。CI 成功 = artifact
`k-file-windows` (48MB)。

#### Phase 2① (完了・push 済 commit `7b953d9`)
§8 で「Phase 2 の安全な前哨」として予告した純関数最適化を実施。`folder_scanner` を
`os.scandir()` 化し、`is_dir()/is_file()/stat()` を `os.DirEntry` キャッシュから取って
metadata syscall を「ファイル数 × 数回」→「列挙数回」に削減 (Win)。**出力 (CaseScan/
FileEntry) は完全同一・`case_pane` 無改造・非同期化なし** (= 軸A「作業量を減らす」、
軸B 非同期化は残った場合のみ)。`tests/test_folder_scanner.py` 10 件新規 (従来
folder_scanner はテスト未整備だった)。全 122 件中 Win venv 120 passed/2 skipped。詳細 §15 ADR-30。

#### 次セッションでやる優先順

1. ~~**Phase 2① の実機効果測定**~~ → **✅ 完了 (2026-06-04)**。Win 実機で業務並走し
   「使用状況は良好で、いまのところフリーズが再現されることはない」とユーザー報告。
   = 軸A「作業量を減らす」(scandir 化) **だけ**でフリーズ根治の見込み。よって下記
   Phase 2② は**封印**し、発動条件は「特定の重いフォルダで再発した時だけ」に後退。
   - ユーザー観測「**いつも固まるフォルダは決まっている気がする**」→ 万一再発したら
     全体非同期化ではなく**その重いフォルダだけ別処理**に寄せる (下記 2 の指針)。
2. **Phase 2② (封印中・①で再発した場合のみ): 重いフォルダの別処理**
   - ①で全走査が安くなれば「操作後 refresh は毎回全走査 = 常に ground truth」の単純さを
     保てる。残る場合の手は 2 つ: (a) 操作後 refresh の**差分更新** (走査ゼロ化。ただし
     delta 計算の正しさ + 全走査経路との二重管理/モデル drift が新リスク)、(b) コールド
     初回の**部分非同期** (preview と同じ seq-guard。非同期境界をデータ取得だけに限定し
     `_populate`/選択復元は無改造、M5f Phase 1 のパターン流用)。
   - case_pane.py (最複雑) のナビ全体非同期化は高リスク (self._scan セット→ボタン再構築
     →browse の順序依存、走査中クリック競合)。**全体ではなく重いフォルダだけ**に寄せる。
     呼び出し点: `_load_case` (タブ切替)、`_browse`/`_show_current`、`refresh_current_view`、
     右クリック `_build_case_submenu`。
3. ~~**Phase 3 (任意の掃除)**~~ → **✅ 完了 (2026-06-04、commit `6d5feb1`、ADR-35、M5h②)**。
   IPC の同期待ち (`ipc.py` の `waitForReadyRead(500)`+`waitForDisconnected(200)`、K-SystemZ
   連打で累積) を `readyRead`/`disconnected` シグナルの非同期方式に + `main.py` の
   `except BaseException` が正常終了 (`SystemExit:0`) まで error.log に書く副次バグを修正
   (`sys.exit()` を try 外へ)。`tests/test_ipc.py` 4 件追加。⚠ β.2 より後の commit なので
   Win での効果確認は β.3 から。

### M5e 完了 (2026-05-27) → `v0.1.0-beta.1` 切り済 → Win β 検証 + 業務並走

M5e で β 配布前の polish + 自動アップデート機構 案② 実装、`v0.1.0-beta.1` を
2026-05-27 にタグ切り。CI 成功で Releases に prerelease + `k-file-windows.zip`
upload 済。**ここから先は Win 機での β 業務並走テスト** に移行。

#### 次セッションでやる優先順

1. **Win β.1 検証 (= 業務並走の入口)** ← まず最優先
   - Win 機で zip DL → 展開 → 起動 → 業務並走で 1〜2 週間使う
   - **特に未 Win 検証の項目** (M5e で入った変更を実機で確認すべき):
     - ウインドウ外クリックで preview が消えないこと (ADR-28 で撤回した
       defensive clear がファイルロックを再発させないか)
     - F3 close → 再 F3 で前ファイル即表示 (同上)
     - Ctrl+F 絞込検索 が日本語ファイル名で動くこと
     - 選択追従系 (rename/move/delete 後の隣接行 + プレビュー) が違和感なく動くこと
     - Name 列幅同期がリネーム/移動操作で崩れないこと
   - 自動アップデート機構自体は β.2 を出すまで実発火しない (= 今回は無動作確認のみ)
2. ~~**β.1 で問題が出れば β.2**~~ → **✅ `v0.1.0-beta.2` 切り済 (2026-06-04、commit `62c09c1`)**。
   M5f 根治 + M5g + 外枠 polish を束ねた prerelease (β.1 のバグ待ちではなく、根治分を早く
   届けるため積極的に切った)。**β.1 が Win 稼働中なら、起動時に「🔔 v0.1.0-beta.2 が公開
   されました [更新...]」→ 自動 DL → 再起動 → β.2、が自動アップデート機構 (案②) の本番初
   発火確認になる** ← 次の能動アクション。Phase 3 掃除 (error.log/IPC、commit `6d5feb1`) は
   β.2 より後なので未同梱、必要なら β.3 で束ねる。
3. **β → v1.0 stable (M6)**: β.2 を 1〜2 週間 Win で業務並走し重大バグが出なければ
   `VERSION="1.0.0"`。stable 前提 (docs/VERSION-BUMPING.md): 診断コード撤去 (= Phase 3 で
   前倒し済) / installer 化 / icon.ico / code signing。**将来方針「インストーラ導入 + アプリ内
   アップデート」= 現 zip-in-place 自動更新 (案②) を installer silent 実行型に作り直す**分岐が
   ここで効く (ユーザー希望 2026-06-04)。

### β タグの切り方 (覚え書き)

1. `src/__version__.py` を `VERSION = "0.1.0-beta.X"` に編集
2. commit + push
3. `git tag -a v0.1.0-beta.X -m "..."` (annotated tag、`v` prefix 必須 CI 条件)
4. `git push origin main --follow-tags`
5. CI (`.github/workflows/build.yml`) が走り、`v*` タグでは Releases に
   prerelease で zip upload される
6. 次回 dev 開始時、必要なら `VERSION = "0.1.0-beta.(X+1)-dev"` に戻す

### 自動アップデート機構の状況 (M5e で実装済の案②)

- 起動 1.5 秒後に裏で `https://api.github.com/repos/windom21-cpu/k-file/releases`
  を 1 リクエスト → 最新 release の zip asset を見て、ローカル version より新しければ
  status bar 左に「🔔 v0.1.0-beta.X が公開されました [更新...] [×]」を表示
- 「更新...」 → 確認 → `QNetworkAccessManager` で zip DL (進捗ダイアログ) →
  `%APPDATA%/k-file/updates/k-file-windows.zip` 保存
- DL 完了 → 確認ダイアログ「今すぐ再起動して適用しますか？」 → updater バッチを
  `%APPDATA%/k-file/updates/apply_update.bat` に書き出し → `subprocess.Popen` で
  detached 起動 → k-file 自身を `close()` で終了
- updater バッチ (`src/core/updater.py::write_updater_batch`):
  1. `tasklist | findstr k-file.exe` で k-file プロセスが消えるまで wait (最大 30 秒)
  2. install_dir (= k-file/) を install_dir.old/ にリネーム
  3. PowerShell `Expand-Archive` で zip を install_dir/ に展開
  4. install_dir/k-file.exe を起動 (start /b で detach)
  5. install_dir.old/ を削除 (失敗しても黙る)
- dev 実行 (= `python -m src.main`、`sys.frozen` 無し) では適用ステップで
  「dev mode では自動適用無効」メッセージを出して終わる (DL までは動く)
- 設定ダイアログ「自動アップデート」セクションで OFF 可能 (DB key
  `auto_update_check_enabled`)

### M5c 完了 (2026-05-25) → 2 回目検証 (2026-05-26 ✅ 完了) → M5d 反映 (済)

M5c で 1 回目 Win 機本番テスト報告 (プレビューロックで削除不能 / Inbox 2 倍表示 /
タブ氏名空 / 単一インスタンス未対応 / 0KB スキャン / Office・JSON プレビュー欠如
等) を一括解消。

2 回目 Win 機検証 (CI run `26435251281` の zip artifact 相当を `python -m src.main`
で dev 実行、PySide6 6.11.1 cp310-abi3) で M5c 全項目検証 → 残バグを M5d で解消
→ ユーザー業務並走で「問題なし」を確認、β タグ準備完了。

### M3/M4/M5 完了 (2026-05-23) → 1 回目 Win 機検証 (済) → M5c 反映 (済)

### dev の足場 (M5 で正式化される仮実装)
- 事件フォルダ: `~/k-file-test-data/事件/` を `case_pane.py` の `_DEV_DOC_ROOT`
  で直読み → M5 で ksystemz.db +「事件を開く」ダイアログに置換
- Inbox 監視対象: `~/k-file-test-data/inbox-{scan,desktop,work}` + 実 `~/デスクトップ`
  を `inbox_pane.py` の `_DEV_INBOX_SOURCES` で直指定 → 設定ダイアログ +
  kfile.db settings に置換 (本番は scan/Desktop/作業 をユーザーがパス選択)
- テストデータは `~/k-file-test-data/` に合成 (ネスト 3 階層・欠番サブ
  フォルダ・実 PDF/画像入り)。リポジトリには含めない (`.gitignore`)

### M5 で実装する範囲

**ksystemz.db は持ち出さず、引き継ぎ書スキーマからモックを生成して Linux で実装する**
(ADR-14)。本物の K-SystemZ コードや実 DB は Win 機にしかなく、業務データを
含むため持ち出し不可。引き継ぎ書 (`~/ダウンロード/AI引き継ぎ_詳細版_v22.md` /
`AI引き継ぎ_セッション_20260521.md`) にスキーマと API ロジックが完全に記載
されているので、それを元にモック DB と実装を Linux で完成、Win 機で実 DB
に対して検証、というワークフローで進める。

#### Phase A (Linux 本機): モック生成
- `tests/fixtures/build_mock_ksystemz_db.py` — 引き継ぎ書のスキーマで
  `~/k-file-test-data/ksystemz.db` を生成:
  - `office_info` (id=1): `doc_root_path = ~/k-file-test-data/事件`
  - `cases` 10 件: `case_code = R060200042..R060200051` (既存テストデータと整合)
  - `case_persons` + `persons`: 各事件に依頼者 1 人 (架空の名前)

#### Phase B (Linux 本機): 実装
- `core/case_repo.py` — sqlite3 `mode=ro` 接続 + 事件検索 (cases ← case_persons
  ← persons の join、case_code/case_name/依頼者名で AND/OR フィルタ) +
  `case_code` 前方一致での実フォルダ解決
- `ui/open_case_dialog.py` — Ctrl+O で開くモーダル (Win95 風 frameless)。
  検索ボックス + 一覧 + 「開く」ボタン。選択した事件を case_pane のタブに追加
- `ui/settings_dialog.py` — Inbox 監視先 (パス + cutoff_days を可変リストで)、
  ksystemz.db パス、kfile.db の場所表示 (情報のみ)。`kfile.db.settings` に保存
- `case_pane.py` 改修 — `_DEV_DOC_ROOT` 廃止、`case_repo` 経由で事件パス取得
- セッション復元 — 起動時に `open_tabs` テーブルから前回タブを再オープン
- フォルダ D&D で事件タブ追加 — メインウインドウへの drop を受けて case_pane へ
- 単体テスト — `case_repo` の検索/解決をモック db で網羅

#### Phase C (Win 機): 実 DB 検証 (1 回目 ✅ 2026-05-25 / 2 回目 ← 次にやること)

**1 回目 (2026-05-25)** の検出事項は M5c で全て反映済:
- 削除/移動/リネーム不能 (PDF プレビューロック) → ADR-22
- タブ氏名表示が空 (実環境の命名規則対応漏れ) → `_parse_case` 拡張
- K-SystemZ から呼ぶたびウインドウ増殖 → ADR-20 (M6b 単一インスタンス)
- 0KB スキャン表示 → 5 秒猶予 + debounce
- Office/メモ帳ファイルが Inbox に出ない → ホワイトリスト撤去 (ADR-19)
- `.k-photo` 等サブアプリ JSON 非表示 → ブラックリスト方式 + プレビュー対応
- フォーカス周りの選択残留 → Tab/click で相手選択クリア
- Desktop 2 件設定で 2 倍表示事故 → dev デフォルト整理 + dedupe 保険

**2 回目 (✅ 2026-05-26)**: Win 機 dev 実行 (`.venv\Scripts\python.exe -m src.main`、
Python 3.14.3 + PySide6 6.11.1 cp310-abi3) で検証。検出事項は M5d で全て反映済:
- F2 リネームが「別のプロセスが実行中です」で失敗 (M5c QPdfDocument.close 単独
  ではハンドル残留) → ADR-23 QBuffer 経由読込みに切替で根治
- F2 ダイアログ開いた瞬間に preview が消える → ADR-22 補足 `_internal_modal_count`
  フラグで自前 modal を判別、preview 維持
- リネーム後・Inbox auto refresh 後に「選択ファイル ≠ プレビュー」または
  「意図と違うファイルが移動」 → ADR-24 path 集合保存・復元で根治
- 事件タブ間で **Copy 動線が無い** → ADR-25 Ctrl+D&D + 右クリックの 2 系統追加
- K-SystemZ サブアプリ拡張子 `.k-photo` が誤称、実際は `.kphoto`/`.kevi`
  (ハイフン無し) → dotfile 例外を `.k` に緩和、プレビュー JSON 対象に追加

**問題なしと確認できた項目** (β タグ前提クリア):
- `.kphoto`/`.kevi` プレビュー (上記対応で動作確認)
- デスクトップフォルダの Inbox → 事件サブフォルダ移動
- K-SystemZ から連打 → ウインドウ単一性 (ADR-20 IPC)
- 日本語フォルダ名 (㈱、㊗、機種依存文字) のパス解決
- case_code 前方一致衝突
- Win .lnk 解決 (PowerShell COM 経由)

**並行作業** (K-SystemZ 側): 2026-05-26 にユーザー連絡で `_is_kfile_running()`
撤去 + psutil 依存削除完了 (返信書 `X:\K-system\k-systemz向け_k-file連携状況_260526.md`)。
K-SystemZ 側は毎回 `subprocess.Popen([kfile_exe, *paths])` を呼ぶだけで OK、
ウインドウ集約は k-file 側 IPC が担う。

### 着手前メモ
- Win .exe ビルドで QtPdf モジュール/プラグインの同梱を確認 (`k-file.spec` / CI)
- `core/` のテストは file_ops / undo_ops / inbox_watcher は緑、`folder_scanner` 未整備
- `case_pane.py` から `_DEV_DOC_ROOT` を外す際、現在の動的サブフォルダ走査 +
  ネスト降下ロジックはそのまま流用可

---

## 9. データモデル / 永続化

### 読み取り専用ソース (K-SystemZ)
- `ksystemz.db` の `cases` テーブル: `case_code`、`case_name`、`status`、`case_type`、`folder_path` 等を参照
- `ksystemz.db` の `office_info` テーブル: `doc_root_path` (Win 用) / `doc_root_path_mac` (Mac 用) を参照
- `sqlite3.connect("file:" + path + "?mode=ro", uri=True)` で接続。Dropbox 同期下のため絶対に書き込まない。

### k-file 専用 DB (kfile.db) の配置
- Linux: `~/.config/k-file/kfile.db`
- Windows: `%APPDATA%\k-file\kfile.db`
- Mac: `~/Library/Application Support/k-file/kfile.db`
- **ローカル配置厳守** — Dropbox 同期下に置かない (機械ごとに独立した履歴)

### kfile.db テーブル
| テーブル | 用途 |
|---|---|
| `drop_history` | 投入・rename・削除・cross-case 移動の全履歴 (Undo 用): id, action ('inject'/'rename'/'delete'/'move'), src_path, dst_path, case_code, category, renamed_to, original_name, status, executed_at, thumb_cache_path |
| `recent_names` | 最近使った名前 (rename 候補): name, last_used_at, use_count |
| `ignored_files` | Inbox 表示から除外したファイル: src_path, ignored_at |
| `open_tabs` | セッション復元用 (前回開いていた事件タブ): case_code, tab_order, last_opened_at |
| `settings` | Inbox 監視対象パス、ksystemz.db パス、フィルタ設定、ソート順など (key/value) |

### ファイル実体方針
- 独自フォーマットを作らない。実ファイルそのものを Copy / Move / 削除のみ。
- 「最悪 Explorer で扱える状態」を常に維持。
- **Inbox → 事件**: Copy → 検証 → 元削除 (途中失敗時は元が残るため安全)。
- **事件 → 別事件 (cross-case D&D)**: Move (`shutil.move`)。Dropbox の 30 日履歴 + 自前 Undo が保険。
- **削除 (Del)**: `send2trash` で OS ごみ箱へ。drop_history に経路記録。Undo は OS ごみ箱からの復元を試行 (失敗時はユーザーに通知)。
- **衝突回避**: dst に同名ファイルがあれば自動連番 (`name (2).ext`、`name (3).ext`、...)。ステータスバーで通知。
- Undo: drop_history を遡り逆操作を実行。アクション別の逆操作を実装 (inject ↔ 元位置に戻す / rename ↔ 旧名に戻す / delete ↔ ごみ箱から復元 / move ↔ 逆方向 move)。

---

## 10. ファイル構成 (予定)

```
k-file/
├── src/
│   ├── main.py            # entry
│   ├── ui/                # PySide6 widget 群
│   ├── core/              # ドメインロジック (Qt 非依存)
│   └── infra/             # 永続化・OS 連携
├── resources/
│   └── style/win95.qss    # Win95 QSS
├── tests/
├── docs/                  # ノウハウ集
├── .github/workflows/     # CI
└── HANDOVER.md            # 本ファイル
```

---

## 11. 環境セットアップ

### Linux 本機 (Ubuntu 24.04 想定、開発用)
```bash
# 初回のみ: apt で python3-venv / python3-pip を入れる (Ubuntu 24.04 ではデフォルト未導入)
sudo apt install -y python3-venv python3-pip

# クローン + venv + 依存インストール
cd ~/デスクトップ/k-file
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# 起動
python -m src.main
```

注意:
- Python 3.12 を使う (k-systemz の Mac venv と揃え、CI も 3.12)
- `requirements.txt` は `==` でピン留め (PySide6==6.11.1, pyinstaller==6.20.0)
- Linux には MS UI Gothic が標準でない → 代替フォントで表示される。実 UI 確認は Win 機で実施

### Win 機 (配布先 / 業務機)
1. CI で生成された `k-file.exe` を GitHub Actions の artifact または Releases から DL
2. ダブルクリックで起動 (PyInstaller --onefile のため初回展開で数秒)
3. インストーラ不要、単一 .exe で動く

### 開発用 Git 設定 (claude セッション後、ユーザ側で 1 回だけ)
```bash
git config --global user.name "windom21-cpu"
git config --global user.email "279377893+windom21-cpu@users.noreply.github.com"
```
(初回 commit は環境変数で渡したため、以降のために設定推奨)

---

## 12. リポジトリ・配布インフラ

- **URL**: https://github.com/windom21-cpu/k-file
- **可視性**: public (CI 分数無制限のため。業務データは含まれず、コードのみのため公開可)
- **配布方針**: 単一リポ + GitHub Releases に直接 upload (k-pdf3 のような separate releases repo は採用しない、当面)
- **CI トリガ** (`.github/workflows/build.yml`):
  - `main` ブランチへの push → .exe を 90 日 artifact 保存 (Actions タブから DL 可)
  - `v*` タグ push → Release 作成 + .exe upload (β は prerelease)
  - 手動実行 (`workflow_dispatch`) も可
- **β / stable 区別**: v0.x.0-beta.N → prerelease、v1.0.0+ → stable

---

## 13. K-PDF3 からの継承と破棄

**継承**:
- 協働スタイル全般
- レトロ UI 最優先方針
- HANDOVER 運用ルール (明示依頼時のみ更新)
- マイルストーン制バージョン運用
- 本機 (Linux) ↔ Win 機の往復ワークフロー
- CI race 教訓 (publish は 1 OS から、`docs/CI-CD.md` 参照)

**破棄 / 不適用**:
- mupdf / qpdf / Sumatra / Adobe 連携 (PDF 専用、k-file には不要)
- Electron autoUpdater (PySide6 にはネイティブ等価物なし、当面手動 DL)
- 98.css (Web 用、PySide6 には QSS で別途実装)

---

## 14. AI セッション交代時の注意

- 新セッション開始時、まず `CLAUDE.md` → 本 HANDOVER.md → `docs/COLLABORATION.md` の順
- HANDOVER.md は **明示依頼時のみ更新**
- 過去の決定を覆す前に、ユーザーに「なぜそうしたか」を確認

---

## 15. 既知の制約 / ADR 状況

### ADR-1: サブフォルダボタンは「左クリック＝閲覧 / Alt・右クリック＝投入」(2026-05-22)
- **決定**: サブフォルダボタンの左クリックは閲覧専用 (ファイルを動かさない)。投入は Alt+0〜9 / 右クリックメニュー / D&D。
- **理由**: 「クリック＝即投入 (Inbox 選択中)」だと、仕分け作業中 (＝ Inbox でファイル選択中が常態) にサブフォルダの中身を見ようとした瞬間に誤投入が起きる。閲覧と投入を入力方法で分離して解決。
- §6 の Alt 仕様 (選択中なら投入 / 未選択なら閲覧) は維持。未定義だった「クリック時の挙動」を「閲覧専用」に確定。

### ADR-2: フォルダの OS 既定ハンドラは乗っ取らない (2026-05-22)
- **要望**: 「フォルダを開くと原則 k-file で開く」(Explorer とは両立、アンインストールで元通り)。
- **決定**: Windows の `Directory\shell\open` verb 乗っ取りはしない。理由: (a) フォルダはファイル種別ではなく per-type の既定アプリ機構が無い → 乗っ取りは全文脈 all-or-nothing で「両立」と矛盾、(b) Explorer 内ダブルクリックは verb を経由しない内部移動で結局効かない文脈が残る、(c) グローバル verb 改変は壊れやすく Windows Update 耐性も低い。
- **代替 (採用)**: ①任意フォルダを k-file のタブで開けるようにする (k-file 内ダブルクリック→タブ)。②事件フォルダの親 (doc_root) を k-file タブで開けば配下は全部 k-file 内で扱える。③K-SystemZ の「フォルダを開く」を `k-file.exe "path"` 呼び出しに変更。④右クリック「k-file で開く」。これらは OS 無改変・アンインストールで完全可逆。
- **保留**: 「Explorer 内ダブルクリック → k-file」の literal 実現は、やるとしても M6 で Win 実機実験 → 上級者向け自己責任トグル止まり。製品既定には組み込まない。

### ADR-3: ネストフォルダはファイル一覧の「フォルダ行」で表示 (2026-05-22)
- **経緯**: M2 で当初「階層タブ」(横タブ帯) を実装したが、子フォルダが多い (年度フォルダ 12 個等) と横タブが破綻する。
- **決定**: 子フォルダをファイル一覧に「行」として表示 (先頭にまとめ・サイズ欄「フォルダ」)。ダブルクリックで中へ、パンくずで戻る。
- **理由**: 縦一覧はスクロールで何個でも捌ける。Explorer 同様の直感。ツリービューではない (常に 1 階層のフラット一覧 + ドリルダウン) ため禁止事項に抵触しない。

### ADR-4: 列ヘッダー左クリック=ソート / 右クリック=列メタ操作 (2026-05-23)
- **経緯**: サイズ列で「KB ↔ MB 切替」のリンクをヘッダーに置きたかったが、左クリック (= ソート) と同時に切替が起きて UX 上混乱した。
- **決定**: 列ヘッダーの**左クリックはソート専用**、**右クリックは列のメタ操作 (KB/MB 切替、将来の他フォーマット切替等)** に分離。サイズ列のヘッダーラベルは「サイズ」のみ (現単位は値側に出る)。
- **理由**: ソートと表示フォーマット切替は役割が違う (ユーザー指摘)。同じヘッダーに混在させると、片方を意図しただけでもう片方が動いてしまう。Win 標準のヘッダー操作とも整合 (Explorer のヘッダー右クリックは「列の表示/非表示」メニュー、k-file ではそこを単位切替に使う)。
- **両ペイン独立**: Inbox と参照フォルダの単位は別々に切替可 (混在許容)。連動が望ましければ後で MainWindow 経由で共通状態化する余地あり。

### ADR-5: ペイン幅は動的計算で「視覚均等」、splitter handle=0 で固定配置 (2026-05-23)
- **経緯**: 中央ペインに左サブフォルダボタン列 (固定 ~140px) があるため、`splitter.setSizes` を素朴に 1:1 にすると「Inbox とファイル一覧の見た目」が約 20% 不均衡になる。手動で毎回 splitter を動かさせるのも UX が悪い。
- **決定**: `MainWindow._apply_pane_layout` で `inbox = (total - strip_width - case_left_offset - handle) / 2` を毎回計算し、「Inbox 幅 ≒ 中央ファイル一覧幅」が常に成立するよう設定。`splitter.setHandleWidth(0)` で手動 drag を無効化 (固定レイアウト) し、副次的に Inbox 右辺と CasePane 左辺の sunken 縁を「ペインの暗 2px + 中央ストリップの明 1px」で対称化する余地が生まれる。
- **理由**: 法律事務の実機は 1920×1080 / 1600×900 等まちまち。固定比率では一つに合わせると別で破綻する。動的計算 + 固定配置で全環境で同じ見た目を保証。F3 トグル (2 カラム ↔ 3 カラム) でも再計算される。

### ADR-6: Inbox と参照フォルダの間に「中央コマンドストリップ」(2026-05-23)
- **経緯**: マウス派ユーザーのために、頻用操作 (投入 / 無視 / Undo) のボタンを置く場所が欲しかった。
- **決定**: Inbox と参照フォルダの間に縦バー (幅 28px、`src/ui/command_strip.py`) を置き、`▶▶` 投入 / `✕` 無視 / `↶` Undo を縦中央に配置。Norton Commander / Total Commander の中央コマンド列に倣う設計。
- **後続**: M3 で `▶▶` 1 個 → サブフォルダ対応の動的 `>1`〜`>0` 群に拡張 (ADR-8)。

### ADR-7: 投入は即実行 / rename ダイアログは F2 のみ (2026-05-23)
- **経緯**: M3 初版では Alt+0〜9 / D&D / `>>` ボタンすべてで rename ダイアログ (`Esc=元名のまま投入` / `Enter=入力名`) を出していたが、マウス派/キー派ともに「ダイアログが邪魔、移動は素早く実行したい」という反応。
- **決定**: **投入・移動系はすべて即時実行** (Alt+0〜9 / 右クリックメニュー / D&D / ストリップ数字ボタン)。衝突時は自動連番 + ステータスバー通知のみ。rename したい時は **F2 で別途リネーム** (Windows 標準動線)。
- **理由**: 投入とリネームは別概念。投入の中で rename を要求すると思考が止まる。Windows Explorer 流儀 (Ctrl+X → Ctrl+V は即実行、F2 で rename) と整合。

### ADR-8: 中央ストリップ = 動的 `>1`〜`>0` ボタン群 (2026-05-23)
- **経緯**: `▶▶` 1 個では「どのサブフォルダに投入したか視覚化されない」。マウス派は事件ごとに変わるサブフォルダ群に対応した投入ボタンが欲しい。
- **決定**: ストリップに **現在事件のサブフォルダ alt_key に対応した `>1`〜`>9` + `>0` (事件フォルダ直下)** を動的に配置。1 クリック = 投入 + そのフォルダを開く (Inbox 未選択時は閲覧のみ)。`>` の向きで「Inbox から右へ移動」を視覚化。
- **連動**: 事件タブ切替・サブフォルダ +/− でストリップが自動再構築 (`CasePane.subfoldersChanged` → `MainWindow._sync_strip_targets`)。

### ADR-9: `<<` = 実 OS デスクトップへ戻す (2026-05-23)
- **経緯**: 中央から Inbox 方向の逆動線が欲しい (誤投入の戻し / 一旦保留して別事件に運ぶ)。
- **検討**: (a) k-file 管理の「保留」フォルダ案、(b) 既存 Inbox 監視先のどれかへ戻す案、(c) 実 Desktop へ戻す案、(d) cross-case Move のみで対応する案。
- **決定**: **(c) 実 OS デスクトップへ送る**。理由: 実 Desktop は OS 管理で消えない (k-file 管理の独自フォルダは k-file が消えると不安)。実 Desktop を Inbox 監視対象に追加すれば round-trip も成立。
- **実装**: ストリップ `<<` ボタンで `file_ops.move(src, ~/デスクトップ)` 実行 + history 記録。Inbox 監視に実 Desktop を追加 (同名 "Desktop" ラベルで合流、`cutoff_days=7` で古いファイル抑制)。

### ADR-10: フォルダ動線ボタンはパス行右に集約 (2026-05-23)
- **決定**: 事件フォルダ単位の操作 (シェル系) は **パス行の右** に。サブフォルダ単位の操作 (構成系) は **サブフォルダ列の下** に。
- **配置**:
  - パス行右: 「他事件へ」(ショートカット作成、AB 集約用)
  - サブフォルダ列下: `+ 追加` / `− 削除`
- **理由**: 操作対象 (事件全体 vs サブフォルダ単位) と空間的対応を一致させる。`+ -` は左列のサブフォルダ群の延長、シェル系は事件のパス表示の延長。

### ADR-11: 他事件への集約は直接ショートカット配置 (2026-05-23)
- **経緯**: 夫婦事件 (AB) のような関連事件で、文書を A に集約し B には A への入口だけ残す運用がある。当初は「事件 → デスクトップ shortcut → Inbox → 他事件 root へ D&D」を想定したが、Inbox はフォルダリンクを拾わないため不成立。
- **決定**: パス行に **「他事件へ」ボタン** を追加。クリックで他事件タブのメニュー → 選択で **現事件 root のショートカット (Win: .lnk / Linux: symlink) を直接 target 事件 root に作成**。デスクトップ経由不要。
- **理由**: 集約マーカは「事件間の関係」を表すもので、デスクトップ経由は中間ステップが多すぎる。k-file 内で完結する直接動線が業務ループに乗る。

### ADR-12: Inbox ソースごとに `cutoff_days` フィルタ (2026-05-23)
- **経緯**: Desktop を Inbox 監視に入れると過去の蓄積 (PDF 数十件) が Inbox に並んで邪魔。
- **決定**: `InboxSource` dataclass に `cutoff_days: int | None` を追加。指定がある時は「現在時刻から N 日より古い更新日時」のファイルを除外。scan/作業 は `None` (全件)、Desktop は `7` 日。
- **将来**: M5 設定ダイアログでユーザーがソースごとに編集可能にする。

### ADR-13: trash の Undo は OS Recycle Bin に委譲 (2026-05-23)
- **経緯**: Del → OS ごみ箱 (`send2trash`) は OS 標準の安全動線だが、自動復元が OS 依存で fragile。Win では `Shell.Application` COM が locale 依存 (動詞名 `Restore` vs `元に戻す`) で誤動作リスクあり。
- **決定**:
  1. `Ctrl+Z` は **trash エントリをスキップ** (`db.last_undoable_entry` の SQL で `action != 'trash'`)
  2. 直近 trash の前にあった inject/move/rename が Undo 対象になる
  3. trash 復元は **Windows ネイティブの Recycle Bin 右クリック「元に戻す」** に委譲
  4. k-file は動線を提供: Del のステータスメッセージで案内 + 編集メニュー「ごみ箱を開く」(`explorer.exe shell:RecycleBinFolder`) で 1 クリックで起動
  5. F12 履歴ビューの trash 行「戻す」ボタンは具体的な動線メッセージ (ファイル名 + 編集メニュー案内)
- **理由**: PowerShell COM 経由の自動復元は locale 依存で誤上書きリスクあり。Win ユーザーは Recycle Bin の右クリック「元に戻す」に慣れているため、それに委譲する方が安全かつ直感的。

### ADR-15: 起動時の事件タブ自動 load を撤去 (2026-05-23)
- **経緯**: M2 dev では `case_pane._load_case_tabs` が `_DEV_DOC_ROOT` 直下の事件フォルダを全件自動 load していた。M5 で ksystemz.db + 設定 + セッション復元が揃ったため、自動 load は意味を失った (むしろ ksystemz と無関係なフォルダまで開いてしまう)。
- **決定**: 起動時は **タブを空で開始**。事件タブは以下のいずれか経由で追加する:
  1. **セッション復元** — 前回 `open_tabs` に保存された事件を順次 add_case_tab (case_repo.resolve_folder 経由)
  2. **Ctrl+O「事件を開く」ダイアログ** — ユーザーが意識的に選択
  3. **フォルダ D&D** — k-file ウインドウへの drop で 1 件以上のフォルダを事件タブとして追加
- **理由**: 業務フロー上「どの事件を扱うか」を最初に決めるのが自然。空タブから始まる方が「Ctrl+O で開いて作業 → 終わったらタブを閉じる」というリズムに合う。dev 用フォールバック (`_DEV_DOC_ROOT` 全件 load) は撤去。
- **副作用**: 初回起動は完全な空状態。Linux dev でも `Ctrl+O` (モック ksystemz.db に対して) でアクセスする。

### ADR-16: 事件ショートカットはダブルクリックでタブ切替 (descend しない) (2026-05-23)
- **経緯**: ADR-11 で「他事件へ」ボタンが B 事件 root に A のショートカット (Linux symlink / Win .lnk) を作る挙動を入れたが、k-file 内でこのショートカットをダブルクリックすると B のタブ context のまま A の中身が表示され、パスバーが「事件フォルダ: B... > A事件」になって不自然 (A は B のサブフォルダではない)。
- **決定**: 事件 root 直下のショートカットがダブルクリックされた時:
  1. `resolve_shortcut(path)` で target を解決 (Linux: `Path.resolve()`、Win: PowerShell COM 経由)
  2. target が ksystemz の `doc_root` 直下なら **caseShortcutActivated** シグナルを発火 → MainWindow が `add_case_tab(target)` で **A のタブに切替** (なければ新タブ追加)
  3. doc_root 直下でなければフォールバック (Linux symlink-to-dir なら通常 descend、Win .lnk なら何もしない)
- **視覚的目印**: 事件ショートカット行は `↗` プレフィックスを表示、Win .lnk は `.lnk` 拡張子を表示から省略
- **scan_case_folder 改修**: symlink/.lnk は **左ボタン列の `dirs` には入れず `root_files` に入れる** (事件ショートカットはカテゴリ分類ではなく「別事件への入口」として「0 事件フォルダ直下」ビューに表示する方が意味論的に正しい)
- **物理的なファイルはそのまま** (Explorer/Nautilus でもダブルクリックして開ける)。k-file 内だけ「事件タブ切替」と再解釈する。

### ADR-14: K-SystemZ 連携はモック DB ベースで Linux 実装 (2026-05-23)
- **経緯**: K-SystemZ 本体 (FastAPI/React/SQLite) と実 ksystemz.db は Win 機にあり、業務データを含むため Linux 本機に持ち出せない。だが K-SystemZ 引き継ぎ書 (`~/ダウンロード/AI引き継ぎ_*.md`) には完全なスキーマと API ロジックが記載されており、Linux 上で参照可能。
- **決定**: M5 K-SystemZ 連携は **引き継ぎ書スキーマからモック ksystemz.db を生成して Linux で実装** → CI で .exe ビルド → Win 機で実 DB に対して検証 → エッジケース修正、というワークフローで進める (HANDOVER §8 Phase A/B/C 参照)。
- **守るべき**: モック DB は完全にフィクション (架空の依頼者名 / case_code R060200042..)、リポジトリには `ksystemz.db` を一切含めない。本物の DB は Win 機側のみで運用。
- **Phase C (Win 機検証) で発見されたエッジケース** は Win 機側で修正 push → 本機 pull、または本機で再現可能なら本機で修正。

### ADR-17: MS Gothic は埋め込みビットマップ + AA オフを全 widget に強制 (2026-05-24)
- **経緯**: Qt は標準で TrueType ベクトル + アンチエイリアスで描画するため、
  fontconfig 側で `embeddedbitmap=true` を指定していても無視され、「滑らかな
  MS Gothic 風」になって当時の Win95/98 質感が出ない。QSS 側で `font-family`
  を指定すると Qt が QFont の `StyleStrategy` をリセットするため、`QApplication.setFont`
  だけでは継承されない。
- **決定**: ヘルパ `src/ui/_font_strategy.py::apply_bitmap_font_strategy(root, point_size=None)`
  を新設し、MainWindow + 全ダイアログ (About / Settings / OpenCase / Rename /
  History) で **QSS 適用後の widget tree を walking** して `QFont.StyleStrategy(PreferBitmap | NoAntialias)`
  を再付与。`QToolTip.setFont()` でもツールチップに同戦略を適用。
- **副次効果**: QSS の `font-family` 指定はもはや 1 箇所 (`*` グローバル) に集約可能になった
  (個別 rule は font-size のみ例外指定。`font-family` を書くとそこから下は再び strategy リセット)。
- **新規ダイアログを追加する時** は `apply_bitmap_font_strategy(self)` を `__init__` 末尾で呼ぶこと。
  ダイアログ 9pt なら `apply_bitmap_font_strategy(self, point_size=9)`。
- **動的に widget を再生成する場所** (事件タブ切替に伴う `case_pane._rebuild_subfolder_buttons()`
  / `command_strip.set_subfolder_targets()` 等) でも、新規 widget には QSS の
  `font-family` が再適用されて strategy が失われるため、生成直後に
  `apply_bitmap_font_strategy(self)` を呼ぶこと。これを忘れると「最初は
  ビットマップ MS Gothic、タブ切替したら滑らかなベクトル」というちぐはぐが発生する。

### ADR-19: Inbox は「監視先フォルダの中身をそのまま見せる」(2026-05-25)
- **経緯**: 初期設計では Inbox は `INBOX_EXTENSIONS = {.pdf, .jpg, ..}` のホワイトリスト方式で PDF + 画像のみ表示していた。本番テスト (2026-05-25) で「Word/メモ帳保存ファイルが拾えない」「`.k-photo` 等 k-systemz サブアプリ生成 JSON が見えないと業務にならない」「デスクトップに作った作業フォルダを事件サブフォルダに運びたい」要望が同時発生。ホワイトリストを拡張し続けても未知の業務拡張子が必ず取りこぼされる。
- **決定**: ホワイトリスト撤去 → **ブラックリスト方式** に転換 (`INBOX_EXCLUDE_EXTENSIONS = {.tmp, .part, ..}`, `INBOX_EXCLUDE_NAMES = {Thumbs.db, .DS_Store, desktop.ini}`)。ドット隠しファイルも原則隠すが `.k-*` 系は k-systemz 連携ファイルなので **明示的に通す**。**フォルダも Inbox に出す** (`InboxFile.is_dir` 追加、サイズ列 `<DIR>` 表示)。
- **副次**: `file_ops.inject` をフォルダ対応に拡張 (`shutil.move` 一発、サイズ検証は省略 = N ファイル byte-by-byte 検証は重く UX 劣化、複合機書き込みタイミング問題もファイル限定)。Inbox フォルダ行ダブルクリックで `add_case_tab` 経由で事件タブとして開く (M6a 汎用ファイラーと整合)。
- **理由**: 業務の現実 (法律実務家がデスクトップ作業フォルダ + サブアプリ JSON + Office ファイル を扱う) に Inbox を寄せる方が「k-file 内で完結」の理念に近い。ノイズ (`Thumbs.db` 等) はブラックリストで除外、ドット隠しは原則オフ + `.k-*` だけ例外で実用性と清潔さを両立。

### ADR-20: 単一インスタンス + IPC (M6b、2026-05-25)
- **経緯**: K-SystemZ から「フォルダを開く」を呼ぶたびに `subprocess.Popen(["k-file.exe", path])` で **別ウインドウが生まれる** → 業務的に使い物にならない (1 回目本番テスト報告)。
- **検討**: (a) K-SystemZ 側で `psutil` でプロセス重複検出 (実装済だが「呼ばない」だけで集約はできない)、(b) k-file 側で `QSharedMemory` + 単純なロックファイル (パス送信ができない)、(c) **`QLocalServer` / `QLocalSocket` で IPC** (送信できる)。
- **決定**: (c) を採用。`src/ipc.py` に `IpcServer` / `try_send_to_primary` を実装。secondary プロセスは起動時に primary に CLI 引数 (フォルダパス群) を改行区切り UTF-8 で送って exit。primary は受信後 `add_case_tab` でタブ追加 + ウインドウを raise/activateWindow。
- **副次**: K-SystemZ 側の「k-file.exe プロセス重複検出」は M6b 完了後 撤去可能 (連携設計の依頼事項)。
- **理由**: Qt 標準で Win/Linux/Mac 透過。Win では名前付きパイプ、Unix では `/tmp` ソケット。プロトコルキーは `k-file-instance-v1` で将来 schema 変更時に旧 server と隔離。

### ADR-21: PyInstaller `--onedir` + zip 配布 (2026-05-25)
- **経緯**: `--onefile` は起動毎に `%TEMP%` への展開コスト (3〜10 秒) があり、K-SystemZ から繰り返し起動する運用では業務リズムを壊す。
- **決定**: `k-file.spec` を `EXE(exclude_binaries=True) + COLLECT()` 構成に切替。CI で `dist/k-file/` フォルダ全体を `Compress-Archive` で zip 化、artifact / Release に `k-file-windows.zip` として upload。ユーザーは zip を任意の場所 (例: `C:\Apps\k-file\`) に展開し、中の `k-file.exe` を実行。
- **副次**: 配布物の運用が「単一 .exe 配布」→「フォルダごと配布」に変わる。配布ファイル数は増えるが、Win 業界の標準的な配置 (Program Files 風) なので問題なし。インストーラ (Inno Setup) が欲しくなれば後で別途追加可能。
- **理由**: 起動コスト改善 (3〜10 秒 → 1 秒程度) は業務並走の体感に直結。`--onefile` の唯一の利点 (単一ファイル配布) は K-SystemZ 連携で `office_info.kfile_exe_path` を 1 行設定するだけなので失っても痛くない。

### ADR-22: プレビューファイルロック解放を「操作前 / 状態遷移時」に分散 (2026-05-25)
- **経緯**: `QPdfDocument.load(path)` は Win 上で **ファイルハンドルを保持し続ける** ため、PDF を選択した状態のままだと send2trash / shutil.move / `Path.rename` が「使用中」エラーで失敗する。1 回目本番テストで「選択ファイルが削除/移動/リネームできない (自分が自分を掴んでいる)」として最も致命的な業務凍結級バグ。
- **決定**: `PreviewPane.clear()` で `QPdfDocument.close()` を明示呼出。以下の状態遷移時に必ず呼ぶ:
  1. 削除 / 移動 (inject/cross-case Move/`<<`) / リネーム 操作の直前
  2. F3 でプレビューを隠す時 (`_toggle_preview`)
  3. ウインドウが非アクティブになった瞬間 (`changeEvent`, `ActivationChange` → `!isActiveWindow()`)
  4. Inbox ↔ 中央テーブル の focus 切替 (Tab / マウスクリック、`eventFilter` で `FocusIn` を捕捉)
- **副次**: Inbox ↔ 中央テーブル間の focus 移動で相手側選択を `clearSelection` + `setCurrentCell(-1, -1)` する設計と一体 (= フォーカスが離れたペインは選択も離れる、ユーザー要望)。
- **理由**: 「常時 close」だとプレビュー継続が破綻するし、「ユーザー操作ごとに毎回 close」だとリスト操作のレスポンスが落ちる。状態遷移の境界 (操作直前 / 隠す瞬間 / フォーカス離脱) だけで close すれば「見ている間はロック、離れた瞬間に解放」という Win Explorer に近い直感的な振舞いになる。

### ADR-18: Inbox 幅 ≒ 中央ファイル名列幅 を resize の度に強制計算 (2026-05-24)
- **経緯**: 旧コードでは splitter に `setStretchFactor(0,1)(1,2)(2,2)` を設定して
  あったため、プレビュー非表示時にその 2/5 分が中央に流れ、Inbox が 1/5 のまま
  になって「Name 列の幅が全然違う」状態が発生していた。
- **決定**: stretch factor を全削除し、`MainWindow.resizeEvent` で `QTimer.singleShot(0, _apply_pane_layout)`
  → Qt のレイアウトパス後に `setSizes` を実行する方式に統一。`_CASE_LEFT_OFFSET=148`
  (= 3 outer margin + 2 border + 140 btn_container fixed + 2 spacing + 2 border + 3 outer margin - 4 Inbox 側 ロス) を反映。
- **必須前提**: `btn_container.setFixedWidth(140)` で固定幅化、両テーブルに
  `setVerticalScrollBarPolicy(ScrollBarAlwaysOn)` で viewport 幅を完全一致。
- **3 カラムモード時** も同公式で `inbox = (usable - offset)/4` を採用 → preview は 2*inbox 幅。
- **教訓** (反省): 当初「フォントレンダリング差」を疑って font metrics 計測まで
  走ったが、本当の原因は **splitter の stretch factor + Qt のレイアウトタイミング**
  だった。ユーザーが先に「splitter サイズ不揃いでは」と指摘していたが私が拾えなかった。
  「直接コストの低い仮説」から検証する順序を守ること。

### ADR-23: PDF プレビューは QBuffer 経由で in-memory 読込 (ファイルパス直 load しない) (2026-05-26)
- **経緯**: M5c 時点で `PreviewPane.clear()` → `QPdfDocument.close()` + `setDocument(None)`
  → 再付与 で Win のファイルロック対策を入れたが、Win 2 回目検証で F2 リネーム時に
  「別のプロセスが実行中です」エラーが残ることが判明。原因は **PDFium が Win 上で
  `close()` 後もファイルハンドル (Direct2D 経由含む) を保持し続けるケース**。
- **検討**: (a) `setDocument(None)` をより強く / processEvents で押し出す
  (b) bytes に読んでから `QBuffer` 経由で load する (c) リトライ + sleep。
- **決定**: **(b) QBuffer 経由 in-memory 読込**。`_show_pdf` で `Path.read_bytes()`
  → `QByteArray` → `QBuffer` (parent=self) → `pdf_doc.load(buffer)`。`read_bytes()`
  完了時点で Python 側のファイルハンドルは閉じ、Qt 側もハンドルではなくバッファを
  読むだけになる。`_release_pdf` ではバッファと QByteArray の Python 参照を None
  に落とすだけで完全解放できる。
- **理由**: Qt にファイルハンドル自体を持たせない方が、Win 上の挙動が原理的に
  予測可能になる (タイミング依存・OS バージョン依存のハンドル残留が起こらない)。
  メモリ使用量は PDF サイズ分増えるが、法律実務 PDF (~50MB 想定) では問題なし。
- **付随**: `preview_pane.py` に `self._pdf_data: QByteArray | None` /
  `self._pdf_buffer: QBuffer | None` を寿命管理用に追加。次回 `_show_pdf` 冒頭
  で `_release_pdf` を呼んで旧バッファ解放 → 新規読込みのフロー。

### ADR-24: テーブル refresh 時の選択は path で復元 (currentIndex 先 → select 後) (2026-05-26)
- **経緯**: Inbox の `QFileSystemWatcher` 経由 auto refresh、rename 後の
  `refresh_current_view()`、KB/MB 切替などで `_populate()` が呼ばれる。素朴に
  `setRowCount` + `setItem` で rebuild すると、同じ行 index が別ファイルを指す
  状態になり、ユーザーが「選択した A.pdf を移動する」つもりが B.pdf を動かして
  しまう事故が発生 (Win 2 回目検証で sk21 が遭遇)。
- **決定**: 両ペイン (Inbox / CasePane) の `_populate` 冒頭で
  `_collect_selected_paths()` → set[str] で選択中ファイルの絶対パスを保存。
  rebuild + sort 完了後に `_restore_selection_by_paths(prev_paths)` で同じ
  path を持つ行を探して再選択する。multi-select 対応。
- **詳細**: `_restore_selection_by_paths` は (i) まず
  `selectionModel.setCurrentIndex(.., NoUpdate)` で **currentIndex を先に
  動かす** → (ii) `QItemSelection` を組み立てて `select(.., ClearAndSelect|Rows)`
  で一括適用する。この順序で行うことで、`itemSelectionChanged` → `_on_table_selection`
  → `fileSelected.emit` が走るタイミングで `currentRow` がすでに新しい行を指して
  いる状態になり、プレビューが「選択行と一致したファイル」を表示する。
- **理由**: 順序を逆にすると、selectionChanged が古い currentRow で発火 → 別
  ファイルがプレビューに出る現象が発生 (Win 2 回目検証で一度遭遇、ADR-24 で
  順序を確定)。
- **キー埋込み**: Inbox は `setData(Qt.ItemDataRole.UserRole, str(path))` で
  Name セルに path を埋め込み、CasePane は `_NameItem.path` 属性を使う。
  ソート後でも一意に識別できる。

### ADR-25: cross-case Copy 動線は Ctrl+D&D + 右クリック明示の 2 系統 (2026-05-26)
- **経緯**: M5c までは事件 A → 事件 B にファイルをコピーする動線が存在せず、
  D&D も Move 一択だった。ユーザー要望: 「事件タブ内ファイルから別事件タブの
  別フォルダへファイルを移行 (コピー) できる動線が欲しい」。
- **検討案** (本ドキュメント 2026-05-26 セッション中で提示):
  - A. Ctrl+D&D = Copy (Win Explorer 標準、最少変更)
  - B. 右クリック →「他事件へコピー / 移動 → サブフォルダ明示」(発見性・精度)
  - C. ドラッグ中の他タブ hover で auto-activate → サブへ drop
  - D. 既存 D&D に「コピー/移動 + サブフォルダ選択」ダイアログを後置
- **決定**: **A + B 併設**。
  - **A (Ctrl+D&D)**: 既存の D&D = Move を維持しつつ、Ctrl 押下中の D&D を
    `e.proposedAction() == CopyAction` で判定して Copy に分岐 (Qt の startDrag
    で `MoveAction | CopyAction` を許可しているため自動的に効く)。落とし先は
    既存と同じ「同名サブフォルダ自動マッピング」で素早く実行。
  - **B (右クリックメニュー)**: 中央ファイル右クリック末尾に「他事件へコピー…」
    「他事件へ移動…」サブメニュー → 他事件タブ一覧 → サブフォルダ一覧 (含む
    「0 事件フォルダ直下」) → 明示指定して実行。落とし先サブフォルダを具体
    指定したい場合に使う。
- **共通実装**: MainWindow に `_do_cross_case_op(op, target_case_root,
  target_dir_resolver: Callable[[Path], Path], src_paths)` ヘルパを抽出。
  `op` ("copy"|"move") と `target_dir_resolver` を渡し分けることで、D&D 経路
  (`_automap_resolver` で同名マッピング closure) と明示経路 (`lambda _src:
  target_dir` で固定) を 1 つのループで賄う Strategy パターン。
- **付随**: `file_ops.copy` 新設 (`shutil.copy2` / `copytree`、衝突自動連番)、
  `undo_ops` に "copy" 対応 (Ctrl+Z で dst を OS ごみ箱へ送るのみ、src は手付かず)。
- **理由**: A は素早さ (ADR-7 と整合)、B は精度 (落とし先サブフォルダ具体指定)。
  両者は競合せず併設可能で、ユーザーの作業文脈に応じて使い分けられる。差分
  更新 (案 C/D) は実装複雑度に対して得るものが少ないと判断。

### ADR-26: ファイル名 絞込検索は常時アイコン + Ctrl+F で展開 + 空白区切り AND (2026-05-27)
- **経緯**: 事件フォルダ内に 100〜200 件の PDF が並ぶケースで、目的ファイルを
  名前で素早く絞り込みたいというユーザー要望。
- **検討案**:
  - A. 常時表示の QLineEdit (場所食い、Win95 風には合うが scan/file 行を圧迫)
  - B. Ctrl+F のみで表示する slide-down バー (発見性に欠ける)
  - C. **常時 🔍 アイコン + クリック or Ctrl+F で展開** (発見性・場所節約の両立)
- **決定**: C。中央ペイン breadcrumb 行の右端に虫眼鏡アイコン (`🔍`) を常時表示、
  クリック or Ctrl+F で同じ行に QLineEdit がインライン展開 (max-width 180px)。
  Esc で解除 + 折り畳み。`..` 行は常に表示。
- **照合方法**: **空白区切り AND の部分一致 (大小無視)**。`受領 田中` で
  「田中受領書.pdf」と「受領書(田中).pdf」両方ヒット。日本語の漢字検索は `.lower()`
  no-op で問題なく動く。`pdf` で拡張子フィルタも可 (= 拡張子も検索対象)。
- **件数表示**: フィルタ中だけ「N / M 件」を入力欄の右隣ラベルに出す。
- **クリア戦略**: サブフォルダ切替 / 事件タブ切替で**自動クリア** (混乱防止)。
  rename/inject/delete でリフレッシュされても**フィルタは継続** (= 作業中の絞込は維持)。
- **Inbox 側は実装しない**: 中央ペイン (事件サブフォルダ内) の方が「200 件並ぶ」
  シーンが多い。Inbox は元々 cutoff_days で日付絞り済で、検索の必要性が低い。

### ADR-27: 自動アップデート機構は案② (起動時通知 + 自動 DL + バッチ適用 + 再起動) (2026-05-27)
- **経緯**: HANDOVER §6 M6c で 4 案 (①通知のみ / ②自動 DL / ③差分更新 / ④WinGet)
  を比較。当初は **案① (~1 日実装、リスクほぼゼロ)** を推奨していたが、ユーザー
  反応「自分で DL + 古いの消すのがだるい」を受けて案②に格上げ。差分更新 (案③)
  は法律実務系で「アップデート途中で起動不能」リスクが許容できないため依然却下。
- **決定**: **案② 実装**。フロー:
  1. 起動 1.5 秒後に `QThread` で `find_newer_release()` (`urllib` で GitHub
     Releases API → ローカル VERSION と比較)
  2. 新版あれば status bar に `UpdateBanner` を表示
  3. 「更新...」 → `QMessageBox.question` → `QNetworkAccessManager` で zip DL
     (進捗ダイアログ、キャンセル可)
  4. DL 完了 → 再度 `QMessageBox.question` → updater バッチ生成 →
     `subprocess.Popen(..., DETACHED_PROCESS)` で detached 起動 → `self.close()`
  5. updater バッチ (`tasklist` で k-file.exe 消滅待ち → `ren` で旧フォルダを
     `.old` 化 → PowerShell `Expand-Archive` で zip 展開 → `start ""` で新版起動 →
     `rmdir /S /Q` で `.old` 削除)
- **実装の要 / 落とし穴**:
  - **install_dir 判定**: `getattr(sys, "frozen", False)` で PyInstaller 配布版を
    判定し、`Path(sys.executable).parent` を install_dir とする。dev 実行
    (`python -m src.main`) では None で適用ステップに進まない (DL 完了メッセージ
    のみ)。
  - **バッチエンコーディング**: cmd.exe は CP932/SJIS が安全。UTF-8 BOM 付では
    動かないことがある。`batch_path.write_text(..., encoding="cp932")` 必須。
  - **CRLF 改行**: cmd.exe バッチは CRLF。`"\r\n".join(...)` で生成。
  - **GitHub Releases asset の redirect**: `RedirectPolicyAttribute` を
    `NoLessSafeRedirectPolicy` に設定しないと S3 系の redirect で 302 のまま止まる。
  - **キャンセル時の handling**: `QNetworkReply.NetworkError.OperationCanceledError`
    だけは黙って return (エラー dialog を出さない)。
  - **`%APPDATA%` の取得**: `os.environ.get("APPDATA")`。Win 以外では
    `~/.config/k-file/updates/` にフォールバック (dev 実行用)。
- **API パス**: `/releases` (全 release リスト) を使う。`/releases/latest` だと
  prerelease がスキップされて β.X 同士の更新通知が出ないため。先頭 (= published_at
  降順) の zip asset 付き release を採用、ローカル VERSION と `is_newer` で比較。
- **バージョン比較 (`src/core/version.py`)**: SemVer ライク。`dev < alpha < beta <
  rc < stable`。"dev" は特例で alpha より下に位置 (`_pre_key` で `(-1, 0, "")`)。
  これで開発中ビルド (`VERSION = "0.1.0-dev"`) も β タグで「更新あり」検知が走る。
- **検証 hooks**: `tests/test_updater.py` で `urllib.request.urlopen` を
  `unittest.mock.patch` で差し替え、API 通信なしで全フロー (パース・選択・
  バージョン比較・バッチ生成) を unit test。Win 側 updater バッチの実動作確認は
  β.2 を切った時の自動アップデート初動が事実上の本番テスト。
- **理由**: 案① と比べて実装工数 +1 セッション程度で、ユーザー手間が劇的に減る
  (DL + 古いの削除 + 新版起動が 1 クリック化)。案③ の差分更新リスクを避けつつ、
  実用的な UX を確保。

### ADR-28: ADR-22 の defensive preview clear を ADR-23 後に撤回 (2026-05-27)
- **経緯**: ADR-22 (M5c、2026-05-25) で PDF プレビューのファイルロック対策として、
  `changeEvent` (ウインドウ非アクティブ)、F3 close、操作前 (rename/inject/delete)、
  ペイン focus 切替 など複数箇所で `preview_pane.clear()` を呼ぶ defensive
  クリアを入れた。ADR-23 (M5d、2026-05-26) で根本対策 (QBuffer 経由 in-memory
  読込み) を入れたことで、表示中もファイルロックが発生しない構造になった。
  しかし defensive clear はそのまま残っており、**ユーザーがウインドウ外を
  クリックする度にプレビューが消える** という UX の劣化が顕在化。
- **判断材料**:
  - ADR-23 で `read_bytes()` 完了時に OS ファイルハンドルは閉じている (PDFium も
    QBuffer 経由なのでファイルを掴まない)
  - 画像 `QPixmap(str(p))` は load 完了時に handle close
  - text/JSON は Python `read_text` で同上
  - → preview 表示中もファイルは常時 free
- **決定**: 以下 2 箇所の `preview_pane.clear()` を撤去:
  - `MainWindow.changeEvent` の `ActivationChange` (= 非アクティブ化) 時
  - `MainWindow._toggle_preview` の閉じる側 (= F3 で隠す時)
  - 連動で `_internal_modal_count` (rename modal 中の clear スキップ用カウンタ)
    も用途消失で削除。
- **残す clear()**: rename/inject/delete/cross-case/<<デスクトップ などの**操作直前**
  は引き続き呼ぶ。これは「ファイルロック解放」目的ではなく「操作後の preview を
  新しいパスに切り替える前のリセット」目的。ペイン Tab 切替時の
  `_focus_inbox_table` / `_focus_case_table` も意図的に維持 (= 操作 pane が変わったら
  preview もリセット)。
- **理由**: ADR-23 を信頼することで、業務操作の最中にプレビューが「ちらつかず・
  消えず」見え続ける状態にする (ユーザーが別アプリを参照しながら k-file の
  プレビューを横目で見るような workflow に必要)。
- **リスク**: 理論上は ADR-23 が file lock 解放を完全に担保しているはずだが、
  万一 PDFium の lazy load などで未知の handle 残留があれば、ウインドウ外
  クリック中に Explorer から rename/delete を試みると失敗する。Win β 検証で
  実機確認。再発したら片方だけ clear() を戻す段階的フォールバック可能。

### ADR-29: プレビュー読込はメインスレッドでなく QThreadPool worker で行う (2026-05-29)
- **経緯**: β.1 業務並走で「ファイルをクリックすると / 移動・リネーム直後に
  アプリが固まり強制終了せざるを得ない」フリーズが頻発と報告。症状は「見た目は
  普通だが無反応」= メインスレッドが同期 I/O でブロックされる典型 (`error.log` に
  crash 痕跡なし、`SystemExit:0` のみ = 純粋なハング)。
- **環境前提 (原因の鍵)**: 事件フォルダは **Dropbox をレジストリで X ドライブに
  マウント**して X: 経由でアクセスしている (Inbox は全てローカル)。Dropbox の
  「オンラインのみ (placeholder)」ファイルは、**`stat` (サイズ/更新日) では中身を
  DL せず比較的速い**が、**`read` (実体読込) した瞬間に hydrate が走り数十秒〜
  長時間ブロック**する。「事件 (X:) 側操作でだけ固まり、Inbox は無傷」という
  観測された非対称はこれで説明できる。
- **主因の特定**: `preview_pane` が PDF (`read_bytes`)、画像 (`QPixmap(str(p))`)、
  テキスト/JSON (`read_text`) の **読込 + デコードをメインスレッドで同期実行**して
  いた。プレビューは「ファイルをクリックする度」に発火 = 最高頻度の X: read。
  移動・リネーム直後の固まりも、`refresh_current_view` → 選択復元 → `fileSelected`
  → preview が対象を同期 read、が引き金。
- **決定 (Phase 1)**: preview の読込を `QThreadPool` + `QRunnable` worker に逃がす。
  - `_load_preview(path, seq)` = worker 側純 I/O 関数。stat / read_bytes /
    `QImage` デコードを全てバックグラウンドで実行 (`QImage` は GUI 非依存なので
    worker 可。`QPixmap` は main 専用なので結果を main で `QPixmap.fromImage`)。
  - `show_file` は seq を採番して worker を起動するだけ。結果は `_on_loaded` で
    受け、**seq が最新の時だけ描画** (クリック連打で古い読込が後から上書きするのを
    破棄)。
  - 旧 `_show_pdf/_show_image/_show_text/_show_json` → `_render_pdf/_render_image/
    _render_text` に再編 (worker 結果から GUI 構築するだけ、I/O なし)。ADR-23
    (QBuffer 経由 PDF) は維持。`_update_info` は worker が stat 済みの size/mtime を
    受け取り main で再 stat しない。
  - 読込が **150ms を超えた時だけ「読込中...」表示** (QTimer)。ローカル即時読込では
    出ないのでチラつかない。**確認ダイアログは追加しない** (規約遵守、モーダルに
    しない)。
- **理由**: 業務凍結級バグであり機能追加より優先 (CLAUDE.md)。メインスレッドから
  X: の重い read を完全に除けば、Dropbox が固まってもアプリは応答し続ける。
- **残作業 (Phase 2/3)**: 事件フォルダ走査 (`scan_case_folder`/`list_folder`) は
  まだメインスレッド同期。**→ フリーズ再発で「stat は比較的速い」は単発の話で、
  iterdir+個別 stat の "山" こそ主因と判明。2026-06-01 に scandir 化で対応した
  (Phase 2①、ADR-30)。** 実機でなお残るなら差分更新/部分非同期 (Phase 2②、§8)。
  IPC 同期待ちと main.py の SystemExit 誤ログは Phase 3 の掃除候補。
- **テスト**: `tests/test_preview.py` 10 件 (worker `_load_preview` の種別判定 /
  読込 / cp932 フォールバック / 切詰め / 破損画像エラー)。全 112 件 green。
- **リスク**: worker と main のスレッド分離で Qt オブジェクト所有権の境界を誤ると
  クラッシュしうる (QImage=worker / QPixmap・QPdfDocument=main を厳守)。連打時の
  seq 破棄が正しく効くかは実機のクリック連打で確認。

---

### ADR-30: 事件フォルダ走査は os.scandir で metadata 一括取得する (Path.iterdir + 個別 stat を避ける) (2026-06-01)
- **経緯**: ADR-29 (Phase 1) で preview 読込を非同期化したが、β 業務並走で**フリーズが
  再発** (タスクキルが必要なハング)。再調査で、固まるのは「ファイル選択→プレビュー」
  ではなく (それは `_on_table_selection` がパスを emit するだけで I/O 無し)、**一覧の
  構築 = 事件フォルダ走査**だと判明。`case_pane` の `_load_case` (タブ切替) /
  `_show_current` (サブフォルダ表示・descend) / `refresh_current_view` (移動・リネーム後)
  が `scan_case_folder`/`list_folder` をメインスレッド同期実行していた。
- **主因の精密化 (ADR-29 の訂正)**: ADR-29 は「stat は placeholder でも比較的速い」と
  したが、`Path.iterdir()` は scandir 由来の stat 結果を捨てて `Path` を返すため、後段で
  1 ファイルにつき `p.stat()` + `p.is_dir()` + `p.is_symlink()` の **3 回以上の metadata
  syscall** が走る。さらに件数バッジ用に各サブフォルダを `iterdir()` して全ファイルに
  `is_file()/is_dir()` (2 stat)。1 事件 (6 サブフォルダ × 数百ファイル) で **数千回の
  metadata 呼び出し**が X:(Dropbox) のフィルタドライバを直列通過し、累積ブロックでハング
  していた。「stat 単発は速い」は正しいが「stat の山」は遅い。
- **決定 (Phase 2①)**: `folder_scanner` を `os.scandir()` ベースに置換。`os.DirEntry` は
  ディレクトリ列挙 (Win の FindFirstFile/FindNextFile) の時点で属性・サイズ・日時を
  取得済みでキャッシュするため、`is_dir()/is_file()/stat()` が **追加 syscall を生まない**
  (Win)。metadata 呼び出しがファイル数 × 数回 → 列挙数回に激減。
  - `_to_entry(Path)` → `_entry_from_dirent(os.DirEntry)`。`list_folder`/`scan_case_folder`
    を scandir 化。**出力 (CaseScan/FileEntry) は従来と完全同一**、`case_pane` は無改造、
    **非同期化はしない** (= 軸A「作業量を減らす」。軸B「メインスレッドから外す」非同期化
    は実機で残った場合のみ)。
  - broken symlink は `de.stat()` が OSError → 呼び出し側でスキップ (旧挙動踏襲)。
    symlink(→dir)/.lnk は左ボタン列に出さず root_files (事件ショートカット扱い、ADR-16)。
- **理由 (軸A を先に・軸B は保険)**: 非同期化 (軸B) は「固まらないが速くならない」上に
  選択追従・読込中エッジ・スレッド境界・引き継ぎコストのデメリットを伴う。scandir 化
  (軸A) は**走査自体を速く**し、core 内完結・出力同一・テスト維持で**実質デメリット無し**。
  まず軸Aで原因を小さくし、実機で残った重いフォルダだけ軸B (差分更新/部分非同期) を
  足す段構えが最小リスク、とユーザー合意 (2026-06-01 の設計討議)。
- **テスト**: `tests/test_folder_scanner.py` 10 件新規 (これまで folder_scanner はテスト
  未整備だった。symlink / .lnk / broken-link / 並び順 / Alt 割当 / 件数バッジ)。全 122 件中
  Win venv は symlink 2 件 skip で 120 passed/2 skipped、Linux python3 では 10/10 緑。
- **残作業 (Phase 2②)**: ①で実機の重いフォルダがまだ固まる場合のみ。①で全走査が安く
  なれば操作後 refresh の毎回全走査 (= ground truth) の単純さを保てる。残るなら
  (a) 操作後 refresh の差分更新 (走査ゼロ化、delta 計算の正しさ + 二重管理が新リスク)、
  (b) コールド初回の部分非同期 (preview と同じ seq-guard、境界はデータ取得のみに限定)。
  ユーザー観測「いつも固まるフォルダは決まっている」→ 全体非同期でなく重いフォルダだけ
  別処理に寄せる。

---

### ADR-31: 文字描画モードを 3 段階 (ガタガタ/中間/なめらか) 手動切替にする (2026-06-01)
- **経緯**: ユーザーから「解像度の違うモニタで見え方の好みを手動で切り替えたい」要望。
  1080p ではビットマップのドット感 (ガタガタ) が似合うが、4K の OS スケーリング
  (200% 等) では同じガタガタでも 1080p@100% とは見え方が違い、滑らかな方が好ましい。
  サイズが小さい・滲むといった「問題」ではなく **純粋に見た目の好み**の話。
- **前提**: アプリは MS Gothic 12pt の埋め込みビットマップ (`PreferBitmap | NoAntialias`)
  を全 widget に強制 (ADR-17)。ビットマップフォントは解像度に追従して滑らかに拡縮
  できない構造的副作用がある。フォント適用は全箇所が `_font_strategy.apply_bitmap_
  font_strategy` を通る (MainWindow + 全ダイアログ + tooltip)。
- **決定**: **同じフォント・同じ pt のまま `QFont.StyleStrategy` だけを 3 段階で切替**。
  サイズ/行高/レイアウトは一切変えない (前に検討した「文字サイズ変更」は密度レイアウト
  が 12pt 前提で連動改修が要りコスト大だったため、見た目だけのこの方式を採用)。
  - ガタガタ = `PreferBitmap | NoAntialias` (既定。レトロのドット感)
  - 中間   = `PreferOutline | NoAntialias` (アウトライン字形だが AA 無し)
  - なめらか = `PreferOutline | PreferAntialias` (アウトライン + AA)
  - **表示メニュー →「文字の描画」** に排他 3 択 (`QActionGroup`)。選択で全 top-level
    widget + tooltip に即時再適用 (`reapply_font_render_mode`、再起動不要)。kfile.db
    `font_render_mode` に永続、起動時 `MainWindow._apply_saved_font_mode` で復元 (db
    初期化直後に global を set → 以降の widget 構築 + main.py の最終 apply に反映)。
- **理由 / 方針**: **既定はガタガタ (レトロ路線は無傷)**、中間/なめらかは自分のハード
  都合の opt-in なので CLAUDE.md「レトロ UI を曲げない」に抵触しない。フリーズ修正
  とは独立 (別ファイル・別経路)。
- **テスト**: `tests/test_font_strategy.py` 6 件 (3 モードが別戦略 / 各フラグ / set-get
  往復 / 不正値フォールバック)。GUI 適用はヘッドレス smoke で確認 (切替・永続・復元・
  不正値)。全 126 passed / 2 skipped。
- **未確定 (実機で要調整の可能性)**: 「中間/なめらか」の実際の見え方は MS Gothic の
  字形依存。実機の 1080p/4K で目視し、「中間がガタガタと差がない」「なめらかが滲み
  すぎ」等あれば `_STRATEGIES` のフラグ (`PreferOutline`/`ForceOutline`/`PreferAntialias`
  /`PreferQuality` 等) を差し替えて微調整する。`_font_strategy._STRATEGIES` の 1 箇所のみ。

### ADR-32: Frameless ウインドウのリサイズは透明グリップ overlay + startSystemResize で全辺対応 (2026-06-04)
- **経緯**: リサイズが右下角 (`QSizeGrip` をステータスバーに 1 個) でしか掴めず使いにくい、
  と β 試用フィードバック。Frameless ウインドウ (自作タイトルバー、ADR は無いが M1 から) は
  OS の枠が無いのでリサイズは自前実装が要る。
- **決定**: ウインドウ縁に**透明なグリップ widget を重ねる** (`src/ui/resize_grips.py`)。
  各グリップは専用カーソル (↔/↕/⤢/⤡) を持ち、左ドラッグで `windowHandle().
  startSystemResize(edge)` を呼ぶ (title_bar の `startSystemMove` と同じ native 流儀。
  Win/Wayland 両対応)。native 不可環境はフレームジオメトリ直接操作にフォールバック。
  - 左/右/下の辺 + 左下/右下の隅 = overlay グリップ (MainWindow の子、resizeEvent で追従)。
  - 上辺 + 左上隅 = `title_bar.py` が処理 (上端 6px 帯 = リサイズ、それ以外 = 移動)。
  - ⚠ **この上辺/隅の分担は ADR-50 (2026-12-18) で廃止**。現在は四辺四隅すべて overlay グリップ。
  - **右上隅だけ非対応**: × ボタンがあるため overlay を被せない。右辺 + 上辺で代替
    (多くの実アプリと同じ妥協)。
- **なぜ overlay 方式か**: 中央に QSplitter + 多数の子 widget があり、MainWindow 自身の
  mouseMove でエッジ検出しようとすると子に食われる。各縁を専有する透明 widget なら
  カーソルと press を確実に受けられる。最大化中はグリップを隠す (リサイズ不可)。
- **副次**: 最小ウインドウサイズ 700×460 を設定 (3 ペインが潰れない下限)。

### ADR-33: ウインドウ外枠は最前面オーバーレイ widget で描く (QMainWindow QSS 枠は使わない) (2026-06-04)
- **経緯**: Frameless なので外枠が無く、特にプレビュー有画面で右端の境界が背景に溶けて
  見えない、と β フィードバック。
- **試したが不可**: QSS で `QMainWindow { border: ... }` を付けても窓の縁に描画されない
  (QMainWindow は中央 widget / dock が枠領域を覆う既知の制約。pixmap grab で確認済)。
- **決定**: ウインドウ全体を覆う透明オーバーレイ widget (`_WindowFrame`) を最前面に置き、
  `paintEvent` で Win95/98 風の **2 段 4 色 raised 外枠**だけを描く。中身は透過、
  `WA_TransparentForMouseEvents` でマウスも素通り = リサイズグリップや操作を一切妨げない。
  `ResizeGrips.reposition` でグリップと一緒に縁へ追従し、最大化中も枠は表示維持。
- **色 (2026-06-04 polish、commit `00f159a`)**: 初版は片側 1 色 (上/左 #FFFFFF・下/右 #404040) の
  2px ベタ塗りで「Win95 と違う感じ」とフィードバック。本物の窓枠は「外側 1px + 内側 1px」の
  2 段ベベルなので、古典 3D システムカラーで作り直した: **上/左 = 外側 #DFDFDF (3DLIGHT) →
  内側 #FFFFFF (白)、下/右 = 外側 #000000 (3DDKSHADOW) → 内側 #808080 (影灰)**。明 (上左) を
  先・暗 (下右) を後に塗るので右上/左下の隅は暗が勝ち、ボタンではなく「窓」に見える raised
  陰影になる。`#C0C0C0` 背景に直接この 4 色エッジを載せるのが Win95 窓枠の最小十分構成
  (灰色サイズ枠は背景と同化するので省略)。
- **High-DPI 対応**: `drawLine` は DPR=2 で端の device pixel を 1px 取りこぼすため、
  各リングを **`fillRect` で 1px 帯塗り** (論理矩形を device pixel まで正確に塗る)。pixmap grab で
  「外側 3DLIGHT→内側白 / 下右 外側黒→内側影灰 / 右上・左下隅は暗が勝つ raised 陰影」を検証済
  (`test_resize_grips.py` の bevel テストを 4 色 2 段に更新)。

### ADR-34: Inbox の既定ソートは Name 昇順 (新着が下) にする (2026-06-04)
- **経緯**: 旧既定は「更新降順 (新着が上)」(M2)。だが scan で集まるファイルは
  `yyyymmddhhmm` 形式の名前が多く、ユーザーは「名前順に並んでいて、新しいものが下に
  ある」状態を好む (時系列に下へ積み上がる感覚)。
- **決定**: `inbox_pane._populate` 末尾の**初回**既定を `sortItems(0, Ascending)` =
  **Name 昇順**に変更。`yyyymmddhhmm` なら名前順 = 時系列順で新しいファイルほど下に並ぶ。
  `_sort_initialized` フラグで初回のみ適用するので、**ユーザーがヘッダーを手動クリックして
  別順にした場合はそれを保持** (KB/MB 切替や auto refresh で既定に戻さない) — この
  「初回だけ既定・以降は手動尊重」の枠組み自体は従来どおり。

### ADR-35: 正常終了を error.log に記録しない + IPC 受信をメインスレッドでブロックしない (M5f Phase 3) (2026-06-04)
- **経緯**: ADR-29 で予告した「Phase 3 (任意の掃除)」を、β.2 が Win で焼ける間に Linux 本機で
  前倒し。① `main.py` の `except BaseException` が**正常終了まで** error.log に書く副次バグ、
  ② IPC primary 受信の同期ブロック の 2 点。stable 移行の前提「β 診断コードの撤去」(docs/
  VERSION-BUMPING.md) の一部でもある。
- **① 正常終了の誤記録**: `sys.exit(main())` を try 内に置いていたため、`main()` が返した
  終了コードでの `SystemExit` (正常終了 = `SystemExit:0`、secondary→primary 転送の `return 0`
  含む) まで `except BaseException` が拾い、毎回 error.log に SystemExit のトレースを記録して
  いた (実機 error.log に 4 件の `SystemExit:0` 痕跡を確認)。"困ったら error.log を見る" 運用が
  ノイズで機能しなくなる。**決定**: `sys.exit()` を try の外へ出し、`main()` 実行中に実際に
  送出された致命例外だけを記録する。
- **② IPC 同期ブロック**: `IpcServer._on_new_connection` が `waitForReadyRead(500)` +
  `waitForDisconnected(200)` でメインスレッドを最大 0.7 秒/接続ブロックしており、K-SystemZ
  から「フォルダを開く」を連打されると累積。**決定**: `readyRead`/`disconnected` シグナルで
  受け取る非同期方式に変更し、相手が切断しないまま放置/crash した場合だけ 1 秒タイマーで
  打ち切る。newConnection 処理時に既に切断済みのケースも明示回収。parse は `_parse_paths` に
  抽出。secondary 側 (`try_send_to_primary`) は送信後すぐ exit する ephemeral プロセスなので
  同期のまま据置 (UI を持たない = ブロックしても無害)。
- **テスト**: `tests/test_ipc.py` 4 件新規 (これまで IPC は未テスト): `_parse_paths` / primary
  不在時 False / ラウンドトリップ (日本語パス) / 空送信でも callback 発火。全 138 passed。実
  プロセス間でも secondary exit 0 + error.log の SystemExit 不増を確認。
- **β.2 との関係**: 本 ADR の修正は `v0.1.0-beta.2` (commit `62c09c1`) **より後**の commit
  `6d5feb1` = β.2 には未同梱。Win での効果確認は β.3 を切ってから。
- **後日談 (2026-06-05)**: ADR-36 の updater 作り直しで β.5 を切った際に実機反映され、
  error.log の `SystemExit:0` ノイズが止まったことを確認。IPC 非同期受信も β.5→β.6 の
  自動更新 (= 別プロセスからのパス送信) が成功した = 実プロセス間で正常動作と確認。

### ADR-36: 自動アップデートの適用は cmd バッチでなく PowerShell + CREATE_NO_WINDOW で行う (2026-06-05)
- **経緯**: 案② (M5e/M6c) の「DL → 再起動 → 旧フォルダ退避 + 新版展開 + 再起動」適用部が
  実機で 2 段階に壊れていた。β.5→β.6 の実機更新成功で根治を確認するまでの記録。
- **第1段 (β.1/β.2 同梱バッチの「無反応」)**: `write_updater_batch` が生成する cmd バッチに
  3 欠陥 — ① cmd の CWD が install_dir のままで install_dir 自身を `ren` できず失敗 (Explorer/
  K-SystemZ 起動の k-file.exe の CWD が install_dir)、② `timeout` がコンソールなしで無効、
  ③ 失敗を `>nul`/`exit /b 0` で握り潰し「無反応」に見える。実機調査: install 無傷・`.old` 無し・
  error.log は SystemExit:0 (= 旧 β.1) のみ。
- **第2段 (β.3/β.4 "修正版" バッチの「ハング」)**: 第1段を `cd /d %TEMP%` + `ping` 待機 +
  ログ + ロールバックで直したが、今度は**再起動後にハング**。原因は **`DETACHED_PROCESS`
  (コンソールなし) で起動した cmd の `tasklist | findstr` パイプがデッドロック** (子プロセスが
  入れ子で残って親をブロック)。`ping`/`timeout` 等コンソール依存コマンドも console=False の
  windowed exe からは不安定。
- **実機対照実験で確定**: ① cmd + DETACHED = `tasklist|findstr` でハング、② PowerShell +
  DETACHED = 起動すらしない (ログ無し)、③ **PowerShell + `CREATE_NO_WINDOW` (隠しコンソール)
  = 完走** (`Get-Process`/`Expand-Archive`/`Start-Process` がコンソール非依存で動く)。
- **決定**: `write_updater_batch` → **`write_updater_script` (PowerShell)** に作り直す。
  `Get-Process` で k-file 終了を最大 30 秒ポーリング → `Rename-Item` で install_dir を `.old` に
  退避 → `Expand-Archive` で zip 展開 → `Start-Process` で新版起動 → `.old` 削除。**rename 失敗
  時は旧版を起動し直し、展開失敗時は `.old` を元名に戻すロールバック**、各ステップを
  `updater.log` に記録、は踏襲。`tasklist`/`findstr`/`ping`/`timeout`/パイプは一切使わない。
  PS パスは単一引用符 (`''` エスケープ)・UTF-8 BOM 付きで書き出し (PS 5.1 が非 ASCII を読む)。
  `update_banner` は `powershell.exe -File` + `CREATE_NO_WINDOW` で起動 (窓を出さず確実に動く)。
- **検証**: 本機 (Win) でダミー install + zip を使った実プロセス エンドツーエンド検証 →
  `updater start → wait done → update applied OK → updater end` で約 1 秒完走、フォルダ完全入替を
  確認。その後 **β.5 を手動インストール → β.6 を公開 → β.5 起動 → 通知 → 更新 → 再起動 →
  「K-FILE について」が `0.1.0-beta.6` 表示** = 案②が初めて実機で全工程成功 (commit `aa732dc`)。
- **重要な含意**: updater は**動いている版**が生成するので、壊れた β.1〜β.4 は自己修復不可。
  fix 入りビルド (β.5) を一度だけ手動で入れる必要があった。以降の自動更新は正常。

### ADR-37: 更新通知バナーをステータスバー (16px) に収める (2026-06-05)
- **経緯**: 自動アップデート通知バナー (`UpdateBanner`、status bar に `addPermanentWidget`) が
  「インフォメーションバーから見切れている」とユーザー報告。原因は QSS で `QStatusBar` が
  `min/max-height: 16px` 固定なのに、バナー内の汎用 `QPushButton` が `min/max-height: 22px` で、
  16px のバーに入りきらず縦に見切れていた (更新ボタンは押せたが上下が切れて見えた)。
- **決定**: `#updateBannerBtn` / `#updateBannerLabel` を低背・薄パディング (ボタン 14px 高・
  `min-width:0`・`padding:0 6px`・9pt) に QSS で上書きし、`UpdateBanner` 自体を `setFixedHeight(16)`。
  オフスクリーン pixmap grab で 16px バー内にボタン・文字が収まることを目視検証。β.7 で反映。

### ADR-38: 更新列の出し入れは両ペイン共通基準で判定する (F4 半幅の Name 幅食い違い根治) (2026-06-05)
- **症状**: F4 でウインドウ幅を半分にすると、INBOX と参照フォルダで Name (ファイル名) 列幅が
  大きく食い違うことがある。「参照フォルダにファイル/ディレクトリが多いと出やすい・条件不明」と
  ユーザー報告。Win で目立つが Linux でも幅 831〜835px で再現した。
- **原因**: 両ペインの `_apply_responsive_columns` が *それぞれ自前の* `table.viewport().width()` で
  「更新列を出すか隠すか (`残り = viewport - 270 < 30` なら隠す)」を独立判定していた。左カラム/枠/
  スクロールバーの誤差で両 viewport は常に 2〜3px ずれており、その差が 30px 閾値をまたぐ幅では
  *片方だけ* 更新列が消え、Name 列が ~37px ずれる。F4 は幅を半分にするので、元幅次第で半幅が
  ちょうどこの「閾値バンド」に着地する。Win では参照フォルダのファイル数でスクロールバーの
  有効/無効が変わり viewport が更に数 px ずれてバンドが広がる/ずれる = 「多いと頻発・条件不明」。
- **決定**: 判定を両ペインで *必ず一致* させる。MainWindow `_sync_responsive_columns` が両テーブルの
  実 viewport の小さい方を共通基準にして `inbox_pane/case_pane.set_shared_name_width(w)` へ配り、
  各ペインはその共通幅で 30px 閾値を判定する (None なら自前 viewport にフォールバック = 単体/テスト用)。
  `_apply_pane_layout` 後の `singleShot(0)` で geometry 確定後に同期。掃引 700〜1700px で
  更新列の不一致ゼロ・Name 残差 ≤3px を確認 (`tests/test_pane_layout.py`)。残る 2〜3px は左カラム/枠の
  固定誤差ぶんでサブ文字幅 = 体感無視できる範囲 (大ズレの 37px は消えた)。

### ADR-39: プレビュー上部の情報行は幅を主張させない (横 SizePolicy=Ignored + 右省略) (2026-06-05)
- **症状**: プレビュー表示中 (3 カラム)、たまに INBOX *だけ* が極端に狭くなる。発生はファイル次第で
  「条件不明」とユーザー報告。
- **原因**: プレビュー上部の情報行 QLabel (`previewInfo`、`名前 / サイズ / 日付 / ページ数` を 1 行表示) が
  折返し無しのため、Qt 上で `minimumSizeHint().width() = 全文の幅` になる。長いファイル名を選ぶと
  それだけでプレビューペインの最小幅が 316px → 993px に膨張 (実測)。splitter は
  `setChildrenCollapsible(False)` でペインを潰せないため、膨らんだ最小幅を確保しようと preview を
  広げ、左端の INBOX から幅を奪う。選択ファイルの名前長次第なので「たまに」だった。
- **決定**: 情報行ラベルが「自分の幅」を主張しないよう横 `QSizePolicy.Policy.Ignored` にし、表示は
  `QFontMetrics.elidedText(ElideRight)` で現在幅に右省略する (resizeEvent で再省略、フル文字列は
  `_info_full` に保持、フルパスは従来どおり tooltip)。プレビュー最小幅が 993→70px に低下し、
  3 カラム 1400px で長い名前でも inbox=300 と意図比率に復帰することを確認 (`tests/test_pane_layout.py`)。

### ADR-40: 更新通知バナーの見切れは「font 明示 9pt + バー高さ 20px」で根治する (ADR-37 の完了) (2026-06-05)
- **症状**: 右下インフォメーションバーの更新通知 (`UpdateBanner`) が、文字もボタンも常に縦に見切れる。
  ADR-37 (β.7) で QSS に `font-size:9pt` を入れたが Win で直っていなかった。
- **原因 (2 層)**:
  1. **font が 12pt に焼き直される**: 起動時 `apply_bitmap_font_strategy` が全 widget を walk して
     `w.font()` を `setFont` し直す。QSS の `font-size` は `w.font()` に反映されない (描画段のみ) ため、
     バナーは継承した 12pt を「明示フォント」として焼き直され、QSS の 9pt を上書きしていた。
  2. **バー高さ不足**: 9pt の字 (Win の MS Gothic で ~13-16px) + Win95 のベベル枠 1px*2 は、
     16px のステータスバー / 14px のバナーボタンに物理的に入りきらない。
- **決定**:
  1. `UpdateBanner.__init__` で label / 更新 / × の各 widget の font を 9pt に**明示設定**。walk は
     `point_size=None` で既存サイズを保つため 9pt が維持される (β.9)。
  2. `QStatusBar` を 16→**20px**、`#updateBannerBtn` を 14→**18px** (内寸 16px)、`UpdateBanner` を
     `setFixedHeight(20)` に拡張 (β.10)。オフスクリーン grab で更新/× ボタンの枠と文字が縦に切れず
     収まることを確認。
- **積み残し/注意**: 自己更新 UI の宿命で、直ったバナー自体を Win で見るには β.10 稼働中にさらに
  新版が要る (バナーは走っている版が描く)。バー高さの 20px 化は β.10 起動時点で即確認可。

### CI にテスト実行ゲートを追加 (2026-06-05、commit `9f45d6e`)
- それまで CI (`build.yml`) は Windows で .exe をビルドするだけで **144 件のテストを実行して
  いなかった** = 壊れたコミットがそのまま .exe 化され、自動更新で全端末に配布され得る穴。
- `test` ジョブ (ubuntu-latest / `QT_QPA_PLATFORM=offscreen` で pytest) を新設し、`build` を
  `needs: test` に。**テストが緑の時だけ Windows ビルド/Release に進む**。タグ (リリース) でも
  test→build 順なので、テストが落ちる版は自動的に配布されない。
- PySide6 (pip 版) は libEGL/libGL を同梱しないため `libegl1 libgl1 libxkbcommon0 libdbus-1-3`
  を apt install。CI 実機で `144 passed in ~8s`、build も成功を確認。ADR には未昇格 (設計判断
  というよりプロセス改善のため、§8 冒頭に課題と並べて記録)。
- **2026-06-08 追記 (終了時 segfault のゲート発火)**: `test_clipboard_ops.py` 追加後、CI の test
  ジョブが「151 passed」直後に **Segmentation fault (exit 139)** で落ちた。原因はテストが
  グローバル `QApplication.clipboard()` に `QMimeData` を載せ、Linux/offscreen の Qt が
  インタプリタ終了時 (静的デストラクタ) のクリップボード破棄で segfault するため。既存スイートは
  クリップボードを一切触っていなかったので顕在化していなかった。対処は ADR-41 末尾 (mime レベル
  テスト) 参照。**教訓: offscreen の自動テストでグローバルクリップボードを触らない**。テストゲートが
  この穴を実際に止めた = ゲート導入の有効性が確認できた事例。

### ADR-41: ファイルのコピー/切り取り/貼り付けは OS クリップボード (CF_HDROP) で行う (2026-06-08)
- **背景**: Inbox / 参照フォルダで Explorer 流のコピペが欲しい (案件文脈で Explorer を開かずに
  済ませる方針 §1 の延長)。ユーザーは「k-file ⇄ Explorer の双方向」を希望。
- **決定**: `src/ui/clipboard_ops.py` を新設。Windows シェルと同じクリップボード形式で載せる:
  - ファイル実体は `text/uri-list` (= Win では CF_HDROP) に URL として載せる (Qt が相互変換するため
    Explorer ⇄ k-file 双方向でコピペが効く)。
  - コピー/切り取りの別は Windows 独自の `Preferred DropEffect` 形式 (4 byte DWORD: COPY=1 / MOVE=2)
    で伝える。これを書けば Explorer の Ctrl+V がコピー/移動を正しく選び、読めば Explorer 側が
    Ctrl+C/Ctrl+X どちらをしたか分かる。
  - 操作: `Ctrl+C / Ctrl+X / Ctrl+V` (`QKeySequence.StandardKey`、両ペインの table に
    `WidgetWithChildrenShortcut` で結線) + 右クリック「コピー / 切り取り / 貼り付け」。余白の
    右クリックでも「貼り付け」を出す。既存の「フルパスをコピー」(テキスト) はそのまま別物で残置。
  - 貼り付け先: 参照フォルダ = `case_pane.current_dir()` (表示中フォルダ)、Inbox = 選択フィルタタブの
    ソースフォルダ (「全て」タブで複数ソース時は選択行の出所、無ければ無効)。
  - 実コピー/移動は MainWindow `_on_paste` に集約 (パネルは `pasteRequested(str)` を emit)。
    コピー=`file_ops.copy` / 切り取り=`file_ops.move`、衝突は自動連番、`drop_history` 記録で
    `Ctrl+Z`/F12 から Undo 可 (undo_ops は既に copy/move 対応)。切り取り→貼り付けは一度きり
    (成功後にクリップボードを空に = Explorer と同じ)。同一フォルダへの切り取り貼り付けは no-op。
  - **テストは mime レベル**: グローバルクリップボードを触ると offscreen Qt が終了時 segfault する
    (上記 CI 追記) ため、`build_file_mime` / `parse_file_mime` を純粋関数に切り出し、ローカル
    `QMimeData` を直接往復させて検証 (`test_clipboard_ops.py` 8 件)。実クリップボードと Explorer
    相互運用は Win 実機で確認済 (2026-06-08、ユーザー確認)。

### ADR-42: 更新通知バナー見切れの真因は「バー実高 ≥ バナー高 + QStatusBar の上寄せ offset」(ADR-40 の幾何を訂正) (2026-06-08)
- **発覚**: ADR-40 (β.10) で「バー 20px + バナー 20px + ボタン 18px」にしたが、**offscreen 実測で
  まだ下端が +2px はみ出していた** (= β.10 をビルドしてもバナーは見切れたまま)。β.4〜β.10 で
  毎回バナー/ボタン/font を弄っても再発し続けた真因はここ。
- **真因**: `QStatusBar` は `addPermanentWidget` した子を内部レイアウトで**上端から y≈3px に上寄せ
  固定**で置く (中央揃えではない)。`UpdateBanner` は `setFixedHeight` の固定高さ widget なので、
  見切れない条件は次の不等式:
  ```
  バー実高 (= QSS height + border 1px) ≥ バナー高 + 3px(offset) + slack
  ```
  β.10 はバナーとバーを共に 20px に揃えたため offset 分が相殺されず、バナー下端 (y3+20=23) が
  実バー 21px を 2px 超過していた。**「バナーを縮める対症療法」ではなく「バー側に余白を持たせる」**
  のが根治。
- **決定**: バナーを 16px に戻し、ボタンを内寸 14px(+枠2px=16px)、バーは 20px (実 21px) を維持。
  banner 16 @ y3 → 下端 19 ≤ 21 で **overflow −2px** (offscreen 実測 + grab で枠が上下とも欠けない
  ことを確認)。β.10 が正しく入れた「font を 9pt に明示固定」(ADR-40 の原因①対策) はそのまま維持。
  `win95.qss` の `QStatusBar` にこの不変条件をコメントで明記し再発防止 (バナー高を変えるなら
  必ず不等式を満たすこと)。
- **教訓**: ステータスバー常駐 widget の縦見切れは、widget 自身の高さではなく「コンテナの実高 −
  コンテナ内部 offset」で決まる。固定高さ widget では font metrics は無関係 (高さは確定値)。

### ADR-43: 更新 zip の整合性は SHA256 サイドカー照合で担保 (本命脅威には弱い保険、2026-06-21)
- **背景**: 自動アップデート経路は唯一の遠隔攻撃面 (乗っ取られると依頼者ファイルを持つ PC で任意
  コード実行になり得る)。多層防御の一枚として更新 zip の完全性検証を入れる。
- **決定**: CI が zip の SHA256 を `k-file-windows.zip.sha256` (sha256sum 形式) として出力し Release に
  添付。アプリは DL 後・展開前に `update_banner._verify_checksum` でサイドカーを取得し
  `updater.sha256_of_file` / `parse_sha256_text` で照合。**不一致 = fail-closed で適用中止 + zip 削除**。
  サイドカー無し (旧 Release) / 取得失敗時は保険なしで続行 (主たる信頼は GitHub 2FA + TLS)。
- **限界 (正直な評価)**: ハッシュを Release に載せる方式は「GitHub アカウント乗っ取りで悪意ある版を
  公開」という本命脅威には**効かない** (攻撃者が zip と hash の両方を書けるため)。通信経路の改ざんは
  既に TLS が守る。よって本 ADR は実質**通信破損への保険**であり、本命の守りは **2FA (済) + 将来の
  コード署名**。SHA256 を「セキュリティ対策」と過信しないこと。
- テスト: `test_updater.py` に pick_sha256_asset / sha256_of_file / parse_sha256_text 系 11 件追加。

### ADR-44: インストーラはユーザー領域 (%LOCALAPPDATA%) に入れ、既存 zip 上書き型 自動更新と両立させる (2026-06-21)
- **背景**: β まで「zip を手動展開」配布だった。正式版に向けインストーラ (スタートメニュー +
  アンインストーラ) を用意したいが、自動アップデート機構 (案②) と整合させる必要がある。
- **決定**: Inno Setup (`installer/k-file.iss`) で `PrivilegesRequired=lowest` +
  `DefaultDirName={localappdata}\Programs\k-file` = **管理者権限なしのユーザー領域インストール**。
  - install_dir がユーザー書き込み可になる → **既存の zip 上書き型 updater がそのまま動く** (Program
    Files だと管理者権限が要り updater を作り直す羽目になる)。= 初回はインストーラ・更新は従来の案②、
    で二重実装を回避。
  - 配布は zip と setup.exe を**両方** Release に置く (zip = 自動更新 + 手動派、setup.exe = 初回導入)。
  - CI は choco で Inno を入れ ISCC でビルド。VERSION は `src/__version__.py` から**行頭アンカー**で抽出
    (docstring の例行を誤検出しないため)。`WizardStyle=classic` でレトロ寄り。
- **割り切り**: コード署名は当面見送り → 未署名インストーラは SmartScreen 警告が強めに出る (ADR-43 と
  併せ、署名が将来の最優先残課題)。差分/silent インストーラ更新 (案③系) も当面保留。
- **実機確認 (2026-06-21)**: setup.exe でインストール → スタートメニュー/デスクトップ起動 → β.11→β.12
  自動更新まで一巡 OK。なお同一 PC に旧 (手動展開) と新 (インストーラ) が併存し得るが、kfile.db は
  `%APPDATA%\k-file` 共有なのでデータは一元。旧フォルダは削除推奨 (自動更新は起動した版だけが上がる)。

### ADR-45: High-DPI はまず PassThrough で OS 倍率追従 (固定px + ビットマップ font 前提の暫定、2026-06-21)
- **背景**: UI はビットマップ font + 固定 px 前提のため、125%/150% の拡大設定でレイアウト崩れ /
  にじみの懸念があった (それまで未検証)。
- **決定**: `main.py` で QApplication 生成前に `setHighDpiScaleFactorRoundingPolicy(PassThrough)` を設定。
  **100% 表示では scale=1.0 で無影響** (= 通常運用に副作用なし)、125/150% では OS 倍率にそのまま追従。
  Win 実機 125/150% で表示崩れが無いことをユーザー確認済 (2026-06-21)。
- **注意**: 抜本対応 (px の論理単位化 / スケーラブル素材化) は将来課題。崩れが報告されたら `Round` 等へ
  切替えて再評価する。

### ADR-46: 表示倍率 (UI scale) は `QT_SCALE_FACTOR` の一律スケール + 再起動反映で実装 (2026-07-01)
- **背景**: ユーザー要望「ウインドウを含め、文字などの表示をパーセンテージで拡大縮小したい」。UI は
  MS ゴシック埋め込みビットマップ 12pt + 全体が固定 px で、バナー/バー offset (ADR-42) 等の緻密な px
  不変条件を持つ。ここで「文字だけ拡大」すると固定 px の行に収まらず崩れる。
- **決定**: Qt の `QT_SCALE_FACTOR` を **QApplication 生成前に** 環境変数で設定し、デバイスピクセル段で
  ウインドウ・文字・全 widget を同じ比率でスケールする。QSS も固定 px も一切書き換えないため、全要素が
  同率で拡大し px 不変条件は比率のまま保たれる (ADR-42 の幾何も崩れない)。既存の High-DPI PassThrough
  (ADR-45) と整合し、OS 倍率に **掛け算** で上乗せされる (例: OS 150% × アプリ 125% = 1.875 倍)。
  - 純ロジックは `src/core/ui_scale.py` (Qt 非依存): `SCALE_STEPS`=75/100/125/150/175/200、
    `clamp_scale`/`parse_scale`/`scale_factor_str`/`step_up`/`step_down`。設定キーは kfile.db の
    `ui_scale_percent`。
  - `main._apply_ui_scale` が起動時に倍率を読んで `os.environ["QT_SCALE_FACTOR"]` へ反映。**100% では
    env を触らない** = 通常運用 (OS 倍率のみ) に一切副作用なし。
  - UI は「表示 → 表示倍率」ラジオ + 拡大 Ctrl++ / 縮小 Ctrl+- / 標準 Ctrl+0。
- **反映は再起動**: `QT_SCALE_FACTOR` は Qt が起動時に一度だけ読むため、runtime での変更不可。倍率変更時は
  確認ダイアログ → 承認で **自動再起動** (`updater.write_relaunch_script` = 更新の relaunch を流用、zip
  展開なしの「旧プロセス消滅待ち→起動」PowerShell)。単一インスタンス IPC (ADR-20) のロック解放を待って
  から起動するので競合しない。closeEvent がタブ/ウインドウサイズを保存 → 新版が復元。配布 .exe のみ自動
  再起動 (開発実行は次回起動で反映)。高倍率で復元サイズが画面をはみ出さないよう availableGeometry で
  クランプ (論理 px 同士なので倍率非依存で比較可)。
- **却下した代替案**: ①QSS を倍率で再生成 + Python 側固定 px を全て scaled() 経由に = 触る箇所が膨大で
  ADR-42 の緻密な px 不変条件を壊すリスク大 (まさにユーザーが最優先で嫌う「業務凍結級の崩れ」)。
  ②font のみ拡大 = 固定 px の行に文字が収まらず崩れる。QT_SCALE_FACTOR 方式はこれらを回避しつつ
  「ウインドウを含め一律」の要件を最小改変で満たす。
- **トレードオフ / 注意**: ビットマップ字形は 100% で最もシャープ。非 100% では埋め込みビットマップの
  無い実 px サイズになりアウトライン (中間/なめらか) 寄りに滲む — ADR-45 で既に許容済の挙動。字形の
  好みは「表示 → 文字の描画」で調整可。125〜200% のレイアウト崩れは Win 実機で要確認 (残タスク §8)。

### ADR-47: ファイル名は「読んだ直後に NFC 正規化」してから日本語リテラルと照合する (2026-07-15)

- **背景**: Mac 実機で「事件タブに文字が出ず、どの事件を開いているか分からない」。フォント/描画の
  問題に見えるが、実際は **タブに入れる文字列そのものが空** だった。`_parse_case` はフォルダ名
  `R08020011文書フォルダ(田中太郎)売買` から目印 `"文書フォルダ"` を探して依頼者名・事件名を切り出す
  が、**macOS の readdir は日本語名を NFD (濁点分解: 「ダ」= 「タ」U+30BF + 濁点 U+3099) で返しうる**。
  ソース中のリテラルは NFC なので `in` 判定が外れ、解析が丸ごと失敗 → `code` = フォルダ名全体 /
  表示名 = 空 → 空タブ。**症状の決定打はパスバー**: NFC 環境なら「R08020011  田中太郎 売買 › …」、
  NFD 失敗時は「R08020011文書フォルダ(田中太郎)売買 › …」とフォルダ名が丸ごと出る。
- **決定**: **ファイルシステム由来の名前は、読んだ直後に `unicodedata.normalize("NFC", …)` してから
  扱う**。Win/Linux は元々 NFC なので正規化は無害 (no-op)。適用箇所: `_parse_case` (タブラベル) /
  `case_repo.resolve_folder` (readdir 名の前方一致。現 case_code は ASCII なので今は無事だが、かなを
  含む命名になると Mac だけ事件を開けなくなる同じ罠)。
- **併せて入れた防御**: `_tab_label(code, name)` = 表示名が空なら code を出す。命名規則に当てはまらない
  フォルダ (スペースも「文書フォルダ」も無い名前) では **Windows でも空タブになり得た** 潜在バグを封鎖。
  「解析が失敗しても文字のないタブにはしない」を構造で保証する。
- **教訓**: パスは OS が正規化差を吸収して開けてしまう (APFS は正規化非依存で lookup できる) ため、
  **「開ける = 文字列として一致する」ではない**。ファイル名を *パースする / 文字列比較する* 箇所だけが
  壊れ、しかも Mac でしか出ない。日本語リテラルとファイル名を突き合わせるコードを増やすときは NFC 必須。

### ADR-48: Mac の自動アップデートは「.app まるごと差し替え」を sh + ditto で行う (2026-07-15)

- **背景**: Mac は自動更新が無く、新版のたびにブラウザ DL → 展開 → 差し替え → `xattr -cr` が必要だった。
  ユーザー要望「せめてアプリ内でボタン一つで更新したい」。Win 版 updater は PowerShell +
  「フォルダ (dist/k-file/) を展開して上書き」前提で、Mac にはそのまま使えない。
- **決定**: **フロー (起動時チェック → バナー → [更新...] → DL → SHA256 照合 → 再起動して適用) は
  Win と完全に同一にし、実行系だけ差し替える**。`write_mac_updater_script` が sh を生成:
  ①`kill -0 $PID` で k-file の終了待ち ②`ditto -x -k` で zip 展開 ③旧 `.app` を `.old` へ退避 →
  新 `.app` を設置 ④`open` で起動 → `.old` 削除。失敗時は **ロールバックして旧版を `open`** (更新に
  失敗してアプリが消えた状態を作らない)。経緯は `~/.config/k-file/updates/updater.log`。
- **`ditto` 必須**: CI も `ditto -c -k` で固めている。Python の zipfile や `unzip` では .app 内の実行
  権限・symlink・拡張属性が落ち、**展開した .app が起動しなくなる**。展開側も `ditto` で対称にする。
- **Gatekeeper は問題にならない**: 検疫マーク `com.apple.quarantine` は「ブラウザ等が DL したファイル」に
  付く印であり、**アプリ自身が DL したファイルには付かない**。よって手動更新で必須だった `xattr -cr` は
  自動更新では不要 (スクリプト側でも念のため `xattr -dr` する)。署名・公証 (年 99 ドル) は自分専用の
  間は引き続き不要。
- **asset の取り違え防止**: Release には `k-file-windows.zip` と `k-file-macos.zip` が両方載る。
  `platform_asset_name()` で OS ごとに選び、`pick_zip_asset` / `pick_sha256_asset` の fallback からは
  **他 OS 向け asset を構造的に除外** (Mac に Windows 版を入れる / 他 OS のハッシュを掴んで
  fail-closed で更新が止まる、を防ぐ)。CI の mac ジョブに `k-file-macos.zip.sha256` を追加。
- **置き場所の制約**: `.app` の親が書き込み不可 (`/Applications` = root 所有) だと差し替えできない。
  k-file を終了する **前に** `os.access(W_OK)` で確認して警告する (終了後に黙って失敗させない)。
  運用は `~/Applications` に置く。
- **副産物**: 表示倍率変更後の自動再起動 (ADR-46) も Mac 版 (`write_mac_relaunch_script`) を用意。
  従来 Mac では PowerShell を起動しようとして失敗し「再起動に失敗」警告が出ていた。なお Mac の
  `open` は env を継承しないため、Win で踏んだ `QT_SCALE_FACTOR` 継承バグ (v1.1.1) は構造的に起きない。
- **Mac 実機なしでの検証方法**: 生成した sh を **Linux 上で実際に実行** して確かめる
  (`tests/test_updater_mac.py`)。`ditto` / `open` / `xattr` の偽コマンドを PATH 先頭に置き、正常系
  (差し替え + 起動 + 後始末) / 展開失敗時のロールバック / 起動中は差し替えを始めない / アポストロフィ
  入りパス を検証。Windows では /bin/sh が無いので skip (CI の test ジョブは ubuntu なので必ず走る)。

### ADR-49: PDF プレビューのスクロールバーは「縦 常時表示 / 横 常時非表示」に固定する (2026-12-10)
- **経緯**: 横長ページの PDF (PowerPoint 出力の 16:9 等) を選ぶと k-file が固まる、とユーザー報告。
  `QPdfView` を `ZoomMode.FitToWidth` + スクロールバー既定 (AsNeeded) で使っていたため、
  「縦バーの有無 → ビューポート幅 → 拡大率 → 文書の高さ → 縦バーの要否」が循環し、
  バー無しでは溢れ・バー有りでは収まる境界寸法で表示/非表示が Qt 内部で無限に切り替わって
  メインスレッドが戻らなくなる (詳細・実測値は §8 2026-12-10 セッション)。
- **決定**: `setVerticalScrollBarPolicy(ScrollBarAlwaysOn)` + `setHorizontalScrollBarPolicy(ScrollBarAlwaysOff)`。
  ビューポート幅をバーの有無から切り離して循環そのものを断つ。
- **不採用**: ①FitToWidth をやめて固定倍率にする (ペイン幅に追従しなくなり使い勝手が落ちる)
  ②リサイズを間引く / 再入ガードを入れる (循環は Qt 内部で回るので外から止めにくく、対症療法)
  ③横長だけ別扱いにする (判定の境界でまた同種の問題を作る)。
- **UI 方針との整合**: 常時表示のスクロールバーは Win95/98 の業務アプリでむしろ普通の見た目で、
  レトロ UI 方針に反しない。
- **一般則**: **「幅に合わせて拡縮する」ビューに AsNeeded のスクロールバーを組み合わせない。**
  画像プレビュー (`_ImageView`) は QLabel で全体を収める方式なのでこの問題は無い。今後
  Word/Excel プレビュー等でスクロール領域 + 幅フィットを足す時は同じ罠に注意。

### ADR-50: リサイズは四辺四隅すべて overlay グリップ + 中身を 4px 寄せた「サイズ変更枠」に載せる (2026-12-18)
- **経緯**: ADR-32 は上辺・左上隅を `TitleBar` の自前判定に任せ、右上隅は非対応としていた。
  その結果「↕ カーソルが出ているのに押すとウインドウが移動する」「右上隅で × が反応する」と
  ユーザー報告 (機構は §8 2026-12-18 セッション ①)。
- **決定**:
  1. 上辺 + 上の両隅も `ResizeGrips` の overlay グリップにする (上の隅は L 字 2 枚)。
     グリップは「固定カーソルを持ち、その場で press を受ける widget」なので、**カーソル表示と
     動作が構造的に一致する**。
  2. `QMainWindow` の contentsMargins を 4px にして中身を内側へ寄せ、その帯をグリップの土台にする
     (最大化中は 0)。グリップがタイトルバーのボタンに重ならず、右上隅も掴めるようになる。
  3. メインウインドウの `TitleBar` は `top_resize=False` で全面を移動専用にする。
- **UI 方針との整合**: 本物の Win95/98 のリサイズ可能ウインドウは 4px のサイズ変更枠
  (ベベル 2px + 面 2px) を持つ。枠の追加はレトロ UI 方針にむしろ忠実。
- **不採用**: ①枠なしで薄い帯だけ足す (× ボタンの上端・右端に帯が被り、掴める厚みも 3px 程度しか
  取れない) ②TitleBar の判定を直す (子 QLabel を mouse 透過にすればカーソル残りは消せるが、
  右上隅は解決せず、上辺だけ別機構という歪みが残る) ③Windows の `WM_NCHITTEST` を nativeEvent で
  処理 (Win 専用になり Mac / Wayland と二重実装)。
- **未対応 (意図的)**: ダイアログの `TitleBar` は `top_resize=True` のまま。ユーザー判断で据え置き。
- **一般則**: **「カーソルを出す場所」と「press を処理する場所」を別々の条件で判定しない。**
  hover は子 widget に食われると親に届かない (mouse tracking の有無にも依存) が、press は親へ
  伝播するので、親で両方を判定すると必ずどこかで食い違う。

### ADR-51: 事件タブの溢れ ◀ ▶ は QTabBar 内蔵ボタンの Paint だけ差し替える (2026-12-18)
- **経緯**: タブが溢れると見切れる、◀▶ が欲しい、とユーザー要望。実際は内蔵スクロールボタンが
  既に出ていたが、既定描画が小さく平坦で認識されていなかった。
- **決定**: 機能 (1 クリック 1 タブ送り / 溢れた時だけ表示 / 端で無効化) は Qt 標準に任せ、
  event filter (`_TabScrollButtonPainter`) で Paint のみ自前描画。幅は QSS `::scroller` で指定。
- **なぜ**: スクロール位置・有効/無効の管理は QTabBar 内部状態 (private) に依存しており、
  自前ボタンで再実装すると同期ずれの温床になる。見た目だけが問題なので見た目だけ直す。
- **注意**: `::scroller { width }` は**ボタン 2 個の合計幅**。内蔵ボタンは objectName
  `ScrollLeftButton` / `ScrollRightButton` の `QToolButton` で、QTabBar 生成時から存在する。

---

## 16. ライセンス

PySide6 は LGPL。商用配布で問題ないが、Qt 自体を改変・静的リンクする場合は注意。
本アプリの配布形態 (PyInstaller --onedir) は動的リンク相当として LGPL 上問題なし。
