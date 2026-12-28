// POST /api/preferencias  {t}                 the reader's choices now
// POST /api/preferencias  {t, setores: []}    saves new choices
// POST /api/preferencias  {t, sair: true}     leaves the list
// The signed link comes at the end of every edition and opens only the choices of the address it was sent to.
import type { Config } from "@netlify/functions"
import { apiKey, badOrigin, currentSectors, inList, pickSectors, preflight, readJson, reply, resend, topicsFor, verify } from "../../lib/shared.mts"

export default async (req: Request) => {
  if (req.method === "OPTIONS") return preflight(req)
  if (req.method !== "POST") return reply(req, { ok: false }, 405)
  if (badOrigin(req)) return reply(req, { ok: false }, 403)
  if (!apiKey()) return reply(req, { ok: false, erro: "config" }, 503)
  const b = await readJson(req)
  const d = await verify(String(b.t || ""), "p")
  if (!d) return reply(req, { ok: false, erro: "link" }, 400)
  if (d.x < Date.now() / 1000) return reply(req, { ok: false, erro: "vencido" }, 410)
  const at = `/contacts/${encodeURIComponent(d.e)}`
  try {
    if (b.sair === true) {
      const r = await resend("PATCH", at, { unsubscribed: true })
      if (r.status >= 300 && r.status !== 404) return reply(req, { ok: false, erro: "envio" }, 502)
      return reply(req, { ok: true, estado: "saiu" })
    }
    if (!(await inList(d.e, await resend("GET", at)))) return reply(req, { ok: true, estado: "fora" })
    if (b.setores === undefined) return reply(req, { ok: true, estado: "dentro", setores: await currentSectors(d.e) })
    const s = pickSectors(b.setores)
    if (!s) return reply(req, { ok: false, erro: "dados" }, 400)
    const r = await resend("PATCH", `${at}/topics`, topicsFor(s))
    if (r.status >= 300) return reply(req, { ok: false, erro: "envio" }, 502)
    return reply(req, { ok: true, estado: "salvo", setores: s })
  } catch {
    return reply(req, { ok: false, erro: "envio" }, 502)
  }
}

export const config: Config = {
  path: "/api/preferencias",
  method: ["POST", "OPTIONS"],
  rateLimit: { action: "rate_limit", windowLimit: 20, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
