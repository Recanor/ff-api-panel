# Security

## Protecting your API key
- Keep the key in an environment variable or secret manager — never in code, git, or front-end JavaScript.
- Call the API from your **server or bot**, not from the browser.
- Create separate keys per project and revoke any key you suspect leaked (API page in your account).
- Restrict who can trigger redemptions in bots (see `ALLOWED_USER_IDS` in the bot examples) — every redeem spends a code and may use your balance.
- Never log redeem codes.

## Reporting a problem
- Issue with this repository's content: open an issue, or message **@su9xv** on [Telegram](https://t.me/su9xv).
- Vulnerability in the FF API PANEL service itself: report it privately to the service via [ff-api.com](https://ff-api.com/) — please don't post it publicly.
