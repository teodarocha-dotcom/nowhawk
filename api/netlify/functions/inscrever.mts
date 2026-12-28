// POST /api/inscrever  {email, setores: [], hp, ms}
// Someone asked for the weekly Morning Brief on nowhawk.com. We never add them here: we only e-mail a signed link,
// so it starts only when the owner of the address confirms it (confirmar.mts).
// The answer is the same whatever the address, so nobody can use this to learn who is on the list.
import type { Config } from "@netlify/functions"
import { getStore } from "@netlify/blobs"
import { preflight, inList, EMAIL_RE, SITE, apiKey, badOrigin, hash, pickSectors, readJson, reply, resend, sectorNames, send, sign } from "../../lib/shared.mts"

const COOLDOWN_MS = 15 * 60 * 1000 // one e-mail per address every 15 minutes
const LINK_HOURS = 72

export default async (req: Request) => {
  if (req.method === "OPTIONS") return preflight(req)
  if (req.method !== "POST") return reply(req, { ok: false }, 405)
  if (badOrigin(req)) return reply(req, { ok: false }, 403)
  const b = await readJson(req)
  const email = String(b.email || "").trim().toLowerCase()
  const sectors = pickSectors(b.setores)
  if (email.length > 254 || !EMAIL_RE.test(email) || !sectors) return reply(req, { ok: false, erro: "dados" }, 400)
  // a filled hidden field or a form sent too fast is a robot: answer as if it worked
  if (b.hp || Number(b.ms || 0) < 2500) return reply(req, { ok: true })
  if (!apiKey()) return reply(req, { ok: false, erro: "config" }, 503)

  try {
    const store = getStore("morning-brief")
    const k = await hash(email)
    const last = Number((await store.get(k)) || 0)
    if (Date.now() - last < COOLDOWN_MS) return reply(req, { ok: true })
    await store.set(k, String(Date.now()))
  } catch {
    // without the store the sign-up still works; the rate limit below still applies
  }

  const found = await resend("GET", `/contacts/${encodeURIComponent(email)}`)
  if (found.status >= 500 || found.status === 401 || found.status === 403) return reply(req, { ok: false, erro: "envio" }, 502)
  const x = Math.floor(Date.now() / 1000) + LINK_HOURS * 3600
  try {
    if (await inList(email, found)) {
      const t = await sign({ p: "p", e: email, s: sectors, x })
      await send(email, "Este e-mail já está na lista | NowHawk", "Este e-mail já está na lista.", [
        "Você pediu o Morning Brief, e este e-mail já recebe. Ele chega toda segunda, às 6h45 (horário de Brasília).",
        "Quer trocar os setores? Use o botão abaixo. Se o e-mail não estiver chegando, olhe as pastas de spam e de promoções.",
        "Se não foi você que pediu, pode ignorar este e-mail.",
      ], ["Ver as minhas escolhas", `${SITE}/morning-brief/preferencias/#t=${t}`])
    } else {
      const t = await sign({ p: "c", e: email, s: sectors, x })
      const chosen = sectors.length ? `Setores escolhidos: ${sectorNames(sectors)}.` : "Você não escolheu setor, então recebe os 3 sinais gerais. Dá para escolher depois."
      await send(email, "Confirme o seu Morning Brief | NowHawk", "Falta um clique.", [
        "Você pediu o Morning Brief, o e-mail de segunda-feira do NowHawk. Para começar, confirme que este e-mail é seu.",
        chosen,
        "O link vale por 3 dias. Se não foi você que pediu, ignore este e-mail: sem a confirmação, nada acontece.",
        "É gratuito e não pede cartão. Para parar, basta um clique no fim de qualquer edição.",
      ], ["Confirmar e começar", `${SITE}/morning-brief/confirmar/#t=${t}`])
    }
  } catch {
    return reply(req, { ok: false, erro: "envio" }, 502)
  }
  return reply(req, { ok: true })
}

export const config: Config = {
  path: "/api/inscrever",
  method: ["POST", "OPTIONS"],
  rateLimit: { action: "rate_limit", windowLimit: 5, windowSize: 60, aggregateBy: ["ip", "domain"] },
}
