# JRA_HANDOFF_JRAVAN_SOURCE_20261212 — JRA-VAN（JV-Link）を公式データの取得元にする

status: OPEN
owner_decision: 2026-12-12 上濵さん（JRA-VAN データラボ契約・追加費用なし・自宅の古いWindowsを常設取得係にする）

## 背景
- 2026-12-10 08:20 以降、JRA 公式サイトの自動取得が 403（Mac 自己ホスト・GitHub とも）。
- 代替として JRA-VAN データラボ（月額 2,090 円）を契約。追加の費用（クラウドサーバー等）はかけない方針。

## 現状（2026-12-12 23 時に確認済み）
- 取得係: 自宅 Windows 10 Pro 64bit（DESKTOP-TGPCDKA）。private evidence リポジトリの自己ホスト実行（ラベル: self-hosted, Windows, X64）。
  - 今は run.cmd を手動起動して待機中（サービス化・自動起動は未設定）。
- JV-Link 5.0.0（64bit）導入済み・利用キー設定済み（キーは PC 内のみ。GitHub secret JRAVAN_SERVICE_KEY は1個目＝失効扱いのキーで不要）。
- 試験ワークフロー: private `.github/workflows/jravan_pc_fetch.yml` + `tools/jvlink_probe.py`（件数のみ出力）。
- 結果:
  - JVOpen("RACE", option=2 今週データ): RA 72（12/12・12/13、場 06/07/09）, SE 974, JG 1012。
  - JVRTOpen 0B31（単複オッズ）: 12/13 のレースも取得可。0B11（馬体重）: 当日分のみ。0B12（速報成績）・0B15（速報レース情報）: 取得可。
- 注意:
  - 利用キーは1台に結び付く（会員に2個）。GitHub の使い捨て環境では絶対に JV-Link で認証しない（1個目はそれで失効）。
  - JVRead は size に 110000 を渡す（0 だと Python が異常終了）。ダウンロード待ちは pythoncom.PumpWaitingMessages。
  - 初回や規約改定時に「ご注意事項」の同意画面が出る。自動で押さない。Owner に押してもらう。
  - 規約: 個人の私的利用のみ。元データ（JV-Data）は private にだけ置く。公開リポジトリには段階化した値・予想結果のみ。

## やること（平日タスク）
1. 取得係の常設化: run.cmd をサービス化（管理者で config.cmd を作り直す）または自動起動。スリープ無効の確認。Owner の操作が要る部分は手順を用意して push 通知。
2. 取得ジョブ: 開催日の 日程・出馬表（RA/SE）、取消（JG/0B15）、オッズ（0B31 ほか）、馬体重（0B11）、結果（0B12/SE確定）を private に保存（生データは private のみ）。
3. 本番への接続: 既存の JRA-OFFICIAL 系ソース（日程・出馬表・オッズ・馬体重・取消・結果）の代替として JRAVAN ソース種別を追加。指数・券面の計算は変えない。FINAL にはソース種別を記録（NON_OFFICIAL_SOURCE ハンドオフと整合）。
4. 並走と切替: 最初の開催日は記録のみ（KB 経路の正式予想と並走）でパリティ確認 → 合格基準を事前登録して自動採用。
5. 403 が解けた場合も、JRA 公式サイトへの負荷を減らすため JRA-VAN を第一の取得元にする案を検討。
