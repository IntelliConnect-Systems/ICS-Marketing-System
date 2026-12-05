# Tool tests

Phase 1 passes only when every tool below passes or has a written fallback.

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
| WordPress | Save a blog draft | 2026-12-05 | No route yet | Rechecked 5 Dec: Hostinger connector manages installs, files and databases only, no post endpoints; Composio has no WordPress toolkit; no WordPress application password set up. Site build used Hostinger file uploads to staging, never post creation. Options: Google Doc handoff, browser drafting in WP admin, or a WordPress connector Tariq sets up |
| Zoho Mail | Gate email and reply | 2026-12-05 | Send: Pass; reply: pending | Gate 1 email sent from tariq.gooro@intelliconnect.ae |
