<?php
/**
 * Minimal FF API PANEL client for PHP 7.4+ (needs the curl extension).
 *
 *   FF_API_KEY=your_key php ffapi.php lookup 1234567
 *   FF_API_KEY=your_key php ffapi.php redeem 1234567 YOUR16CHARCARDPIN
 *
 * Based on the public docs at https://ff-api.com — verify field names there.
 */

class FFApi
{
    private string $key;
    private string $base;

    public function __construct(?string $key = null, string $base = 'https://ff-api.com')
    {
        $this->key = $key ?: (getenv('FF_API_KEY') ?: '');
        if ($this->key === '') {
            throw new InvalidArgumentException('Set FF_API_KEY or pass the key');
        }
        $this->base = rtrim($base, '/');
    }

    /** @return array{0:int,1:array} [httpStatus, decodedBody] */
    public function post(string $path, array $body): array
    {
        $ch = curl_init($this->base . $path);
        curl_setopt_array($ch, [
            CURLOPT_POST => true,
            CURLOPT_RETURNTRANSFER => true,
            CURLOPT_TIMEOUT => 30,
            CURLOPT_HTTPHEADER => [
                'X-API-Key: ' . $this->key,
                'Content-Type: application/json',
            ],
            CURLOPT_POSTFIELDS => json_encode($body),
        ]);
        $raw = curl_exec($ch);
        $status = (int) curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
        curl_close($ch);
        return [$status, json_decode($raw ?: '{}', true) ?: []];
    }

    public function lookup(string $uid, string $game = 'freefire'): array
    {
        return $this->post("/api/$game/get", ['uid' => $uid])[1];
    }

    /** Never resends the code: on HTTP 202 / final=false it only polls /status. */
    public function redeem(string $uid, string $code, string $game = 'freefire', int $maxWait = 60): array
    {
        $body = ['uid' => $uid, 'code' => $code];
        if ($game !== 'freefire') {
            $body['client_request_id'] = bin2hex(random_bytes(32));
        }
        [$status, $data] = $this->post("/api/$game/redeem", $body);
        $deadline = time() + $maxWait;
        while (($status === 202 || ($data['final'] ?? null) === false) && time() < $deadline) {
            sleep(3);
            $sbody = isset($data['request_id'])
                ? ['request_id' => $data['request_id']]
                : ['client_request_id' => $body['client_request_id'] ?? null];
            [$status, $data] = $this->post("/api/$game/redeem/status", $sbody);
        }
        return [$status, $data];
    }
}

if (PHP_SAPI === 'cli' && realpath($argv[0]) === __FILE__) {
    $api = new FFApi();
    $flags = JSON_PRETTY_PRINT | JSON_UNESCAPED_UNICODE;
    if (($argv[1] ?? '') === 'lookup' && isset($argv[2])) {
        echo json_encode($api->lookup($argv[2]), $flags), PHP_EOL;
    } elseif (($argv[1] ?? '') === 'redeem' && isset($argv[3])) {
        echo json_encode($api->redeem($argv[2], $argv[3]), $flags), PHP_EOL;
    } else {
        echo "Usage: php ffapi.php lookup <uid> | redeem <uid> <code>\n";
    }
}
