const CONTEXT = new TextEncoder().encode('india-fintech-risk-atlas:reader-correction:v1');
const HEX_KEY = /^[a-f0-9]{64}$/i;
const ENVELOPE = /^atlas-report-v1:([A-Za-z0-9_-]{16}):([A-Za-z0-9_-]{24,10000})$/;

function encode(bytes) {
  return btoa(String.fromCharCode(...bytes)).replaceAll('+', '-').replaceAll('/', '_').replace(/=+$/, '');
}

function decode(text) {
  return Uint8Array.from(atob(text.replaceAll('-', '+').replaceAll('_', '/')), (character) => character.charCodeAt(0));
}

function importKey(secret, usage) {
  if (typeof secret !== 'string' || !HEX_KEY.test(secret)) throw new Error('Report privacy is not configured');
  const bytes = Uint8Array.from(secret.match(/../g), (pair) => Number.parseInt(pair, 16));
  return crypto.subtle.importKey('raw', bytes, 'AES-GCM', false, [usage]);
}

export async function sealReport(report, secret) {
  const key = await importKey(secret, 'encrypt');
  const iv = crypto.getRandomValues(new Uint8Array(12));
  const data = new TextEncoder().encode(JSON.stringify(report));
  const encrypted = await crypto.subtle.encrypt({ name: 'AES-GCM', iv, additionalData: CONTEXT }, key, data);
  return 'atlas-report-v1:' + encode(iv) + ':' + encode(new Uint8Array(encrypted));
}

export async function unsealReport(envelope, secret) {
  const match = typeof envelope === 'string' && ENVELOPE.exec(envelope);
  if (!match) throw new Error('Invalid report envelope');
  const key = await importKey(secret, 'decrypt');
  const plaintext = await crypto.subtle.decrypt(
    { name: 'AES-GCM', iv: decode(match[1]), additionalData: CONTEXT }, key, decode(match[2]),
  );
  return JSON.parse(new TextDecoder('utf-8', { fatal: true }).decode(plaintext));
}
