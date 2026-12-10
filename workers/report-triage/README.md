# Atlas Private Factual-Error Triage Worker

This standalone Cloudflare Worker lets readers on the public GitHub Pages site flag an inaccurate section without a GitHub account, while routing every unverified report into a **private triage repository** for maintainer verification. Nothing goes live on the site automatically.

## Built-in anti-abuse protections

- **Origin allowlist (`ALLOWED_ORIGINS`):** Rejects `POST` requests from unknown origins.
- **Private reader data:** The Worker encrypts reader details with AES-256-GCM before creating an issue in `eyeinthesky6/atlas-triage-private`. The private drafting job opens the envelope to locate an already-published passage. Reader text is excluded from model prompts and public fallback URLs.
- **Least-privilege token:** Uses a fine-grained GitHub PAT scoped **only** to `Issues: Write` on that single private repo.
- **Turnstile + honeypot + dwell check:** Blocks bots cleanly without annoying real readers.
- **Hashed rate limits (`REPORT_RATE_LIMITER`):** A SQLite-backed Durable Object checks and increments both quotas atomically. The defaults are 3 reports per hashed IP per UTC hour and 30 site-wide per UTC day.
- **Strict payload sanitization:** Caps sizes (`8 KB` body, `300` char quote, `500` char note), requires valid Atlas UPI paths and `https://` source links, strips HTML/Markdown image embeds, and wraps reader text in plain-text fences.

## 5-step deployment (free tier)

1. **Create a private triage repo** on GitHub (e.g., `eyeinthesky6/atlas-triage-private`).
2. **Mint a fine-grained PAT** limited solely to that private repo with `Issues: Read and write`.
3. **Create a Turnstile widget** and configure `ALLOWED_ORIGINS` and `TRIAGE_GITHUB_REPO` in `wrangler.toml`. Wrangler creates the limiter from the checked-in Durable Object migration when deploying.
4. **Store secrets & deploy:**
   ```bash
   cd workers/report-triage
   npx wrangler secret put GITHUB_TRIAGE_TOKEN
   npx wrangler secret put TURNSTILE_SECRET_KEY
   npx wrangler secret put IP_HASH_SALT
   npx wrangler secret put ATLAS_TRIAGE_ENVELOPE_KEY
   npx wrangler deploy
   ```
5. **Wire the Astro Pages build** by setting two public GitHub Actions variables (not secrets):
   - `PUBLIC_REPORT_ENDPOINT=https://atlas-report-triage.<your-subdomain>.workers.dev`
   - `PUBLIC_TURNSTILE_SITE_KEY=<your-turnstile-site-key>`

On localhost the website previews the correction draft unless an explicit report endpoint is set. Validate configuration with `wrangler deploy --dry-run` before a Worker release.
