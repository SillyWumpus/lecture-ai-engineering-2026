# 第8回 解答

## 演習

<!-- 終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1〜3 の判定（合格／不合格）：STEP 1 は合格、STEP 2 は不合格（出典と根拠の回のルール）、STEP 3 は合格
- STEP 2 で不合格になった原因（run の比較とトレースから分かったこと）：MLflow の画面で、STEP 1 の run と 出典の指示なし の run の 2 つを選んで比べた。条件のうち値が違うものは、instructions_sha, git_dirty, pass_rate, citation_rate, expected_lecture_rateなどで、citation_rateの値は、STEP 1 のrun の場合に1、出典の指示なし の run の場合に0だった。出典の指示なし の run のトレースを開き、search_materials の span の出力を見たところ、検索の結果に、ページ番号（"page"）が含まれていたことから、回答に出典がない原因は検索ではなく、出典の指示を消した変更であると考えられる。
- 気づき・疑問：テストは通るのに品質が落ちる変更を、ゲートで止められることが確認できた。

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：実装・発展

### 実装
- やったこと：`app/gate.py` の `check_answer` に、回答の出典「第N回・PDF p.N」のページが、すべて検索で取得したページに含まれるかを確かめるルール `cited_pages_retrieved`（表示名「出典のページ」）を足した。複数ページ（p.51, p.52）や範囲（p.51〜53）の書き方にも対応し、`tests/test_gate.py` にテストを 1 件足した。
- 結果：取得ページが (2, 52) のとき、出典が p.52 の回答は `True`、p.99 の回答は `False` になった。`--name ルールを追加` でゲートを実行し、テストは 40 件すべて合格、退行ケースは 3 件すべて合格した（合格率 1.00、出典付与率 1.00、モデル応答は平均 2.00 回、時間は平均 3.2 秒）。
- 気づき・疑問：このルールは LLM を呼ばずに、検索していないページの出典を見つけられる。ただし、ページが検索結果にあることを見るだけで、その内容が回答の根拠になっているかは確かめていない。「講義資料第2回 p.52」のように違う形で書かれたページも検査できない。「行動（ツール）」がベースラインと違うと表示されたのは、第3回と第6回の演習で追加したツール（`make_quiz`、`save_learning_log`）があるためで、今回の変更が原因ではない。

### 発展

- やったこと：`.github/workflows/gate.yml` を `lec08` に置き、`lec08-gate-test` で出典の指示を 1 行消して、`lec08` への PR（#9）を作った。そのあと `git revert` で元に戻して push した。
- 結果（✗ のとき）：指示を消した commit（`79bf0ff`）では、段階0（テスト）は成功し、段階1（退行ケース）が終了コード 1 で失敗して、PR のチェックが ✗ になった。
- 結果（✓ のとき）：revert した commit（`0e5d0a7`）では、段階0と段階1の両方が成功し、✓ になった。
- 気づき：変えたのは指示文の 1 行だけで、段階0は通った。テストだけでは分からない品質の低下を、段階1で止められた。
- ゲートを書き換えられないようにするには：
  - 今の設定では足りない。`pull_request` で動くワークフローは PR 側（マージ後の状態）のファイルが使われるので、PR で `gate.yml` を書き換えれば、検査を弱めたまま ✓ にできる。
  - 守る対象は `.github/` と `data/eval/` だけでなく、判定ルールがある `app/gate.py` と `tests/` も含める。
  - `.github/CODEOWNERS` で上の対象の承認者を決め、CODEOWNERS 自体も対象にする。CODEOWNERS は PR の base ブランチのものが使われる。
  - ブランチ保護（または ruleset）で、PR を必須にする、Code Owners の承認を必須にする、`gate` の成功を必須にする、管理者も例外にしない、を設定する。確認した時点では、`main` と `lec08` は保護されていなかった。
  - 承認者は、書き込み権限を持つ別の人にする必要がある。自分の PR は自分で承認できないので、1 人だけの fork では運用できない。

###  追加の取り組み
- やったこと：ブランチ保護
   - Settings を開き、左側の Code and automation にある Branches を選ぶ。
   - Add rule（Add classic branch protection rule と表示されることもある）を押す。
   - Branch name pattern に main と入力する。
   - 次の項目にチェックを入れる。
      | 項目 | 効果 |
      |---|---|
      |Require a pull request before merging | 直接の push を止める|
      |その中の Require approvals（1 人） | 承認を必須にする|
      |その中の Require review from Code Owners | CODEOWNERS の担当者の承認を必須にする|
      |その中の Dismiss stale pull request approvals…	| 承認後に変更されたら、承認を取り消す|
      |Require status checks to pass before merging | 検索欄で gate を選び、✓ を必須にする|
      |Do not allow bypassing the above settings | 管理者にも同じ制限をかける|
   - Create を押す。
   - 同じ手順で lec08 のルールも作る。

-  動作を確認する
   - 作業用ブランチで app/gate.py にコメントを 1 行足し、lec08 への PR を作る。承認待ちでマージできなければ成功。確認できたら、マージせずに閉じる。→成功した。