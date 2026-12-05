// Minimal FF API PANEL client for Node.js 18+ (no dependencies).
//
//   FF_API_KEY=your_key node ffapi.mjs lookup 1234567
//   FF_API_KEY=your_key node ffapi.mjs redeem 1234567 YOUR16CHARCARDPIN
//
// Based on the public docs at https://ff-api.com — verify field names there.
import { randomBytes } from 'node:crypto';

const BASE_URL = 'https://ff-api.com';
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

export class FFApi {
  constructor(apiKey = process.env.FF_API_KEY, baseUrl = BASE_URL) {
    if (!apiKey) throw new Error('Set FF_API_KEY or pass apiKey');
    this.apiKey = apiKey;
    this.baseUrl = baseUrl;
  }

  async post(path, body) {
    const res = await fetch(this.baseUrl + path, {
      method: 'POST',
      headers: { 'X-API-Key': this.apiKey, 'Content-Type': 'application/json' },
      body: JSON.stringify(body),
    });
    const data = await res.json().catch(() => ({}));
    return { status: res.status, data };
  }

  async lookup(uid, game = 'freefire') {
    return (await this.post(`/api/${game}/get`, { uid: String(uid) })).data;
  }

  // Never resends the code: on HTTP 202 / final=false it only polls /status.
  async redeem(uid, code, { game = 'freefire', pollMs = 3000, maxWaitMs = 60000 } = {}) {
    const body = { uid: String(uid), code };
    if (game !== 'freefire') body.client_request_id = randomBytes(32).toString('hex');
    let r = await this.post(`/api/${game}/redeem`, body);
    const deadline = Date.now() + maxWaitMs;
    while ((r.status === 202 || r.data.final === false) && Date.now() < deadline) {
      await sleep(pollMs);
      const sbody = r.data.request_id
        ? { request_id: r.data.request_id }
        : { client_request_id: body.client_request_id };
      r = await this.post(`/api/${game}/redeem/status`, sbody);
    }
    return r;
  }
}

// CLI
if (process.argv[1] && import.meta.url.endsWith(process.argv[1].split(/[\\/]/).pop())) {
  const [, , cmd, uid, code] = process.argv;
  const api = new FFApi();
  if (cmd === 'lookup' && uid) console.log(JSON.stringify(await api.lookup(uid), null, 2));
  else if (cmd === 'redeem' && uid && code) console.log(JSON.stringify(await api.redeem(uid, code), null, 2));
  else console.log('Usage: node ffapi.mjs lookup <uid> | redeem <uid> <code>');
}
