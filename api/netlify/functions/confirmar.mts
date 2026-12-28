// POST /api/confirmar  {t}
// The owner of the address opened the signed link (nowhawk.com/morning-brief/confirmar/#t=...) and pressed the button.
// The contact is created in the "Morning Brief" list with the chosen sectors. It is free and has no end date.
// Someone who left the list and confirms again comes back, with the sectors chosen now.
import type { Config } from "@netlify/functions"
import { CONFIG, preflight, inList, apiKey, badOrigin, nextMonday, readJson, reply, resend, sectorNames, send, SITE, topicsFor, verify } from "../../lib/shared.mts"

export default async (req: Request) => {
  if (req.method === "OPTIONS") return preflight(req)
  if (req.method !== "POST") return reply(req, { ok: false }, 405)
  if (badOrigin(req)) return reply(req, { ok: false }, 403)
  if (!apiKey()) return reply(req, { ok: false, erro: "config" }, 503)
  const b = await readJson(req)
  const d = await verify(String(b.t || ""), "c")
  if (!d) return reply(req, { ok: false, erro: "link" }, 400)
  if (d.x < Date.now() / 1000) return reply(req, { ok: false, erro: "vencido" }, 410)

  const at = `/contacts/${encodeURIComponent(d.e)}`
  const found = await resend("GET", at)
  if (await inList(d.e, found)) return reply(req, { ok: true, estado: "ja" })
  if (found.status !== 404 && found.status !== 200) return reply(req, { ok: false, erro: "envio" }, 502)

  const topics = topicsFor(d.s)
  let made: { status: number }
  if (found.status === 200) {
    // known address, outside the list or unsubscribed: back in, because its owner just confirmed it
    const seg = await resend("POST", `${at}/segments/${CONFIG.segment_id}`, {})
    const top = await resend("PATCH", `${at}/topics`, topics)
    if (seg.status >= 500 || top.status >= 300) return reply(req, { ok: false, erro: "envio" }, 502)
    made = await resend("PATCH", at, { unsubscribed: false })
  } else {
    made = await resend("POST", "/contacts", { email: d.e, unsubscribed: false, segments: [{ id: CONFIG.segment_id }], topics })
  }
  if (made.status >= 300) {
    // a double click can create it between the two calls: then it is already done
    if (await inList(d.e, await resend("GET", at))) return reply(req, { ok: true, estado: "ja" })
    return reply(req, { ok: false, erro: "envio" }, 502)
  }

  const monday = nextMonday()
  try {
    await send(d.e, "Bem-vindo ao Morning Brief | NowHawk", "Bem-vindo ao Morning Brief.", [
      `A sua primeira edição chega na segunda, <b>${monday}</b>, às 6h45 (horário de Brasília).`,
      d.s.length ? `Além dos 3 sinais gerais, você recebe: ${sectorNames(d.s)}.` : "Você recebe os 3 sinais gerais. Para incluir setores, use o link no fim de qualquer edição.",
      "Ela vem deste endereço: <b>brief@nowhawk.com</b>. Para não cair no spam, salve esse endereço nos seus contatos.",
      "Para trocar de setor ou parar, use o link no fim de qualquer edição. Dúvidas? É só responder este e-mail.",
    ], ["Ler a edição da semana", `${SITE}/morning-brief/`])
  } catch {
    // it started anyway; the edition itself is the proof
  }
  return reply(req, { ok: true, estado: "novo", segunda: monday })
}

export const config: Config = {
  path: "/api/confirmar",
  method: ["POST", "OPTIONS"],
  rateLimit: { action: "rate_limit", windowLimit: 10, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
