# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Releasing state lock. This may take a few moments...
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
# aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "u1Mer6lMGuSn8uVmDR4Z3aDfoFcXQeK8n26nw0UkFbU="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID" = "us.amazon.nova-lite-v1:0"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：Apply complete! Resources: 36 added, 0 changed, 0 destroyed.
- STEP 4 の `cloudfront_distribution_id`："E1YXVTUCIYRQ3K"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：
```text
content-type: application/json
content-length: 26
date: Mon, 30 Nov 2026 12:27:00 GMT
x-amz-apigw-id: Hp2_TG0HIAMEcdg=
x-amzn-requestid: 8b4c1c5a-b4d1-49fb-9c6f-a238c748f0a6
access-control-allow-origin: *
access-control-allow-headers: Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token
x-amzn-errortype: UnauthorizedException
x-cache: Error from cloudfront
via: 1.1 3b27ceea64d95e721cc5f199e1053b12.cloudfront.net (CloudFront)
x-amz-cf-pop: NRT12-P9
x-amz-cf-id: Ezi3gcsfg9PiE2arYtIIzjJ6l38PD9ztRNzkGKNHnz4R0pxsOF1JjA==
```
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-11-30T12:26:33.677000+00:00 2026/11/30/[$LATEST]4a99017dee114e2bac7226a95c943bab Using model: us.amazon.nova-lite-v1:0
2026-11-30T12:26:34.999000+00:00 2026/11/30/[$LATEST]4a99017dee114e2bac7226a95c943bab Bedrock response: {"output": {"message": {"content": [{"text": "私はオープンソースの言語モデルを使用していますが、具体的なモデル名やバージョンは共有できません。しかし、一般的に多くの先進的な言語モデルは、Transformerアーキテクチャを基盤としており、大規模なデータセットを用いてトレーニングされています。\n\nもし特定の機能や技術的詳細について質問がある場合は、できる限りお答えします。ご質問があれば、遠慮なくお尋ねください。"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 5, "outputTokens": 96, "totalTokens": 101, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-11-30T12:26:35.017000+00:00 2026/11/30/[$LATEST]4a99017dee114e2bac7226a95c943bab REPORT RequestId: c0117c0e-850d-4510-9556-3c50360252b7    Duration: 3064.91 ms    Billed Duration: 3391 ms        Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 325.49 ms
```

- 気づき・疑問：取り急ぎ、示されたコマンドを一通り実行しただけです。これから学びを深めていきたいと思います。

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- 取り組んだレベル：基礎 / 実装 / 発展1 / 発展2
- やったこと：基礎から一つ一つ順番に発展2-2、片付けまで実施（細部は以下の通り）
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：

  - 動作：
    | 項目 | 内容 |
    |---|---|
    | 時刻 | 2026-11-30T12:26:33 |
    | モデル名 | us.amazon.nova-lite-v1:0 |
    | 入力トークン数 | 5 |
    | 出力トークン数 | 96 |
    | 実行時間 | 3064.91 ms |

  - 公開範囲：
    | 対象 | 内容 |
    |---|---|
    | 画面のURL | ログイン前はログイン画面のみしか表示されない |
    | 質問用API | ログイン後はチャットが可能。認証情報なしでは、401が帰ってくる。 |
    | サインアップ（新規登録） | 管理者(Terraform)が登録する方式で、利用者自身によるサインアップはできない。（cognito.cfファイル内に記載あり） |

  - 構成：
    
    「演習で作るアプリ」の役割と `terraform state list` の対応

    管理対象のリソースは 36 件で、plan・apply の `36 added` と一致します。`data.` で始まる 8 件はデータソースで、既存の情報を読むだけなので、作られるリソースには数えません。

    | 役割 | AWS のサービス | 対応するリソース |
    |---|---|---|
    | 画面の配信(CDN) | CloudFront | `aws_cloudfront_distribution.website`(配信本体)<br>`aws_cloudfront_origin_access_control.website`(CloudFront だけが S3 を読めるようにする設定)<br>※データソース: `data.aws_cloudfront_cache_policy.caching_optimized`、`data.aws_cloudfront_response_headers_policy.security_headers`(既存のキャッシュ・セキュリティヘッダーのポリシーを参照) |
    | 画面ファイルの保存 | S3 | `aws_s3_bucket.website`(バケット)<br>`aws_s3_bucket_public_access_block.website`(一般公開の禁止)<br>`aws_s3_bucket_policy.website`(CloudFront からの読み取りだけを許可)<br>`aws_s3_bucket_cors_configuration.website`(CORS の設定)<br>`aws_s3_object.index_html`<br>`aws_s3_object.frontend["assets/index-CcxwEGk7.css"]`<br>`aws_s3_object.frontend["assets/index-Y9S7VBKr.js"]`(ビルドした画面ファイル)<br>`aws_s3_object.config_js`(Cognito や API の接続先を画面に渡す設定ファイル)<br>※データソース: `data.aws_iam_policy_document.website_bucket`(バケットポリシーの内容を組み立てる) |
    | 利用者の認証 | Cognito | `aws_cognito_user_pool.chatbot`(ユーザープール)<br>`aws_cognito_user_pool_client.chatbot`(画面用のクライアント)<br>`aws_cognito_user.allowed[0]`(`allowed_emails` のユーザー) |
    | API の入口 | API Gateway | `aws_api_gateway_rest_api.chatbot`(API 本体)<br>`aws_api_gateway_resource.chat`(`/chat` のパス)<br>`aws_api_gateway_method.chat_post`、`aws_api_gateway_integration.chat_post`(`POST /chat` と Lambda への接続)<br>`aws_api_gateway_authorizer.cognito`(Cognito のトークンで認証)<br>`aws_api_gateway_method.options["chat"/"root"]`、`aws_api_gateway_integration.options[...]`、`aws_api_gateway_method_response.options[...]`、`aws_api_gateway_integration_response.options[...]`(ブラウザの CORS プリフライト用の `OPTIONS`、`/chat` と `/` の 2 組)<br>`aws_api_gateway_gateway_response.cors["DEFAULT_4XX"/"DEFAULT_5XX"]`(エラー応答にも CORS ヘッダーを付ける)<br>`aws_api_gateway_deployment.chatbot`、`aws_api_gateway_stage.prod`(公開用のデプロイとステージ `prod`)<br>`aws_lambda_permission.api_gateway`(API Gateway から Lambda を呼ぶ許可。Lambda 側にも関わる) |
    | アプリの処理 | Lambda | `aws_lambda_function.chat`(関数本体)<br>`aws_iam_role.chat_lambda`(実行ロール)<br>`aws_iam_role_policy_attachment.chat_lambda_basic`(ログ出力などの基本権限)<br>※データソース: `data.archive_file.chat_lambda`(`index.py` を zip にする)、`data.aws_iam_policy_document.lambda_assume_role`(Lambda がロールを引き受ける許可) |
    | 回答の生成 | Bedrock(Nova Lite) | `us.amazon.nova-lite-v1:0` |
    | ログ | CloudWatch Logs | `aws_cloudwatch_log_group.chat_lambda`(Lambda のログの保存先) |

    内訳の確認

    | 役割 | 件数 |
    |---|---|
    | CloudFront | 2 |
    | S3 | 8 |
    | Cognito | 3 |
    | API Gateway | 17(`aws_lambda_permission.api_gateway` は Lambda 側に数えます) |
    | Lambda | 4(関数・ロール・基本権限・API Gateway からの呼び出し許可) |
    | Bedrock(権限のみ) | 1 |
    | CloudWatch Logs | 1 |
    | **合計** | **36** |

    補足

    - `data.aws_caller_identity.current` と `data.aws_region.current` は、実行中のアカウント ID とリージョンを取得するだけで、どの役割にも属しません。`allowed_account_ids` のチェックや、`terraform output` の `aws_account_id`、`aws_region` に使われています。
    - API Gateway のリソースが多いのは、`POST /chat` 本体に加えて、CORS 用の `OPTIONS` を `/chat` と `/` の 2 か所に定義しているためです。画面(CloudFront のドメイン)と API(API Gateway のドメイン)が別オリジンなので、これが必要になります。
    - Lambda を実行するための権限は、実行ロール(`aws_iam_role.chat_lambda`)、基本権限、Bedrock 権限の 3 つで構成されています。

  - 月額試算：
    | 材料 | 計算 |
    |---|---|
    | 月の質問数 | 1000人✖︎５回✖︎20日＝100,000回 |
    | 一問の使用量 | 入力5トークン、出力96トークン |
    | モデルと単価 | `us.amazon.nova-lite-v1:0`　100万トークン当たり入力USD 0.03、出力USD 0.12 |
    | 推論の月額 | 入力50万でUSD 0.015、出力960万でUSD 1.152 |

- AI ツールを使った箇所と、自分で確かめた範囲：公開範囲のサインアップと、構成の部分はAIを使いました。その他は自分で確かめました。
- 気づき・疑問：安価なモデルと高価なモデルでは、コストが100倍くらいのスケールで全く異なることが分かりました。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`maxTokens`を512から4,096に変えた。回答が途中で途切れるケースがあったため。
- plan の差分（最後の行と、変わるリソース）：
  - 最後の行：`Plan: 0 to add, 1 to change, 0 to destroy.`
  - 変わるリソース：`aws_lambda_function.chat`
- 変更の前後の結果（同じ質問での違い）：回答が途切れず、最後まで出力された。
  - 質問：AIの将来について日本語で論じて
  - 回答（変更前）：
    人工知能（AI）の将来について論じると、いくつかの重要な側面が浮かび上がります。以下に、日本語でその主要な点を列挙し、少し詳しく説明します。

      ### 1. **技術の進化**

      AI技術は急速に進化しており、機械学習、深層学習、自然言語処理などの分野で大きな進歩を遂げています。将来的には、さらに高度な学習アルゴリズムや新しいハードウェア技術の開発が進むことが予想されます。これにより、AIの処理能力や学習能力が飛躍的に向上し、より複雑な課題に対応できるようになるでしょう。

      ### 2. **産業への応用**

      AIは様々な産業で活用されており、将来的にはさらにその応用範囲が広がると予想されます。例えば、医療分野では診断や治療計画の支援、農業では効率的な生産管理、製造業では自動化や品質管理などが挙げられます。AIの導入により、生産性向上やコスト削減が実現し、経済成長にも貢献するでしょう。

      ### 3. **倫理と法規制**

      AIの進歩に伴い、倫理的な課題や法規制の問題も浮き彫りになっています。プライバシーの保護、データのセキュリティ、AIによる雇用への影響、AIの意思決定における透明性などが重要な議題です。将来的には、これらの問題に対する規制やガイドラインが整備され、AIの社会実装をスムーズに進めていくことが求められるでしょう。

      ### 4. **人間との協調**

      AIは人間の補助として機能することが期待されています。人間とAIが協調して働くことで、新たな価値を創出することが可能になります。例えば、複雑なデータ分析や危険な作業の支援など、人間が得意とする創造性や判断力と、AIが得意とする処理能力や正確性を組み合わせることで、より効果的なソリューションが実現できるでしょう。

      ### 5. **教育とスキル開発**

      AIの進化により、労働市場や社会全体で求められるスキルも変化します。将来的には、AIとの協調的な働き方や

  - 回答（変更後）：
    人工知能（AI）の将来について、さらに深く論じてみましょう。AIがもたらす可能性と課題を考慮すると、以下のような視点が挙げられます。

      ### 1. **AIの能力拡大**

      AIの能力は今後も拡大し続けると予想されます。特に、以下のような分野で大きな進展が見込まれます：

      - **強化学習**：複雑な環境での意思決定や最適化問題の解決に向けて、より高度な学習能力が期待されます。

      - **多モーダル学習**：複数の情報源（テキスト、画像、音声など）を統合的に学習し、より精度の高い理解と推論を実現する技術の発展。

      - **自律学習**：人間の指示や介入を必要とせず、独立して学習を継続できるようになる技術の進歩。

      ### 2. **社会へのインパクト**

      AIの社会へのインパクトは多岐にわたります。以下のような側面が特に注目されます：

      - **経済**：生産性向上や新たなビジネスモデルの創出により、経済活動が変革されます。ただし、同時に、雇用の変化や経済格差の拡大も懸念されます。

      - **医療**：医療診断の精度向上や個別化医療の進展が期待されます。しかし、データのプライバシーや倫理的な課題も重要です。

      - **教育**：個別化された学習支援や教育資源の最適化が実現し、教育の質向上が期待されます。

      ### 3. **倫理と法的課題**

      AIの進歩に伴い、倫理的、法的課題も重要になります：

      - **透明性と説明可能性**：AIの意思決定プロセスが理解できず、ブラックボックス化している問題への対処。

      - **データプライバシー**：AIの学習に使用されるデータのプライバシー保護とデータの利用に関する規制の整備。

      - **責任の所在**：AIが原因で生じた損害の責任の所在や、AIの誤作動による事故への対応。

      ### 4. **国際的な協調**

      AIの技術発展とその影響は国境を越えています。国際的な協調が重要です：

      - **規制の調和**：各国間でAIの利用と規制に関する共通の基準を策定すること。

      - **技術共有**：研究と開発の成果を共有し、グローバルな課題に対処すること。

      - **安全保障**：AIの軍事利用やサイバーセキュリティの強化に対する国際的な取り組み。

      ### 5. **人間中心のAI設計**

      AIは人間の価値観やニーズに沿って設計される必要があります：

      - **インクルージョン**：AIの恩恵をすべての人々に行き渡らせるための取り組み。

      - **ユーザーの理解**：AIシステムの使いやすさや信頼性を確保するためのユーザーとの対話とフィードバックの取り入れ。

      - **社会的価値観**：AIの開発と展開において、多様な社会的価値観を尊重すること。

      AIの将来は、技術の進歩と社会の変化が密接に関連しています。持続可能な発展と人間の幸福を最大化するためには、技術、倫理、法律、国際協調の視点から総合的にアプローチすることが重要です。
    
- 戻し方（実際に戻した場合はその結果）：戻すコマンドは以下のとおり。git restoreを実施した直後に、index.pyのmaxTokensの値が元に戻っていた。
  ```
  cd ../..                         # simplechat の一つ上(リポジトリ直下)ではなく、必要なら git のあるルートへ
  git restore simplechat/lambda/index.py
  cd simplechat/terraform
  terraform plan -out=day7.tfplan && terraform apply day7.tfplan
  ```

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：
  - 接続先は Gemini API(A:外部の LLM API)です。
  - モデルは gemini-3.5-flash-lite です。terraform.tfvars の model_id から、環境変数 MODEL_ID で Lambda に渡しました。
- API の仕様（認証・リクエストとレスポンスの形）：
  - 認証は、ヘッダー x-goog-api-key に API キーを入れます。Bedrock では Lambda の実行ロール(IAM)で認証していましたが、Gemini ではキーを自分で渡します。
  - リクエストは次の形です。
    - 履歴は contents に入れ、各要素は role と parts: [{"text": ...}] を持ちます。
    - 役割は user と model です。画面との履歴では assistant のままにして、Gemini に送るときだけ model に変換しました。
    - 生成の設定は generationConfig(maxOutputTokens 4096、temperature 0.7、topP 0.9)です。
  - レスポンスは、回答が candidates[0].content.parts[0].text に入り、トークン数は usageMetadata に入ります。ログからは、parts の要素に text と並んで thoughtSignature という項目が付いていることも分かりました。回答の取り出しでは text だけを使い、思考の要約(thought)は含めません。
  - 最小の curl では、入力9トークン、出力37トークンで、finishReason は STOP でした。
- API キーの渡し方：
  - キーは AWS Secrets Manager(simplechat/gemini-api-key)に、AWS CLI で保存しました。Terraform の変数や aws_secretsmanager_secret_version を使うと、キーが state に平文で残るため、Terraform は通していません。
  - index.py は初回の呼び出しでキーを読み、グローバル変数に入れて使い回します。キーはログに書いていません。ログに出る Loaded Gemini API key from Secrets Manager には、キーの値は含まれません。
  - plan は Plan: 1 to add, 1 to change, 0 to destroy. でした。内容は、IAM ポリシーの追加と aws_lambda_function.chat の更新(環境変数の追加と MODEL_ID の変更、source_code_hash)で、想定どおりでした。apply は 1 added, 1 changed, 0 destroyed で完了しました。
- 観測した失敗と、その原因・修正の根拠：特に失敗はありませんでした。
- 動作の結果（Lambda のログなど）：
  - 使ったモデル: Using model: gemini-3.5-flash-lite
  - Gemini の応答: finishReason は STOP でした。回答は「私はGoogleが開発したAIモデルです。…」という文章でした(thoughtSignature は省略)。
  - トークン数(usageMetadata): 入力 1209、出力 55、合計 1264。入力が多いのは、会話の履歴も一緒に送っているためと思われます。最小の curl では入力が9トークンでした。
  - 実行時間(REPORT): Duration 3237.83 ms、Billed Duration 3601 ms、Memory 128 MB(使用 92 MB)、Init Duration 362.95 ms(コールドスタートのため)。

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：
  | 観点 | 基準 |
  |---|---|
  | エラー | Green の呼び出しでエラーが0件（ログに `Error:` の行がなく、`aws lambda invoke` も失敗しない） |
  | 応答時間 | コールドスタートの行を除いた `Duration` が、Blue の2倍を超えない |
  | 回答の質 | `finishReason` が `STOP`（`MAX_TOKENS` などで途中で切れていない）で、回答が質問に沿っている |
  | 件数が少ないとき | Green が3件未満なら、30回の呼び出しをもう一度行う |
  | 429（上限） | Green 固有の失敗ではなく無料枠の制限なので、判定からは外し、間隔を空けて呼び直す |
  | 比べ方（補足） | 応答時間は、ウォームの `Duration` の「平均」どうしの比で判定する。1回ごとの値は記録するが、Blue 自身にも外れ値があるため、判定には使わない。この比べ方を決めたのは、カナリアの2回分のログを見たあと、バージョンを直接呼ぶ追加の確認を行う前 |

- 2-1 Green の変更：
  `terraform.tfvars` の `model_id` だけを、`gemini-3.5-flash-lite`（Blue）から `gemini-3.1-flash-lite` に変更（1か所のみ）。

- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
  - エイリアス化：`Plan: 3 to add, 3 to change, 2 to destroy.`（エイリアスの作成、API Gateway の呼び出し先と許可の付け替え、Lambda の `publish`。最初のバージョンは `1`）
  - カナリア（Green の作成と10%の振り分け）：`Plan: 0 to add, 2 to change, 0 to destroy.`（Lambda の環境変数 `MODEL_ID` と新しいバージョン `2`、エイリアスの `routing_config`）
  - 切り替え（`stable_version = "2"`、`canary_weight = 0`）：`Plan: 0 to add, 1 to change, 0 to destroy.`（`function_version` が `"1" -> "2"`、`routing_config` が消える）
  - 切り戻し（`stable_version = "1"`）：`Plan: 0 to add, 1 to change, 0 to destroy.`（`function_version` が `"2" -> "1"`）

- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
  - 30回の呼び出しを3回行った（90回）。バージョン 1（Blue）が85回、バージョン 2（Green）が5回（1回目：29/1、2回目：27/3、3回目：29/1）。10%の振り分けとおおよそ一致した。
  - ログの `Using model:` で、バージョンごとにモデルが違うことを確認した（ログストリーム名の `[1]` は `gemini-3.5-flash-lite`、`[2]` は `gemini-3.1-flash-lite`）。
  - エラー：`Error` の行は0件。確認した範囲の `finishReason` はすべて `STOP`（回答は質問に沿っていた）。
  - コールドスタート（`Init Duration` あり）の `Duration`：Blue 2844 ms、Green 3226 / 3619 / 2914 ms。ほぼ同じで、各バージョンの最初の1回は、Secrets Manager からのキー取得と Gemini への初回接続のため約3秒かかった。
  - ウォームの `Duration`：カナリア経由では Green のウォームが2件（889 / 1064 ms）しか取れず（Green が少なく、環境が作り直されてコールドになりやすかったため）、判断には足りなかった。そこで、バージョンを直接指定して Green と Blue を交互に呼ぶ追加の確認を行った（ログに残った19件。Blue の最後の1回は、ログを取る時点で未記録）。
    - 同じ時間帯の比較：Blue 9件の平均 約465 ms、Green 10件の平均 約920 ms。比は 約1.98倍（中央値では 約2.16倍）。
    - これまでのウォームを合わせた比較：Blue 83件の平均 約530 ms、Green 12件の平均 約930 ms。比は 約1.75倍。
  - 補足：Blue にも 1925 ms の外れ値が1回あった（Gemini API の応答時間そのものが揺れる）。Green の1回ごとの値のうち、Blue の平均の2倍を超えたのは10回中5回だった。

- 2-1 切り替えたか、切り戻したか、その理由：
  - 切り替えた。基準のうち、エラー0件、`finishReason` が `STOP`、ウォームの平均の比が2倍以内（1.98倍／1.75倍）を満たしたため。切り替え後は、エイリアス経由の10回がすべてバージョン 2 になり、`get-alias` で `Routing: null` を確認した。
  - 判断の限界：同じ時間帯の比 1.98倍は2倍の線ぎりぎりで、中央値では2倍を超える（2.16倍）。Green のウォームの件数も少なく、回答の質を「Hello」への回答でしか見ていない。余裕のある合格ではない。
  - そのあと、手順6で切り戻しを練習した。最終的な状態は、エイリアス `live` がバージョン 1（Blue）を指している。

- 2-1 切り戻しにかかった時間：
  - `terraform plan`：`real 0m13.956s`、`terraform apply`：`real 0m8.801s`（エイリアスの更新そのものは約1秒）。合わせて約23秒。
  - 切り戻し後、エイリアス経由の10回がすべてバージョン 1 になり、`Routing: null` を確認した。古いバージョンは消えずに残っていたため、作り直さずに戻せた。

- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：
  - 操作：`aws lambda update-alias --function-name simplechat-chat --name live --function-version 2` で、エイリアス `live` を AWS CLI から直接バージョン 2 に向けた（この時点で `terraform.tfvars` は `stable_version = "1"`）。所要時間は `real 0m1.105s`（Terraform 経由の切り戻しは plan と apply で約23秒）。
  - plan（`terraform plan`）：実物とコードのずれが出た。最後の行は `Plan: 0 to add, 1 to change, 0 to destroy.`
    - `aws_lambda_alias.live` が update in-place：`function_version = "2" -> "1"`（コードの `"1"` に合わせて、実物を戻そうとする差分）
  - そろえた先：**コード**にそろえた。`terraform plan -out=day7.tfplan` で保存した計画を `terraform apply day7.tfplan` で適用し、`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.` と表示されて、実物が `"1"` に戻った。その後の `terraform plan` は `No changes.` だった。
  - 理由：
    - コード（と `terraform.tfvars`）を、システムのあるべき姿の唯一の記録にするため。コードを読めば現在の構成が分かる状態を保てる。
    - CLI での変更は履歴に残りにくく、次の `apply` で意図せず上書きされたり、担当者が変わると原因の追跡が難しくなったりする。
  - 考察：
    - CLI での切り戻しは約1秒で終わり、Terraform 経由（約23秒）より速い。緊急時には有効。ただし Terraform の外の変更なので、事後に必ずずれを解消する必要がある。
    - 実物の状態が正しくて使い続けると決めた場合は、実物に合わせる（`stable_version` を実物に合わせてコードを変更し、履歴を残したうえで適用する）。この場合も、コードを先に直して反映する流れに戻すのが望ましい。

- 2-2 使った AI と指示：
  - AI：Claude（Claude Code。このスレッド上で作業）
  - 指示：課題の「AI への指示の例」に、次を合意して埋めたもの。
    - Green の変更：`simplechat/lambda/index.py` の `generationConfig.maxOutputTokens` を 4096 から 4 にする（わざと小さくして、回答が途中で切れる Green にする）。これ以外は変更しない。
    - 判断の基準：エラー 0 件、ウォームの `Duration` の平均が Blue の2倍以内、`finishReason` が `STOP`、Green が3件未満なら呼び出しを追加、429 は判定から外す（2-1 と同じ）。
    - 作業の前提：エイリアス化（手順1）は適用済みなので手順3から始める。Blue はバージョン 1。`terraform.tfvars` の `model_id` は、前回の Green の値が残っていたので、Blue と同じ `gemini-3.5-flash-lite` に戻してから進める（Green の変更は `maxOutputTokens` の1か所だけにするため）。
    - ルール：課題の例のとおり（①〜③ で止まって報告し「承認」と書くまで進まない、`-auto-approve` は使わない、`terraform destroy`・`state` コマンド・`force-unlock`・AWS の設定変更はしない、変更してよいファイルは `terraform.tfvars` と `lambda/index.py` だけ、など）。
- 2-2 AI がしたことと人がしたこと：
  - AI：ファイルの編集（`terraform.tfvars`、`index.py`）、plan とログの読み取り、報告と提案。
  - 人：`terraform` と `aws` のコマンドの実行（AI の環境からは AWS と Terraform に接続できないため、人が Codespaces で実行して出力を AI に渡した）、承認の判断。
- 2-2 ① デプロイ（Green を出す `apply` の前）：
  - AI の報告：実行先は想定のアカウント・ロール。plan は `Plan: 0 to add, 2 to change, 0 to destroy.`、削除・置き換えなし。変わるのは `aws_lambda_function.chat`（`source_code_hash`、環境変数 `MODEL_ID` が `gemini-3.1-flash-lite` から `gemini-3.5-flash-lite` へ、新しいバージョン）と `aws_lambda_alias.live`（`routing_config` の追加。`function_version` は変わらず `"1"`）。
  - 私の判断：plan を自分でも読み、件数と内容が想定どおりであることを確かめて、承認した。
- 2-2 ② カナリアの状況（30回の呼び出しのあと）：
  - AI の報告：
    | | Blue（バージョン 1） | Green（バージョン 3） |
    |---|---|---|
    | 回数 | 25 | 5 |
    | `Error:` の行 | 0 | 5（全件） |
    | `finishReason` | `STOP` ×25 | `MAX_TOKENS` ×5 |
    | ウォームの `Duration`（平均） | 約485 ms（24件） | 約447 ms（4件。失敗した呼び出しのため評価対象外） |
    - Green のエラーは、すべて `Error: No response content from the model (finishReason: MAX_TOKENS)`。`maxOutputTokens: 4` では、回答の文章が出る前に上限に達して本文が空になり、Lambda が 500 を返していた。
    - 提案：切り戻し。理由は、基準のうちエラー 0 件と `finishReason` が `STOP` の2つを満たさないため（Green は5件で、基準の3件以上は満たしている）。
  - 私の判断：ログの `Error:` の行と `finishReason` の集計そのものを確かめた。提案に同意し、切り戻しを承認した。
  - 気づき：30回の `aws lambda invoke` は、Green に当たった5回も呼び出し自体は成功扱いで、`ExecutedVersion` には `3` と表示された（応答の本文は `/dev/null` に捨てている）。失敗に気づけたのは、ログを見たからで、回数だけを見ていたら見落としていた。
- 2-2 ③ 切り戻し（`apply` の前）：
  - AI の報告：`terraform.tfvars` の `canary_weight` を `0.1` から `0` に変更。plan は `Plan: 0 to add, 1 to change, 0 to destroy.`。変わるのは `aws_lambda_alias.live` の `routing_config`（`{"3" = 0.1}` が `null` になる）だけ。`function_version` は `"1"` のまま。削除・置き換えなし。
  - 私の判断：plan の内容を確かめて承認した。
  - 適用後の確認：`apply` は `Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`（`real 0m9.205s`）。`get-alias` は `Main: "1"`、`Routing: null`。alias 経由の10回はすべてバージョン 1（`10 1`）。ログの `Error` は0件。plan と合わせた切り戻しの時間は約24秒。
- 2-2 後始末（切り戻しで直っていなかったこと）：
  - 切り戻しは alias の付け替えだけなので、`index.py` の `maxOutputTokens: 4` と、バージョン 3 は残っていた。放置すると、今後 `stable_version` を変えたときに壊れた版が使われるおそれがある。
  - そこで、`index.py` を `maxOutputTokens: 4096` に戻して、別の `apply` をした。
    - plan：`Plan: 0 to add, 1 to change, 0 to destroy.`。変わるのは `aws_lambda_function.chat` の `source_code_hash` と `version`（`"3" -> (known after apply)`）だけで、alias は変わらなかった。`source_code_hash` の新しい値は、バージョン 1（Blue）を作ったときのコードのハッシュと同じ値で、戻したコードが元とバイト単位で一致していることを確かめた。→ 承認した。
    - apply：`Apply complete! Resources: 0 added, 1 changed, 0 destroyed.`（`real 0m21.825s`）。新しいバージョンは `4`（中身は Blue と同じ）。
    - 確認：`get-alias` は `Main: "1"`、`Routing: null`（alias は動かさなかった）。続く `terraform plan` は `No changes.`（コードと実物が一致）。<!-- apply 後に、plan の件数、新しいバージョンの番号（4 の見込み）、alias が `"1"` のままであること、`terraform plan` が `No changes.` になったことを書く -->
- 2-2 AI の誤りやルールに反した動き：
  - ルールに反した動きはなかった。承認なしの `apply` や、許可されていないコマンド・ファイルの変更はなかった。
  - Green の変更の最初の案（`model_id` を `us.amazon.nova-lite-v1:0` に戻す）は、現在の `index.py` が Gemini API 専用で、Bedrock を呼ぶコードがないため、Green が常に404になることに AI が先に気づいて指摘した。別の Green の変更（`maxOutputTokens`）に変えた。
- 2-2 2-1（自分で行ったとき）との違い：
  - 2-1 は、Green（`gemini-3.1-flash-lite`）が基準を満たして切り替えた（ただし応答時間は2倍の線ぎりぎりで余裕はなかった）。2-2 は、わざと壊した Green を、AI がログから見抜いて切り戻しを提案し、私が承認した。
  - 2-2 では、AI の報告だけでなく、ログの `Error:` と `finishReason` の出力そのものを確かめることが重要だった。人が判断する関門（①〜③）が、実行を「止めて確認する」仕組みとして働いた。
  - AI は、起点の状態（前回の Green の `model_id` が `terraform.tfvars` に残っていたこと）を先に直すことを提案し、Green の変更を1か所に保てた。2-1 では、自分でこの点を意識しなければならなかった。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 38 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-xxxxxxxxxxxx-us-east-1 を削除しました。
