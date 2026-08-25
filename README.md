# FastAPI Email Demo

FastAPIとSMTPを使用したメール送信デモアプリです。

## 概要

FastAPIで問い合わせ内容を受け取り、PythonのSMTP機能を使用してメールを送信します。

開発用SMTPサーバーとしてMailpitをDockerで実行するため、実際の外部メールアドレスへ配送せずにメール送信処理を確認できます。

## 主な機能

- FastAPIによる問い合わせAPI
- SMTPによるメール送信
- プレーンテキストメール
- HTMLメール
- メールアドレスのValidation
- Mailpitによる開発用メール受信
- DockerによるSMTP開発環境

## 使用技術

- Python
- FastAPI
- Uvicorn
- SMTP
- Python `smtplib`
- Python `email`
- Pydantic
- Mailpit
- Docker

## 処理の流れ

```text
Client
  ↓
POST /contact
  ↓
FastAPI
  ↓
Pydantic Validation
  ↓
EmailMessage
  ↓
SMTP :1025
  ↓
Mailpit
  ↓
Web UI :8025
```

## Mailpitの起動

初回:

```bash
docker run --name mailpit-demo -p 1025:1025 -p 8025:8025 -d axllent/mailpit
```

作成済みの場合:

```bash
docker start mailpit-demo
```

Mailpit Web UI:

```text
http://127.0.0.1:8025
```

## セットアップ

### 1. 仮想環境を作成

```bash
python -m venv .venv
```

### 2. 必要ライブラリをインストール

```bash
pip install -r requirements.txt
```

### 3. Mailpitを起動

```bash
docker start mailpit-demo
```

### 4. FastAPIを起動

```bash
python -m uvicorn main:app --reload
```

### 5. Swagger UI

```text
http://127.0.0.1:8000/docs
```

## API

### POST `/contact`

問い合わせを送信します。

リクエスト例:

```json
{
  "name": "Alice",
  "email": "alice@example.com",
  "message": "I would like more information."
}
```

成功時:

```json
{
  "message": "Contact form submitted."
}
```

送信されたメールは `admin@example.com` 宛としてMailpitに保存されます。

## Validation

メールアドレスにはPydanticの `EmailStr` を使用しています。

例えば、

```json
{
  "name": "Alice",
  "email": "not-an-email",
  "message": "Hello"
}
```

のような入力はValidationに失敗し、FastAPIは `422 Unprocessable Entity` を返します。

## SMTP

今回の構成ではFastAPIが直接メールボックスへ書き込んでいるわけではありません。

```text
FastAPI
   ↓ SMTP
Mailpit
```

という形でSMTPサーバーへメールの配送を依頼しています。

本番環境ではMailpitの代わりに実際のメール配信サービスやSMTPサーバーを使用します。

## 学習ポイント

- SMTP
- EmailMessage
- プレーンテキストメール
- HTMLメール
- MIME
- Pydantic Validation
- EmailStr
- HTTP 422
- 開発用メールサーバー
- Docker