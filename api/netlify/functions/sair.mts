// POST /api/sair?t=...  the "unsubscribe" button that Gmail and other mail apps show (RFC 8058).
// The mail service calls this address by itself, with no page and no origin, so the signed link is the only proof.
// GET only sends the person to the page with the choices: opening a link must never take anybody off the list.
import type { Config } from "@netlify/functions"
import { apiKey, reply, resend, SITE, verify } from "../../lib/shared.mts"

export default async (req: Request) => {
  const t = new URL(req.url).searchParams.get("t") || ""
  if (req.method === "GET") return new Response(null, { status: 302, headers: { Location: `${SITE}/morning-brief/preferencias/#t=${encodeURIComponent(t)}`, "Cache-Control": "no-store" } })
  if (req.method !== "POST") return reply(req, { ok: false }, 405)
  if (!apiKey()) return reply(req, { ok: false }, 503)
  const d = await verify(t, "p") // even an old link must let the person leave, so its date is not checked
  if (!d) return reply(req, { ok: false }, 400)
  const r = await resend("PATCH", `/contacts/${encodeURIComponent(d.e)}`, { unsubscribed: true })
  return reply(req, { ok: r.status < 300 || r.status === 404 }, r.status < 300 || r.status === 404 ? 200 : 502)
}

export const config: Config = {
  path: "/api/sair",
  method: ["GET", "POST"],
  rateLimit: { action: "rate_limit", windowLimit: 60, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
