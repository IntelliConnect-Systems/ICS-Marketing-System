# Tool tests

Rollout 1 passes only when every tool below passes or has a written fallback.

| Tool | Test | Date | Result | Notes |
|---|---|---|---|---|
| Google Drive and Sheets | Create folders and the Master; write and format tabs; upload export files | 2026-12-05 | Pass | Drive account tariq.gooro@gmail.com |
| Composio Instagram @tariqgooro | Posts with views, reach, saves, shares | 2026-12-04 | Pass | Posts from before the business account switch have no insights; use a since date |
| Composio Instagram @intelliconnect_systems | Same | 2026-12-04 | Pass | |
| Composio Instagram @intelliconnectsystems | Same | 2026-12-04 | Pass | Retired handle |
| Composio Facebook | Page posts with views for both pages | 2026-12-04 | Pass | Unique viewer metric returns 0; use views |
| Composio YouTube | Per video analytics, both channels | 2026-12-05 | Pass | Video titles work for the founder channel; the company channel's Data API quota ran out |
| Composio LinkedIn | Company page and share stats | 2026-12-04 | Fail | 403, missing admin scope. Reconnect needed |
| LinkedIn personal post stats | Composio LinkedIn memberCreatorPostAnalytics | 2026-12-05 | Fail | 403: needs r_member_postAnalytics, which comes with the Community Management API app. Manual export until approved |
| TikTok | TikTok Studio export, both accounts | 2026-12-05 | Pass | Composio TikTok deferred by Tariq; follower demographics empty under 100 followers |
| Search Console via Composio | Queries for sc-domain:intelliconnect.ae | 2026-12-04 | Pass | |
| Meta Ads connector | Account spend for November | 2026-12-04 | Pass | |
| Firecrawl | Trend and competitor search | 2026-12-05 | Pass | Instagram reel scrape costs 10 credits each |
| Zoho Bigin | Deals by lead source for Sep to Nov | 2026-12-05 | Pass | |
| Zoho Calendar | Event in the Marketing calendar | 2026-12-05 | Pass | Added "Gate 2: January structure lock" (14 Dec, all day) with caluid group_950061712; Zoho returned caluid 7c83937387b5426096afe57bbe937fc1 in space 950061712. Tariq confirmed it shows in the Marketing calendar |
| Zoho Social | Schedule one founder and one company post | | Deferred to step 12 | Test with the first real January posts after Gate 4, instead of dummy posts; Company brand channels all token_active on 2026-12-05 (Facebook, X, LinkedIn page, Instagram, Google Business, YouTube, TikTok, WhatsApp) |
| WordPress | Save a blog draft | 2026-12-05 | Pass | AI Engine plugin (Meow Apps) MCP server on live intelliconnect.ae, claude.ai custom connector "Intelliconnect_MCP" via OAuth as Editor user claude.marketing. Tested: create draft (post 276), edit content, set category, add comment and threaded reply, undo via mcp_undo_change. Note: MCP comments post with a blank author name |
| Zoho Mail | Gate email and reply | 2026-12-05 | Send: Pass; reply: pending | Gate 1 email sent from tariq.gooro@intelliconnect.ae |

## Zoho Mail approval loop (6 Dec 2026): Pass

- Sent "[ICS Marketing] Approval: TEST month plan #APR-TEST-01" from tariq.gooro@intelliconnect.ae to itself with ZohoMail_send_mail.
- Tariq replied from his mail app. The reply was stuck in his outbox for about 10 minutes, then arrived.
- list_mails (includeSent true) returned the reply in the Inbox (folder 2993986000000008014) and two copies in Sent, all on the original threadId.
- Reply text read: "Okay to proceed." Read as approval with no changes.
- Rules for the agent: find replies by the subject tag and threadId; use the Inbox copy and ignore Sent copies; read plain language ("okay to proceed", "yes", "approved") as approval; treat any other lines as change requests; confirm back what was applied; if nothing arrives, remind once and never assume approval.

## Dedicated sender and folder (6 Dec 2026): Pass

- Sender marketing.system@intelliconnect.ae (alias on tariq.gooro@ mailbox) works through ZohoMail_send_mail with display name "ICS Marketing System" and Reply To marketing.system@.
- Zoho filter (sender contains marketing.system@ or subject contains [ICS Marketing]) moves mail to the ICS Marketing folder, folderId 2993986000000535003. First test stayed in the Inbox until Tariq fixed the rule; second test (APR-TEST-03) landed in the folder directly.
- Agent rule: list_mails with folderId 2993986000000535003 to find replies; ignore the Sent copies (folder 2993986000000008022).

## Telegram approval loop (6 Dec 2026): Pass, then parked (D41)

Superseded the same evening: Telegram is notifications only until Rollout 2. The n8n listener now receives all updates through a webhook, so TELEGRAM_GET_UPDATES polling no longer works and the rules below are kept for reference only. Instant reply test APR-TEST-05 through n8n passed (tap, change prompt, typed change logged in the n8n data table) before the switch.


- Bot @ics_marketing_system_bot (id 9034657884), connected in Composio as account telegram_exempt-dorm. The token lives in Composio only.
- Locked to Tariq: chat ID 5850682834 (@tgooro). Act only on updates whose from.id is 5850682834; ignore all others.
- Sent APR-TEST-04 with inline buttons (callback_data "<ID>|approve" and "<ID>|change"). Tariq tapped Approve, Change, Approve. TELEGRAM_GET_UPDATES returned all three as callback_query updates, in order.
- No server runs between agent runs, so a tap shows a loading spinner and nothing happens until the next run reads it. Tell Tariq this; instant feedback needs the always on service (n8n on the VPS, later).
- Rules for the agent:
  1. Read with TELEGRAM_GET_UPDATES using the stored offset (last update_id + 1). Store the new offset after each run. Next offset after this test: 408009839. Only one poller at a time.
  2. Latest action per ID wins. A Change tap means wait for a typed message from Tariq after that tap; apply it as the change.
  3. After reading, edit the original message to show the result and remove the buttons (TELEGRAM_EDIT_MESSAGE with an empty inline_keyboard), then send a short confirmation.
  4. Updates are kept by Telegram for 24 hours only. The agent must run at least once a day while an approval is open, or fall back to email.
  5. Email (marketing.system@) stays the fallback and the record for month plan approvals.
