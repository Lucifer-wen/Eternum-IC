// Eternum-IC  ·  server/report-worker/worker.js   (Cloudflare Worker)
//
// Receives anonymous feedback / bug reports from the game (ui/report.rpy)
// and files them as GitHub issues, so players need no GitHub account.
// The GitHub token lives only here, as a secret: fine-grained, for this one
// repository, "Issues: read and write" and nothing else - leaked, it could
// open issues, not touch code or releases.
//
// Protection against spam: size limits, a limit per sender per hour (the IP
// is only kept as a salted hash, for an hour) and a limit per day for all.
//
// POST /report   {"kind": "bug"|"feedback"|"crash", "text", "info", "log"}
//   -> 200 {"ok": true, "number": 123, "url": "..."}
//   -> 4xx/5xx {"ok": false, "error": "message for the player"}
//
// Deploy: see README.md next to this file.

const LIMITS = {
  body: 40000,          // bytes of the whole request
  text: 4000,           // what the player wrote
  info: 2000,           // versions block
  log: 20000,           // error message
  perSenderHour: 5,
  perDay: 200,
};

const KINDS = {
  bug: { label: "bug", title: "Bug" },
  crash: { label: "bug", title: "Crash" },
  feedback: { label: "feedback", title: "Feedback" },
};

function reply(status, data) {
  return new Response(JSON.stringify(data), {
    status,
    headers: { "content-type": "application/json; charset=utf-8" },
  });
}

async function sha256(s) {
  const d = await crypto.subtle.digest("SHA-256", new TextEncoder().encode(s));
  return [...new Uint8Array(d)].map((b) => b.toString(16).padStart(2, "0")).join("");
}

// Count one more for `key` in this window; false if over `max`.
async function allow(env, key, max, ttl) {
  const n = parseInt((await env.REPORTS.get(key)) || "0", 10);
  if (n >= max) return false;
  await env.REPORTS.put(key, String(n + 1), { expirationTtl: ttl });
  return true;
}

// Text from players goes into a public issue: no @mentions (they would
// notify people), no HTML comments hiding content.
function clean(s, max) {
  return String(s || "")
    .slice(0, max)
    .replace(/\r\n?/g, "\n")
    .replace(/@/g, "@​")
    .replace(/<!--/g, "&lt;!--");
}

function fence(s) {
  return "```text\n" + s.replace(/```/g, "'''") + "\n```";
}

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    if (request.method !== "POST" || url.pathname !== "/report") {
      return reply(404, { ok: false, error: "not found" });
    }
    if (!(request.headers.get("user-agent") || "").startsWith("Eternum-IC")) {
      return reply(403, { ok: false, error: "reports are sent from the game" });
    }
    const raw = await request.text();
    if (raw.length > LIMITS.body) {
      return reply(413, { ok: false, error: "the report is too long" });
    }
    let data;
    try {
      data = JSON.parse(raw);
    } catch (e) {
      return reply(400, { ok: false, error: "the report could not be read" });
    }
    const kind = KINDS[data.kind];
    if (!kind) return reply(400, { ok: false, error: "unknown kind of report" });

    const text = clean(data.text, LIMITS.text).trim();
    const info = clean(data.info, LIMITS.info).trim();
    const log = clean(data.log, LIMITS.log).trim();
    if (!text && !(data.kind === "crash" && log)) {
      return reply(400, { ok: false, error: "please write something" });
    }

    const day = new Date().toISOString().slice(0, 10);
    const hour = new Date().toISOString().slice(0, 13);
    const ip = request.headers.get("cf-connecting-ip") || "?";
    const sender = await sha256(env.SALT + "|" + ip + "|" + hour);
    if (!(await allow(env, "s:" + sender, LIMITS.perSenderHour, 3600))) {
      return reply(429, { ok: false, error: "too many reports from you right now - please try again in an hour" });
    }
    if (!(await allow(env, "d:" + day, LIMITS.perDay, 2 * 86400))) {
      return reply(429, { ok: false, error: "too many reports today - please try again tomorrow" });
    }

    let first = (text || log).split("\n").find((l) => l.trim()) || "";
    if (data.kind === "crash" && log) {
      // The exception line ("NameError: ...") says most.
      const lines = log.split("\n").filter((l) => /^\w[\w.]*(Error|Exception)\b/.test(l));
      if (lines.length) first = lines[lines.length - 1];
    }
    const title = `[anonymous] ${kind.title}: ${first.trim().slice(0, 80)}`;

    let body = `*Sent anonymously from the game.*\n\n`;
    if (text) body += `### ${data.kind === "feedback" ? "Feedback" : "What happened"}\n\n${text}\n\n`;
    if (info) body += `### Versions\n\n${fence(info)}\n\n`;
    if (log) body += `### Error message\n\n${fence(log)}\n`;

    const r = await fetch(`https://api.github.com/repos/${env.REPO}/issues`, {
      method: "POST",
      headers: {
        authorization: `Bearer ${env.GITHUB_TOKEN}`,
        accept: "application/vnd.github+json",
        "user-agent": "Eternum-IC-report-worker",
        "content-type": "application/json",
      },
      body: JSON.stringify({ title, body, labels: ["anonymous", kind.label] }),
    });
    if (r.status !== 201) {
      console.log("GitHub said", r.status, await r.text());
      return reply(502, { ok: false, error: "the report could not be filed right now - please try again later" });
    }
    const issue = await r.json();
    return reply(200, { ok: true, number: issue.number, url: issue.html_url });
  },
};
