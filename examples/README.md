# Examples / أمثلة

Ready-to-use clients for the [FF API PANEL](https://ff-api.com/) API. All read your key from the `FF_API_KEY` environment variable.
عملاء جاهزون للاستخدام مع API الموقع، وكلها تقرأ المفتاح من متغير البيئة `FF_API_KEY`.

| Folder | What it is |
|---|---|
| [`python/`](python/ff_api.py) | Client + CLI, standard library only |
| [`node/`](node/ffapi.mjs) | Client + CLI, Node.js 18+, no dependencies |
| [`php/`](php/ffapi.php) | Client + CLI, PHP 7.4+ with curl |
| [`curl/`](curl/examples.sh) | Plain curl commands |
| [`telegram-bot/`](telegram-bot/bot.py) | Telegram bot: `/id` lookup and `/redeem` |
| [`discord-bot/`](discord-bot/bot.py) | Discord bot: slash commands `/id` and `/redeem` |

```bash
export FF_API_KEY=your_key
python python/ff_api.py lookup 1234567
node node/ffapi.mjs lookup 1234567
php php/ffapi.php lookup 1234567
```

**Notes / ملاحظات**
- `redeem` spends a real code. On HTTP 202 / `final: false` the clients only poll `/status` — they never resend the code.
  الاستبدال يستهلك كوداً حقيقياً، وعند 202 يتابع العميل الحالة فقط ولا يُعيد إرسال الكود.
- These were written from the public docs and have not been run against a live key — check field names against the official docs at [ff-api.com](https://ff-api.com/).
  كُتبت من التوثيق العام ولم تُجرَّب بمفتاح حقيقي، فتحقق من أسماء الحقول في التوثيق الرسمي.
- Keep keys in environment variables, never in code or git.
  احفظ المفاتيح في متغيرات البيئة لا في الكود.
