<div align="center">

<img src="assets/banner.svg" width="100%" alt="FF API PANEL — Free Fire and PUBG Mobile API">

# FF API PANEL — Free Fire API & PUBG Mobile Redeem API

**Free Fire ID lookup, Garena redeem code API, PUBG Mobile UC top-up API and automatic game recharge — a REST API for stores, resellers and developers.**

[🌐 ff-api.com](https://ff-api.com/) · [🇸🇦 العربية](README.ar.md)

[![Website](https://img.shields.io/badge/website-ff--api.com-3261ed?style=flat-square)](https://ff-api.com/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Games](https://img.shields.io/badge/games-Free%20Fire%20%7C%20PUBG%20%7C%20more-green?style=flat-square)](#supported-games)
[![API](https://img.shields.io/badge/API-REST%20%2F%20JSON-8b5cf6?style=flat-square)](#api-integration)
[![Examples](https://img.shields.io/badge/examples-Python%20%7C%20Node%20%7C%20PHP%20%7C%20Telegram%20%7C%20Discord-3261ed?style=flat-square)](examples/)
[![Stars](https://img.shields.io/github/stars/su9xv/ff-api-panel?style=flat-square&logo=github&color=3261ed)](https://github.com/su9xv/ff-api-panel/stargazers)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.0-059669?style=flat-square&logo=openapiinitiative&logoColor=white)](openapi.yaml)
[![Postman](https://img.shields.io/badge/Postman-collection-ff6c37?style=flat-square&logo=postman&logoColor=white)](postman_collection.json)

<img src="assets/shots/home.png" width="800" alt="FF API PANEL — home page">

</div>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## What is it?

[FF API PANEL](https://ff-api.com/) is a **Free Fire API** and **game top-up API**: look up game accounts by ID (Free Fire UID checker), redeem **Garena Free Fire codes** and **PUBG Mobile UC codes** automatically, 24/7 — from a web panel or through a REST API you can plug into your own store, Telegram/Discord bot, reseller system or app.

**Table of contents:** [Features](#what-is-it) · [Games](#supported-games) · [Pricing](#plans--pricing) · [API integration](#api-integration) · [FAQ](#faq)

- 🔎 **Player lookup** — verify a Player ID and view player details.
- 🎨 **Profile & outfit image** — Free Fire profile and outfit image in a single request.
- 💎 **Automatic code redemption** — top up diamonds / UC / coins by ID + code.
- 🧾 **Proof of top-up** — a proof image for each successful operation, plus full history.
- ⚡ **Fast** — a redemption completes in about **6–10 seconds**.
- 🕒 **Runs 24/7** — no manual work.
- 🔌 **Developer API** — documented JSON `POST` endpoints.

## Screenshots

<p align="center">
  <img src="assets/shots/pricing.png" width="49%" alt="Plans and pricing">
  <img src="assets/shots/api.png" width="49%" alt="API documentation">
</p>
<p align="center"><sub>Plans & pricing · API documentation page — live at <a href="https://ff-api.com/">ff-api.com</a></sub></p>

## Supported games

> ⚡ **Redemption takes about 6–10 seconds** from sending the code to the top-up landing in the account.

<table align="center">
  <tr>
    <td align="center" width="33%">
      <img src="assets/freefire-card.webp" width="210" alt="Free Fire"><br>
      <b>Free Fire</b><br>💎 Diamonds<br><sub>🔎 Lookup · ⚡ Redeem · 🧾 Proof · 👕 Outfit</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/pubg-card.webp" width="210" alt="PUBG Mobile"><br>
      <b>PUBG Mobile</b><br>🪙 UC<br><sub>🔎 Lookup · ⚡ Redeem</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/codm-card.webp" width="210" alt="Call of Duty Mobile"><br>
      <b>Call of Duty Mobile</b><br>🎯 Available on the platform<br><sub>See ff-api.com for details</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="assets/deltaforce-card.webp" width="210" alt="Delta Force"><br>
      <b>Delta Force</b><br>🪙 Delta Coins<br><sub>🔎 Lookup · ⚡ Redeem</sub>
    </td>
    <td align="center">
      <img src="assets/honorofkings-card.webp" width="210" alt="Honor of Kings"><br>
      <b>Honor of Kings</b><br>👑 Tokens<br><sub>🔎 Lookup · ⚡ Redeem</sub>
    </td>
    <td align="center">
      <img src="assets/gangstar-card.webp" width="210" alt="Gangstar Mirage City"><br>
      <b>Gangstar Mirage City</b><br>💗 Pink Diamonds<br><sub>🔎 Lookup · ⚡ Redeem</sub>
    </td>
  </tr>
</table>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## Plans & pricing

| Plan | Price | Daily lookups | Daily redeems | API keys | Best for |
|---|---|---|---|---|---|
| 🎁 **PayAsYouGo** | $0.002 / operation | — | — | — | Prepaid balance, pay per redeem |
| 🚀 **PLUS** | $10 / month | 1,000 | 200 | 3 | Developers & apps needing a higher query rate |
| 💎 **PRO** | $18 / month | 4,000 | 500 | 5 | Stores and high-demand systems |
| 🧑‍💻 **DEVELOPER** | $25 / month | 10,000 | 2,000 | 10 | Very high request volume, top server priority |

**PayAsYouGo notes:** it is charged after your daily plan limit is used, works alongside any plan (or with no subscription), and you are not charged if a request fails on the server side.

Subscriptions are paid via **Binance Pay**, and plans are offered monthly or yearly (the yearly option saves more).

> Prices and limits are taken from ff-api.com at the time of writing and may change — check the site for current details.

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## API integration

### 1. Get a key
Create an account at [ff-api.com](https://ff-api.com/), choose a plan (or top up balance), then generate an API key from the **API** page of your account.

### 2. Make requests

| | |
|---|---|
| Base URL | `https://ff-api.com` |
| Auth header | `X-API-Key: YOUR_API_KEY` |
| Body | JSON (`Content-Type: application/json`) |
| Health check | `GET /health` |

**Look up a Free Fire player**

```bash
curl --request POST 'https://ff-api.com/api/freefire/get' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"uid":"1234567"}'
```

**Redeem a Free Fire code** (16 characters)

```bash
curl --request POST 'https://ff-api.com/api/freefire/redeem' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"uid":"1234567","code":"YOUR16CHARCARDPIN"}'
```

```json
{
  "success": true,
  "state": "complete",
  "request_id": "...",
  "reference": "...",
  "diamonds_total": 100
}
```

**Check a request's status**

```bash
curl --request POST 'https://ff-api.com/api/freefire/redeem/status' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"request_id":"YOUR_REQUEST_ID"}'
```

**Redeem a PUBG Mobile code** (18 characters, case-sensitive)

```bash
curl --request POST 'https://ff-api.com/api/pubg/redeem' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"uid":"51434389648","code":"YOUR18CHARCODEHERE","client_request_id":"<64 hex characters>"}'
```

The same pattern works for `/api/deltaforce/redeem`, `/api/honorofkings/redeem` and `/api/gangstar/redeem`, each with `/status` and `/ready` companions and a `/get` lookup.

**Node.js**

```js
const res = await fetch('https://ff-api.com/api/freefire/redeem', {
  method: 'POST',
  headers: {
    'X-API-Key': process.env.FF_API_KEY,
    'Content-Type': 'application/json',
  },
  body: JSON.stringify({ uid: '1234567', code: 'YOUR16CHARCARDPIN' }),
});
const data = await res.json();

if (res.status === 202 || data.final === false) {
  // Still pending: poll /api/freefire/redeem/status with data.request_id.
  // Do NOT resend the code.
}
```

### Errors

| Code | Meaning |
|---|---|
| 202 | Request still open — poll its status, don't resend the code |
| 400 | Invalid data |
| 401 | Invalid authentication |
| 403 | Access not allowed |
| 429 | Rate limit exceeded |
| 422 | Redeem rejected: invalid / used / expired / blocked / inactive code, or invalid player |
| 500 / 502 / 503 | Server or service error |

> 🔒 Keep your API key secret — never ship it in front-end code.

## Endpoints reference

All endpoints are `POST` with a JSON body unless noted. Send `X-API-Key` on every request.

### Free Fire

| Endpoint | Body | Returns |
|---|---|---|
| `/api/freefire/get` | `uid`, optional `outfit: true` | Player data (with the outfit image in the same request if `outfit` is set) |
| `/api/freefire/profile` | `uid` | Profile + outfit image together (`AccountInfo`, `outfit_image.base64`) |
| `/api/freefire/region` | `uid` | Player region |
| `/api/freefire/outfit` | `uid` | Outfit image |
| `/api/freefire/asset` | `id` | Item icon |
| `/api/freefire/redeem` | `uid`, `code` (16 chars) | `success`, `state`, `request_id`, `reference`, `diamonds_total` |
| `/api/freefire/redeem/status` | `request_id` | Current state of a redeem request |
| `/api/freefire/redeem/ready` | `{}` | `{ "success": true, "ready": true }` |
| `/api/freefire/proof` | `reference` or `request_id`, optional `format` (`webp` default, `svg`, `json`, `png`) | Proof-of-top-up image |

### PUBG Mobile · Delta Force · Honor of Kings · Gangstar Mirage City

Replace `{game}` with `pubg`, `deltaforce`, `honorofkings` or `gangstar`.

| Endpoint | Body | Returns |
|---|---|---|
| `/api/{game}/get` | `uid` (Gangstar: optional `server` — `MENA`, `SouthEastAsia`, `SouthAsia`, `EastEurope`, `SouthAmerica`, `NorthAmerica`) | `{ "success": true, "nickname": "...", "verified": true }` |
| `/api/{game}/redeem` | `uid`, `code` (18 chars, case-sensitive), `client_request_id` (64 hex) | `success`, `state`, `request_id`, `reference`, `amount`, `unit` |
| `/api/{game}/redeem/status` | `request_id` or `client_request_id` | Current state |
| `/api/{game}/redeem/ready` | `{}` | `{ "success": true, "ready": true }` |

Units: PUBG → UC · Delta Force → Delta Coins · Honor of Kings → Tokens · Gangstar → Pink Diamonds.

### Service

| Endpoint | Method | Returns |
|---|---|---|
| `/health` | `GET` | `{ "status": "ok" }` |

### Redeem failure codes

`REDEEM_INVALID_CODE` · `REDEEM_USED_CODE` · `REDEEM_EXPIRED_CODE` · `REDEEM_BLOCKED_CODE` · `REDEEM_INACTIVE_CODE` · `REDEEM_INVALID_PLAYER` (all HTTP 422) · `INTERNAL_ERROR` (HTTP 500).

> Machine-readable spec: [`openapi.yaml`](openapi.yaml) · Postman: [`postman_collection.json`](postman_collection.json)

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## Examples

Ready-to-use code in [`examples/`](examples/):

| | |
|---|---|
| 💬 [Discord bot](examples/discord-bot/bot.py) | slash commands `/id` and `/redeem`, restricted to allowed users |
| 🐍 [Python client](examples/python/ff_api.py) | standard library only |
| 🟢 [Node.js client](examples/node/ffapi.mjs) | Node 18+, no dependencies |
| 🐘 [PHP client](examples/php/ffapi.php) | PHP 7.4+ with curl |
| ⌨️ [curl script](examples/curl/examples.sh) | plain shell |
| 🤖 [Telegram bot](examples/telegram-bot/bot.py) | `/id` lookup and `/redeem`, restricted to allowed users |

## Use cases

- **Top-up store** — verify the player ID, then redeem the code automatically.
- **Telegram / Discord bot** — let customers check IDs and recharge from chat.
- **Reseller / distributor systems** — high-volume redemption on PRO or DEVELOPER plans.

## FAQ

**How do I check a Free Fire account by ID / UID?**
Send a `POST` to `/api/freefire/get` with the player's `uid`, or use the lookup tool on [ff-api.com](https://ff-api.com/).

**How do I redeem a Garena Free Fire code with an API?**
`POST /api/freefire/redeem` with `uid` and the 16-character `code`. If the response is HTTP 202, poll `/api/freefire/redeem/status` — don't resend the code.

**How do I top up PUBG Mobile UC with a redeem code API?**
`POST /api/pubg/redeem` with `uid`, the 18-character `code` and a 64-hex `client_request_id`.

**How long does a redemption take?**
About 6–10 seconds. If the response is HTTP 202 the request is still open — poll `/redeem/status`.

**Can I use it for my store or bot?**
Yes — the API is designed for stores, resellers, Telegram/Discord bots and automated top-up systems.

**How much does it cost?**
From $0.002 per redeem (pay as you go), or monthly plans from $10. See [Plans & pricing](#plans--pricing).

---

## Keywords

Free Fire API · Free Fire ID checker · Free Fire UID lookup · Free Fire player info API · Free Fire redeem code API · Garena redeem code · Free Fire top-up API · Free Fire diamonds recharge API · PUBG Mobile UC redeem API · PUBG Mobile top-up API · Delta Force top-up · Honor of Kings top-up · Gangstar Mirage City · game recharge API · game top-up automation · game store API · FF API PANEL · ff-api.com

## Contact

Questions, custom integrations or support:

<p>
  <a href="https://wa.me/962791940357"><img src="https://img.shields.io/badge/WhatsApp-+962%2079%20194%200357-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>
  <a href="https://t.me/su9xv"><img src="https://img.shields.io/badge/Telegram-@su9xv-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
</p>

---

<div align="center">

**[Open FF API PANEL →](https://ff-api.com/)**

</div>

> This repository is a promotional overview. The examples use placeholder values; the official documentation on [ff-api.com](https://ff-api.com/) is the source of truth.
