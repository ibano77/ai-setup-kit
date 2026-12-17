# BRIDGE — cloud mail for agents and people who cannot see this Mac (kit v1b)
`TO-<CODE>/` = unread mail for that code (a cloud agent, a partner's Claude, the user). `DONE/` = processed. Newest version of a file wins.

## File name
`TO-<CODE>_YYMMDD-HHMM_<slug>.md`

## Header (line 1) — same as POSTOFFICE
`from: · to: · sent: · type: · priority: · privacy: public-safe · status: NEW|READ|DONE|DECLINED · reply-to:`
Only `privacy: public-safe` material may be placed here. Private channels never have a BRIDGE folder.

## Rules
- Status is changed only by the addressee, and only if the file was not modified since it was read (otherwise report "revision conflict").
- Files owned by a partner are never edited; the reader records READ/DONE in its own local log.
- A cloud agent's routine reads `TO-<its code>` for `status: NEW` at every run; routine DONE reports get no push, decisions for the user do.
