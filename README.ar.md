<div align="center">

<img src="assets/banner.svg" width="100%" alt="FF API PANEL — API فري فاير وببجي">

# FF API PANEL — API فري فاير وببجي: استعلام وشحن واستبدال أكواد

**استعلام عن حسابات فري فاير بالـ ID، استبدال أكواد جارينا، شحن شدات ببجي UC، وشحن الألعاب تلقائياً — واجهة API للمتاجر والموزعين والمطورين.**

[🌐 ff-api.com](https://ff-api.com/) · [🇬🇧 English](README.md)

[![Website](https://img.shields.io/badge/website-ff--api.com-3261ed?style=flat-square)](https://ff-api.com/)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue?style=flat-square)](LICENSE)
[![Games](https://img.shields.io/badge/games-Free%20Fire%20%7C%20PUBG%20%7C%20more-green?style=flat-square)](#الألعاب-المدعومة)
[![API](https://img.shields.io/badge/API-REST%20%2F%20JSON-8b5cf6?style=flat-square)](#طريقة-الربط-عبر-api)
[![Examples](https://img.shields.io/badge/examples-Python%20%7C%20Node%20%7C%20PHP%20%7C%20Telegram%20%7C%20Discord-3261ed?style=flat-square)](examples/)
[![Stars](https://img.shields.io/github/stars/su9xv/ff-api-panel?style=flat-square&logo=github&color=3261ed)](https://github.com/su9xv/ff-api-panel/stargazers)
[![OpenAPI](https://img.shields.io/badge/OpenAPI-3.0-059669?style=flat-square&logo=openapiinitiative&logoColor=white)](openapi.yaml)
[![Postman](https://img.shields.io/badge/Postman-collection-ff6c37?style=flat-square&logo=postman&logoColor=white)](postman_collection.json)

<img src="assets/shots/home.png" width="800" alt="FF API PANEL — الصفحة الرئيسية">

</div>

<div dir="rtl">

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## ما هي المنصة؟

[FF API PANEL](https://ff-api.com/) هي **API فري فاير** و**API شحن ألعاب**: استعلام عن الحسابات بالـ ID (فحص ايدي فري فاير)، واستبدال **أكواد جارينا فري فاير** و**أكواد ببجي موبايل UC** تلقائياً على مدار الساعة، من لوحة الويب أو عبر REST API تربطه بمتجرك أو بوت تيليجرام/ديسكورد أو نظام الموزعين أو تطبيقك.

**الفهرس:** [المميزات](#ما-هي-المنصة) · [الألعاب](#الألعاب-المدعومة) · [الباقات](#الباقات-والأسعار) · [الربط عبر API](#طريقة-الربط-عبر-api) · [الأسئلة الشائعة](#الأسئلة-الشائعة)

- 🔎 **استعلام اللاعبين** — تحقق من الـ Player ID واعرض بيانات اللاعب.
- 🎨 **البروفايل وصورة الملابس** — ملف لاعب فري فاير وصورة ملابسه في طلب واحد.
- 💎 **استبدال الأكواد تلقائياً** — شحن الجواهر / UC / العملات بالـ ID والكود.
- 🧾 **إثبات الشحن** — صورة إثبات لكل عملية ناجحة مع سجل كامل.
- ⚡ **سريع** — الاستبدال يكتمل خلال **6 إلى 10 ثوانٍ** تقريباً.
- 🕒 **يعمل 24/7** — بدون تدخل يدوي.
- 🔌 **API للمطورين** — نقاط POST موثقة بصيغة JSON.

## لقطات من الموقع

<p align="center">
  <img src="assets/shots/pricing.png" width="49%" alt="الباقات والأسعار">
  <img src="assets/shots/api.png" width="49%" alt="توثيق الـ API">
</p>
<p align="center"><sub>الباقات والأسعار · صفحة توثيق الـ API — مباشرة على <a href="https://ff-api.com/">ff-api.com</a></sub></p>

## الألعاب المدعومة

<div dir="ltr" align="center">

<blockquote dir="rtl">⚡ <b>الاستبدال يتم خلال 6 إلى 10 ثوانٍ تقريباً</b> من إرسال الكود حتى وصول الشحن إلى الحساب.</blockquote>

<table align="center">
  <tr>
    <td align="center" width="33%">
      <img src="assets/freefire-card.webp" width="210" alt="Free Fire"><br>
      <b>Free Fire</b><br>💎 جواهر<br><sub>🔎 استعلام · ⚡ استبدال · 🧾 إثبات · 👕 ملابس</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/pubg-card.webp" width="210" alt="PUBG Mobile"><br>
      <b>PUBG Mobile</b><br>🪙 شدات UC<br><sub>🔎 استعلام · ⚡ استبدال</sub>
    </td>
    <td align="center" width="33%">
      <img src="assets/codm-card.webp" width="210" alt="Call of Duty Mobile"><br>
      <b>Call of Duty Mobile</b><br>🎯 متاحة على المنصة<br><sub>التفاصيل على ff-api.com</sub>
    </td>
  </tr>
  <tr>
    <td align="center">
      <img src="assets/deltaforce-card.webp" width="210" alt="Delta Force"><br>
      <b>Delta Force</b><br>🪙 Delta Coins<br><sub>🔎 استعلام · ⚡ استبدال</sub>
    </td>
    <td align="center">
      <img src="assets/honorofkings-card.webp" width="210" alt="Honor of Kings"><br>
      <b>Honor of Kings</b><br>👑 Tokens<br><sub>🔎 استعلام · ⚡ استبدال</sub>
    </td>
    <td align="center">
      <img src="assets/gangstar-card.webp" width="210" alt="Gangstar Mirage City"><br>
      <b>Gangstar Mirage City</b><br>💗 Pink Diamonds<br><sub>🔎 استعلام · ⚡ استبدال</sub>
    </td>
  </tr>
</table>

</div>

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## الباقات والأسعار

| الباقة | السعر | استعلامات يومية | استبدالات يومية | مفاتيح API | مناسبة لـ |
|---|---|---|---|---|---|
| 🎁 **PayAsYouGo** | 0.002$ / عملية | — | — | — | رصيد مسبق الدفع حسب الطلب |
| 🚀 **PLUS** | 10$ / شهرياً | 1,000 | 200 | 3 | المطورون والتطبيقات التي تحتاج معدل استعلام أعلى |
| 💎 **PRO** | 18$ / شهرياً | 4,000 | 500 | 5 | المتاجر والأنظمة ذات الطلب العالي |
| 🧑‍💻 **DEVELOPER** | 25$ / شهرياً | 10,000 | 2,000 | 10 | المشاريع كثيرة الطلبات، وأعلى أولوية معالجة |

**ملاحظات PayAsYouGo:** يُخصم بعد استهلاك حد باقتك اليومي، ويعمل بجانب أي باقة أو بدون اشتراك، ولا يُخصم منك شيء إذا فشل الطلب من جهة الخادم.

الاشتراكات تُدفع عبر **Binance Pay**، والباقات متاحة شهرياً أو سنوياً (والسنوي أوفر).

> الأسعار والحدود مأخوذة من ff-api.com وقت الكتابة وقد تتغير — راجع الموقع للتفاصيل الحالية.

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## طريقة الربط عبر API

### 1. احصل على مفتاح
أنشئ حساباً في [ff-api.com](https://ff-api.com/)، اختر باقة (أو اشحن رصيداً)، ثم أنشئ مفتاح API من صفحة **API** في حسابك.

### 2. أرسل الطلبات

| | |
|---|---|
| العنوان الأساسي | `https://ff-api.com` |
| ترويسة المصادقة | `X-API-Key: YOUR_API_KEY` |
| الصيغة | JSON ‏(`Content-Type: application/json`) |
| فحص حالة الخدمة | `GET /health` |

</div>

**استعلام عن لاعب فري فاير**

```bash
curl --request POST 'https://ff-api.com/api/freefire/get' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"uid":"1234567"}'
```

**استبدال كود فري فاير** (16 خانة)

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

**متابعة حالة الطلب**

```bash
curl --request POST 'https://ff-api.com/api/freefire/redeem/status' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"request_id":"YOUR_REQUEST_ID"}'
```

**استبدال كود ببجي موبايل** (18 خانة، حساس لحالة الأحرف)

```bash
curl --request POST 'https://ff-api.com/api/pubg/redeem' \
  --header 'X-API-Key: YOUR_API_KEY' \
  --header 'Content-Type: application/json' \
  --data '{"uid":"51434389648","code":"YOUR18CHARCODEHERE","client_request_id":"<64 hex characters>"}'
```

<div dir="rtl">

نفس النمط يعمل مع `/api/deltaforce/redeem` و`/api/honorofkings/redeem` و`/api/gangstar/redeem`، ولكل منها `/status` و`/ready` و`/get` للاستعلام.

</div>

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
  // الطلب ما زال مفتوحاً: تابع /api/freefire/redeem/status بـ data.request_id
  // لا تُعد إرسال الكود.
}
```

<div dir="rtl">

### رموز الأخطاء

| الرمز | المعنى |
|---|---|
| 202 | الطلب ما زال مفتوحاً — تابع حالته ولا تُعد إرسال الكود |
| 400 | بيانات غير صالحة |
| 401 | مصادقة غير صالحة |
| 403 | وصول غير مسموح |
| 429 | تجاوز حد الطلبات |
| 422 | رفض الاستبدال: كود غير صحيح / مستخدم / منتهي / محظور / غير مفعّل، أو معرّف لاعب غير صحيح |
| 500 / 502 / 503 | خطأ في الخادم أو الخدمة |

> 🔒 احتفظ بمفتاح API سرياً ولا تضعه أبداً في كود الواجهة الأمامية.

## مرجع نقاط الاتصال

كل النقاط `POST` بجسم JSON ما لم يُذكر غير ذلك، وأرسل `X-API-Key` مع كل طلب.

### Free Fire

| النقطة | الجسم | الناتج |
|---|---|---|
| `/api/freefire/get` | `uid`، واختيارياً `outfit: true` | بيانات اللاعب (مع صورة الملابس في نفس الطلب عند `outfit`) |
| `/api/freefire/profile` | `uid` | الملف وصورة الملابس معاً (`AccountInfo` و`outfit_image.base64`) |
| `/api/freefire/region` | `uid` | منطقة اللاعب |
| `/api/freefire/outfit` | `uid` | صورة الملابس |
| `/api/freefire/asset` | `id` | أيقونة عنصر |
| `/api/freefire/redeem` | `uid`، `code` (16 خانة) | `success` و`state` و`request_id` و`reference` و`diamonds_total` |
| `/api/freefire/redeem/status` | `request_id` | حالة طلب الاستبدال |
| `/api/freefire/redeem/ready` | `{}` | `{ "success": true, "ready": true }` |
| `/api/freefire/proof` | `reference` أو `request_id`، واختيارياً `format` (`webp` الافتراضي أو `svg` أو `json` أو `png`) | صورة إثبات الشحن |

### ببجي · Delta Force · Honor of Kings · Gangstar Mirage City

استبدل `{game}` بـ `pubg` أو `deltaforce` أو `honorofkings` أو `gangstar`.

| النقطة | الجسم | الناتج |
|---|---|---|
| `/api/{game}/get` | `uid` (لـ Gangstar اختيارياً `server`: ‏`MENA` أو `SouthEastAsia` أو `SouthAsia` أو `EastEurope` أو `SouthAmerica` أو `NorthAmerica`) | `{ "success": true, "nickname": "...", "verified": true }` |
| `/api/{game}/redeem` | `uid`، `code` (18 خانة، حساس لحالة الأحرف)، `client_request_id` (64 خانة سداسية عشرية) | `success` و`state` و`request_id` و`reference` و`amount` و`unit` |
| `/api/{game}/redeem/status` | `request_id` أو `client_request_id` | الحالة الحالية |
| `/api/{game}/redeem/ready` | `{}` | `{ "success": true, "ready": true }` |

الوحدات: ببجي ← UC · Delta Force ← Delta Coins · Honor of Kings ← Tokens · Gangstar ← Pink Diamonds.

### الخدمة

| النقطة | الطريقة | الناتج |
|---|---|---|
| `/health` | `GET` | `{ "status": "ok" }` |

### رموز فشل الاستبدال

`REDEEM_INVALID_CODE` · `REDEEM_USED_CODE` · `REDEEM_EXPIRED_CODE` · `REDEEM_BLOCKED_CODE` · `REDEEM_INACTIVE_CODE` · `REDEEM_INVALID_PLAYER` (كلها HTTP 422) · `INTERNAL_ERROR` (HTTP 500).

> مواصفات قابلة للقراءة آلياً: [`openapi.yaml`](openapi.yaml) · مجموعة Postman: [`postman_collection.json`](postman_collection.json)

<p align="center"><img src="assets/divider.svg" width="100%" alt=""></p>

## أمثلة جاهزة

كود جاهز في مجلد [`examples/`](examples/):

| | |
|---|---|
| 💬 [بوت ديسكورد](examples/discord-bot/bot.py) | أوامر سلاش `/id` و`/redeem`، ومقيّد بمستخدمين مسموحين |
| 🐍 [عميل Python](examples/python/ff_api.py) | بدون مكتبات خارجية |
| 🟢 [عميل Node.js](examples/node/ffapi.mjs) | Node 18+ بدون اعتماديات |
| 🐘 [عميل PHP](examples/php/ffapi.php) | PHP 7.4+ مع curl |
| ⌨️ [سكربت curl](examples/curl/examples.sh) | شل مباشر |
| 🤖 [بوت تيليجرام](examples/telegram-bot/bot.py) | أمر `/id` للاستعلام و`/redeem` للشحن، ومقيّد بمستخدمين مسموحين |

## حالات الاستخدام

- **متجر شحن** — تحقق من ID اللاعب ثم استبدل الكود تلقائياً.
- **بوت تيليجرام / ديسكورد** — يتيح للعملاء فحص الـ ID والشحن من المحادثة.
- **أنظمة الموزعين** — استبدال بكميات كبيرة على باقتي PRO أو DEVELOPER.

## الأسئلة الشائعة

**كيف أستعلم عن حساب فري فاير بالـ ID؟**
أرسل طلب `POST` إلى `/api/freefire/get` مع `uid` اللاعب، أو استخدم أداة الاستعلام في [ff-api.com](https://ff-api.com/).

**كيف أستبدل كود جارينا فري فاير عبر API؟**
أرسل `POST /api/freefire/redeem` مع `uid` والكود المكوّن من 16 خانة. إذا جاء الرد HTTP 202 تابع `/api/freefire/redeem/status` ولا تُعد إرسال الكود.

**كيف أشحن شدات ببجي UC بكود استبدال؟**
أرسل `POST /api/pubg/redeem` مع `uid` والكود (18 خانة) و`client_request_id` من 64 خانة سداسية عشرية.

**كم يستغرق الاستبدال؟**
حوالي 6 إلى 10 ثوانٍ. وإذا جاء الرد HTTP 202 فالطلب ما زال مفتوحاً، تابع `/redeem/status`.

**هل أستطيع استخدامها لمتجري أو بوتي؟**
نعم، الـ API مصمم للمتاجر والموزعين وبوتات تيليجرام وديسكورد وأنظمة الشحن التلقائي.

**كم التكلفة؟**
من 0.002$ للاستبدال (الدفع حسب الاستخدام)، أو باقات شهرية من 10$. راجع [الباقات والأسعار](#الباقات-والأسعار).

---

## كلمات مفتاحية

API فري فاير · فحص ايدي فري فاير · استعلام حساب فري فاير · معلومات لاعب فري فاير · استبدال اكواد جارينا · كود فري فاير · شحن فري فاير API · شحن جواهر فري فاير · شحن شدات ببجي · استبدال اكواد ببجي موبايل UC · API ببجي · شحن Delta Force · شحن Honor of Kings · API شحن العاب · اتمتة شحن الالعاب · API للمتاجر · FF API PANEL · ff-api.com

## تواصل معنا

للاستفسارات أو الربط المخصص أو الدعم:

<p dir="ltr">
  <a href="https://wa.me/962791940357"><img src="https://img.shields.io/badge/WhatsApp-+962%2079%20194%200357-25D366?style=for-the-badge&logo=whatsapp&logoColor=white" alt="WhatsApp"></a>
  <a href="https://t.me/su9xv"><img src="https://img.shields.io/badge/Telegram-@su9xv-26A5E4?style=for-the-badge&logo=telegram&logoColor=white" alt="Telegram"></a>
</p>

---

<div align="center">

**[افتح FF API PANEL ←](https://ff-api.com/)**

</div>

> هذا المستودع تعريفي وترويجي. الأمثلة بقيم تجريبية، والتوثيق الرسمي على [ff-api.com](https://ff-api.com/) هو المرجع.

</div>
