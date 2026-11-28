# 第6回 解答

## 演習

<!-- [tool call] の行は、表示された行をそのまま貼り付けてください。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 1 のツールの名前：search_glossary
- STEP 2 の [tool call]：glossary_search_glossary({'query': '3レベル'})
- STEP 3 の [tool call]：fetch_fetch({'url': 'https://modelcontextprotocol.io/'})
- STEP 4 の [tool call]：aws_aws___search_documentation({'search_phrase': 'Amazon S3 バージョニング 概要'})
- 気づき・疑問：app.mcp_agentの実行の際、指示に対するツールはどのように選ばれているのか

## 宿題

<!-- 基礎・実装・発展のどれか1つに取り組めば完了です。 -->

- 取り組んだレベル：発展
- やったこと：claude codeのMCP サーバーの設定方法を公式ドキュメントで調べ、演習で使った app/mcp_servers.json と比べた
- 結果：
　Claude Code の MCP サーバー設定
  | 調べること | Claude Code の設定 |
  |---|---|
  | 設定を書く場所 | プロジェクトで共有する場合は、リポジトリルートの `.mcp.json` に書く。コマンドで登録する場合は `claude mcp add` を使う。 |
  | コマンドで起動する書き方 | JSONでは `"type": "stdio"` と `"command"`、`"args"` を指定する。例：`"command": "uv"`、`"args": ["run", "python", "-m", "app.mcp_server"]`。登録例：`claude mcp add --scope project glossary -- uv run python -m app.mcp_server` |
  | URL で接続する書き方 | JSONでは `"type": "http"` と `"url"` を指定する。例：`{"type":"http","url":"https://example.com/mcp"}`。登録例：`claude mcp add --scope project --transport http <名前> <URL>`。URLだけで `"type"` を省略すると設定エラーになる。 |
  | 有効になる範囲 | `--scope project` はプロジェクト単位で、`.mcp.json` を共有すればチームでも使える。`--scope user` は自分の全プロジェクトで有効。スコープ省略時の `local` は、自分の現在のプロジェクトだけで有効。 |

  演習で使った [`app/mcp_servers.json`](../../app/mcp_servers.json) はアプリ側の設定ファイルで、Claude Codeは直接読み込まない。Claude Code用には `.mcp.json` を作成するか、`claude mcp add` で登録する。

  **調べた日付：** 2026年11月28日  
  **参照した公式ドキュメント：**
  - [MCPサーバー設定ガイド](https://code.claude.com/docs/ja/mcp)
  - [MCPクイックスタート](https://code.claude.com/docs/ja/mcp-quickstart)

- 気づき・疑問：claude codeでは、MCPサーバーをプロジェクトで共有する場合は、リポジトリルートの.mcp.jsonに書く。MCPサーバーをコマンドで登録する場合は、claude mcp addコマンドを用いて登録する。
