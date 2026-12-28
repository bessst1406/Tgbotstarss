# GoldenStars

Telegram bot + Mini App starter for **@Goldenplaystars_bot**.

## Current MVP
- Dark premium-style Telegram Mini App shell.
- FastAPI backend serving the Mini App.
- Telegram bot with /start and a button to open the Mini App.
- Demo-only virtual balance and case preview. No real-money deposits, withdrawals, paid chance-based games, or gift transfers are implemented.

## Run locally
1. Create a Telegram bot with BotFather and keep its token private.
2. Copy `.env.example` to `.env` and set `BOT_TOKEN` and `WEBAPP_URL`.
3. Install dependencies: `pip install -r requirements.txt`
4. Start the web app: `uvicorn app:app --host 0.0.0.0 --port 8000`
5. In another terminal start the bot: `python bot.py`

The Mini App URL must be HTTPS and configured for the bot in BotFather. Never commit your real `.env` file.

## Deployment
Deploy the web process and bot polling process as two services, with persistent environment variables. This starter is not production-ready: add PostgreSQL, authentication/authorization checks, rate limits, monitoring, backups, and security review before launch.

## Compliance
Before enabling paid games, random rewards, deposits, withdrawals, or valuable prizes, obtain appropriate legal and platform-policy review for the countries where the service is offered.
