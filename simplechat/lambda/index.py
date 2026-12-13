# lambda/index.py（Gemini API 版）
import json
import os
import boto3
import re  # 正規表現モジュールをインポート
import urllib.request
import urllib.error


# Lambda コンテキストからリージョンを抽出する関数
def extract_region_from_arn(arn):
    # ARN 形式: arn:aws:lambda:region:account-id:function:function-name
    match = re.search('arn:aws:lambda:([^:]+):', arn)
    if match:
        return match.group(1)
    return "us-east-1"  # デフォルト値

# グローバル変数（Lambda の実行環境が再利用されるあいだ使い回す）
secrets_client = None
gemini_api_key = None

# モデル名（terraform.tfvars の model_id から環境変数 MODEL_ID で渡される）
MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")

# API キーを保存した Secrets Manager のシークレットの ARN（環境変数で渡される）
GEMINI_SECRET_ARN = os.environ.get("GEMINI_SECRET_ARN", "")

GEMINI_URL = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"

# Gemini API を待つ時間の上限（秒）。API Gateway の上限は 29 秒なので、それより短くする
GEMINI_TIMEOUT_SECONDS = 25

# 1 回のリクエストで受け付ける量の上限（API の利用量が増えすぎないようにする）
MAX_MESSAGE_CHARS = 4000     # 1 つのメッセージの文字数
MAX_HISTORY_MESSAGES = 20    # モデルに送る会話の履歴の数（古いものから捨てる）

# 画面に返す HTTP ヘッダー（CORS）
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# リクエストの内容に誤りがあるときに使う例外（400 を返す）
class BadRequest(Exception):
    pass


# Gemini API が 200 以外を返したときに使う例外
class GeminiError(Exception):
    def __init__(self, status, detail):
        super().__init__(f"Gemini API returned HTTP {status}: {detail}")
        self.status = status


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# リクエストボディを確かめ、メッセージと会話履歴を取り出す
def parse_request(event):
    try:
        body = json.loads(event.get('body') or '')
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get('message')
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get('conversationHistory', [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (not isinstance(msg, dict)
                or msg.get("role") not in ("user", "assistant")
                or not isinstance(msg.get("content"), str)
                or len(msg["content"]) > MAX_MESSAGE_CHARS):
            raise BadRequest("conversationHistory has an invalid message")

    # 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。
    # 会話はユーザーの発言から始める必要があるので、先頭の assistant は捨てる
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


# Secrets Manager から Gemini の API キーを読み出す（1 回読んだら使い回す）
def get_gemini_api_key(context):
    global secrets_client, gemini_api_key
    if gemini_api_key is None:
        if not GEMINI_SECRET_ARN:
            raise Exception("GEMINI_SECRET_ARN is not set")
        if secrets_client is None:
            region = extract_region_from_arn(context.invoked_function_arn)
            secrets_client = boto3.client('secretsmanager', region_name=region)
        secret = secrets_client.get_secret_value(SecretId=GEMINI_SECRET_ARN)
        gemini_api_key = secret["SecretString"].strip()
        print("Loaded Gemini API key from Secrets Manager")  # キーの値は書かない
    return gemini_api_key


# 画面側の会話の履歴を、Gemini の contents の形に変える（assistant → model、本文は parts）
def to_gemini_contents(messages):
    return [
        {
            "role": "model" if msg["role"] == "assistant" else "user",
            "parts": [{"text": msg["content"]}]
        }
        for msg in messages
    ]


# Gemini API を呼び出し、レスポンスの JSON を返す
def call_gemini(api_key, payload):
    request = urllib.request.Request(
        GEMINI_URL.format(model=MODEL_ID),
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": api_key,
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=GEMINI_TIMEOUT_SECONDS) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        # 401・403・429 などは、本文にエラーの理由が入っている
        raise GeminiError(error.code, error.read().decode("utf-8", errors="replace"))


# レスポンスから回答の文章を取り出す
def extract_text(response_body):
    candidates = response_body.get("candidates") or []
    if not candidates:
        # 入力が安全性の理由で止められたときなどは、candidates が空になる
        raise Exception(f"No candidates from the model: {response_body.get('promptFeedback')}")
    parts = (candidates[0].get("content") or {}).get("parts") or []
    # 思考の要約（thought）は回答に含めない
    text = "".join(p.get("text", "") for p in parts if not p.get("thought"))
    if not text:
        raise Exception(f"No response content from the model (finishReason: {candidates[0].get('finishReason')})")
    return text


def lambda_handler(event, context):
    try:
        # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # 含まれるため、ログにはそのまま書かない

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        api_key = get_gemini_api_key(context)

        # 会話履歴を使用
        messages = conversation_history.copy()

        # ユーザーメッセージを追加
        messages.append({
            "role": "user",
            "content": message
        })

        # Gemini API 用のリクエストペイロードを構築
        request_payload = {
            "contents": to_gemini_contents(messages),
            "generationConfig": {
                "maxOutputTokens": 4096,
                "temperature": 0.7,
                "topP": 0.9
            }
        }

        # ensure_ascii=False：日本語を \uXXXX ではなく、読める文字のままログに書く
        # （API キーはヘッダーで送るので、ペイロードには含まれない）
        print("Calling Gemini API with payload:", json.dumps(request_payload, ensure_ascii=False))

        # Gemini API を呼び出し
        response_body = call_gemini(api_key, request_payload)
        print("Gemini response:", json.dumps(response_body, default=str, ensure_ascii=False))

        # アシスタントの応答を取得
        assistant_response = extract_text(response_body)

        # アシスタントの応答を会話履歴に追加（画面とのやりとりでは、役割は assistant のまま）
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    except GeminiError as error:
        # 無料枠の上限（429）は、利用者に分かるように伝える。詳しい内容はログにだけ書く
        print("Error:", str(error))
        if error.status == 429:
            return make_response(429, {
                "success": False,
                "error": "Rate limit exceeded. Please try again later."
            })
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })

    except Exception as error:
        # 詳しい内容はログにだけ書く（ロールの ARN などを画面に返さない）
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
