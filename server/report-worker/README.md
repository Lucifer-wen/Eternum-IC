# Report worker (anonymous feedback and bug reports)

The game's **Feedback**, **Report a bug** and **Report this error** send the
report here (after the player saw what is sent and clicked *Send*). This
Cloudflare Worker files it as a GitHub issue labelled `anonymous`, so players
need no GitHub account. Not part of the mod's release zip.

Free on Cloudflare's free plan (100,000 requests a day).

## Set up (once)

You need [Node.js](https://nodejs.org) and a free Cloudflare account.
In this folder:

1. `npx wrangler login`
2. `npx wrangler kv namespace create REPORTS` – copy the `id` it prints into
   `wrangler.toml` (`PUT-THE-KV-ID-HERE`).
3. A GitHub token that can only open issues:
   GitHub → Settings → Developer settings → Personal access tokens →
   **Fine-grained tokens** → Generate new token
   * Repository access: *Only select repositories* → `Eternum-IC`
   * Permissions → Repository → **Issues: Read and write** (nothing else)
   * Expiration: as long as allowed – note the date, reports stop working
     when it expires (renew with step 4).
4. `npx wrangler secret put GITHUB_TOKEN` – paste the token.
5. `npx wrangler secret put SALT` – type any long random text.
6. `npx wrangler deploy` – prints the address, e.g.
   `https://eternum-ic-report.<you>.workers.dev`.
7. Put `<that address>/report` into `REPORT_URL` in `ui/report.rpy`,
   commit, release.
8. On GitHub create the labels `anonymous` and `feedback` (Issues → Labels).

Test:

```
curl -X POST https://eternum-ic-report.<you>.workers.dev/report -H "User-Agent: Eternum-IC test" -d "{\"kind\":\"feedback\",\"text\":\"Test from curl\"}"
```

## Limits

In `worker.js` (`LIMITS`): 5 reports per sender and hour, 200 a day in
total, sizes. The sender is only kept as a salted hash of IP + hour, for an
hour; nothing else is stored. Player text can't @mention anyone.

If it gets abused: lower the limits and `npx wrangler deploy`, or empty
`REPORT_URL` in the next release - the game then falls back to the GitHub
forms (account needed).
