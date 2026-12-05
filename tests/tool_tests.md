# Tool tests

Phase 1 passes only when every tool below passes or has a written fallback.

| Tool | Test | Date | Result | Notes |
|---|---|---|---|---|
| Google Drive and Sheets | Create folders and the Master; write and format tabs | 2026-12-04 | Pass | Drive account tariq.gooro@gmail.com |
| Composio Instagram @tariqgooro | Posts with views, reach, saves, shares | 2026-12-04 | Pass | Posts from before the business account switch have no insights; use a since date |
| Composio Instagram @intelliconnect_systems | Same | 2026-12-04 | Pass | |
| Composio Instagram @intelliconnectsystems | Same | 2026-12-04 | Pass | Retired handle |
| Composio Facebook | Page posts with views for both pages | 2026-12-04 | Pass | Unique viewer metric returns 0; use views |
| Composio YouTube | Per video analytics, both channels | 2026-12-04 | Pass | Video details call hit the daily Data API quota |
| Composio LinkedIn | Company page and share stats | 2026-12-04 | Fail | 403, missing admin scope. Reconnect needed |
| LinkedIn personal post stats | Manual export | | Pending | No API route |
| TikTok | Manual export | | Pending | No connector |
| Search Console via Composio | Queries for sc-domain:intelliconnect.ae | 2026-12-04 | Pass | |
| Meta Ads connector | Account spend for November | 2026-12-04 | Pass | |
| Firecrawl | Trend and competitor search | | Pending | Step 5 |
| Zoho Calendar | Event in the Marketing calendar | | Pending | Step 7 |
| Zoho Social | Schedule one founder and one company post | | Pending | Reconnect company Instagram first |
| WordPress | Save a blog draft | | Pending | Step 7 |
| Zoho Mail | Gate email and reply | | Pending | Step 7 |
