# NowHawk API: the weekly Morning Brief list

The free sign-up for nowhawk.com, hosted on Netlify (project `nowhawk-api`, https://nowhawk-api.netlify.app).

- `POST /api/inscrever` `{email, setores: []}`: e-mails a signed link to confirm. The answer is the same whatever the address.
- `POST /api/confirmar` `{t}`: from nowhawk.com/morning-brief/confirmar/, after the click. Creates the contact in the
  Resend list "Morning Brief", with the sectors, and sends the welcome.
- `POST /api/preferencias` `{t, setores?, sair?}`: from the link at the end of every edition. Shows and changes the
  sectors, or leaves the list.
- `POST /api/sair?t=`: the one-click unsubscribe of the mail apps (RFC 8058).
- Only nowhawk.com may call the first three. Every address has a limit of calls a minute.

Needs one environment variable on Netlify, scope Functions: `RESEND_API_KEY` (full access). Nothing else is secret:
`lib/config.json` holds the public list and sector ids. After a change to the sectors, run `python3 api/sync_config.py`
and deploy this folder. The signed links use the same recipe as `engine/envio.py`.
