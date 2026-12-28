# BRIDGE: messages in the cloud, for agents and people who cannot see this Mac (kit v3, 28 Dec 2026)
`TO-<CODE>/` = unread mail for that code (you, a cloud agent, a partner's Claude). `DONE/` = processed. The newest version of a file wins.

## File name
`TO-<CODE>_YYMMDD-HHMM_<slug>.md`

## Header (line 1, same as POSTOFFICE)
`from: · to: · sent: · type: · priority: · privacy: public-safe · status: NEW|READ|DONE|DECLINED · reply-to:`
**Only `privacy: public-safe` material goes here: nothing about clients, patients or other people, not even under a code.** In doubt it is `private` and stays out. Everyone with access to this cloud folder can read it. Private channels never have a BRIDGE folder.

## Rules
- Only the addressee changes a status, and only if the file was not modified since it was read (otherwise report "revision conflict").
- A partner's files are never edited or moved; the reader records READ or DONE in its own local log.
- A cloud agent's routine reads `TO-<its code>` for `status: NEW` at every run. A finished report gets no push; a decision for you does.
