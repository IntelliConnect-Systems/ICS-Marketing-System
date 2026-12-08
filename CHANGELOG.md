# Changelog

## 2026-12-08 (posting tasks, D42)

- Created Zoho Projects "ICS Content Posting" with task list December 2026: A1 and A2 carousels and reels D01 to D08, each dated, timed and linked. CLAUDE.md, the distribution spec and decisions updated.

## 2026-12-08 (Instagram carousels)

- Gap fixed: the article carousels had no slides, only 16:9 article graphics. Built 4:5 carousels for A1 (6 slides) and A2 (5 slides) from side_batches/2026_12/carousels/build.py, uploaded with caption files to Drive 05 Side Batches, linked in Distribution rows DS-2612-05 and DS-2612-13. Spec updated so every article gets a built 4:5 carousel.

## 2026-12-08 (article cadence confirmed)

- A1 published 10:00 by WordPress schedule, company reshares 11:00 by Zoho Social. Tariq confirmed the cadence; article_distribution.md timing rules marked confirmed.

## 2026-12-06 (D41 Telegram notifications only)

- Decision D41: Telegram for notifications only, email the official approval channel until Rollout 2. n8n listener switched to point every reply to email. CLAUDE.md, tool tests and n8n README updated.

## 2026-12-06 (n8n listener live build)

- Built "ICS Marketing bot listener" (IVmuy5W8N6jz5jRy) directly in n8n through the MCP, logging to the n8n data table ics_marketing_approvals. Tariq added the Telegram credential; workflow published the same evening. Test approval APR-TEST-05 sent; Composio getUpdates polling no longer applies.

## 2026-12-06 (n8n listener)

- Added the Approvals tab to the Master and the n8n workflow agent/n8n/ics_marketing_bot_listener.json for instant bot replies. Waiting for Tariq to import, add credentials and activate.

## 2026-12-06 (Telegram bot)

- Telegram approval bot set up and tested through Composio (@ics_marketing_system_bot, locked to Tariq's chat). Buttons and replies read on each run; rules in tests/tool_tests.md.

## 2026-12-06 (sender address)

- Approval emails now send from marketing.system@intelliconnect.ae and land in the ICS Marketing folder through a Zoho filter (tested, APR-TEST-03). CLAUDE.md approvals line updated.

## 2026-12-06 (email approval test)

- Email approval loop tested and passed: Claude sends from Zoho Mail and reads Tariq's reply by subject tag and thread. Rules recorded in tests/tool_tests.md.

## 2026-12-06 (decisions D40)

- Recorded D40. Removed the two December Instagram carousels from Zoho Social (Tariq posts them); Distribution rows DS-2612-05 and 13 set to Manual (Tariq posts). Zoho Mail read access confirmed with list_mails; reply reading test proposed.

## 2026-12-06 (process map)

- Wrote the full process map with owners today and in the target state, automation readiness per step, recommended automation order, gaps and open decisions, as a Claude doc for Tariq's review.

## 2026-12-06 (reshares scheduled)

- Tariq approved the December reshares. 12 rows scheduled in Zoho Social (8 Zoho posts), 4 X rows cancelled after the connector's bot warning. Distribution tab updated with statuses and Zoho IDs. Connector limits added to the distribution spec.

## 2026-12-06 (distribution)

- Added the Distribution tab to the Master sheet and the article distribution spec (D38). December reshares DS-2612-01 to 16 written and awaiting Tariq's approval. D39 records the image approach.

## 2026-12-06 (scheduled)

- Tariq approved: A1 (post 278) scheduled for Tue 8 Dec 10:00 and A2 (post 279) for Fri 18 Dec 10:00, Dubai time. Both added to the Marketing calendar.

## 2026-12-06 (A2 images)

- A2 (draft 279): GPT Image 2.6 featured image via HeyGen (media 295), 3 dark style graphics (media 296, 297, 298), Sources section with UAE Consumer Protection Law, u.ae consumer protection page and ETSI EN 303 645. Both December articles now wait for Tariq's review and publish.

## 2026-12-06

- A1 (draft 278): featured image replaced with GPT Image 2.6 via HeyGen (media 288). Graphics redone in a dark brand style with circuit texture, graphic 1 as an illustrated villa cross section (media 289, 290, 291). Wordmark now reads IntelliConnect Systems. Templates base2.css and g1v2 to g3v2 are the standard for article graphics.

## 2026-12-05 (A1 images)

- Article A1 (WordPress draft 278): Canva AI featured image (media 287, labelled AI generated, not client work), 3 brand graphics built in HTML and rendered (media 280, 281, 282), Sources section with 4 verified links (NIST, TP-Link, eero, FBI). Graphic sources kept in side_batches/2026_12/images. A2 waits for Tariq's approval of the look.

## 2026-12-05 (late)

- Founder Content Dec 2026, 2 Raw & Briefs: created one subfolder per reel (D01_wifi to D08_handover_pack) and moved each editor brief into its folder. Raw footage goes into the same subfolder. D35 updated so January follows the same layout.

## 2026-12-05 (December production files)

- On Tariq's instruction, the December items in the TG Editor Tracker (NC series) were replaced with D01 to D08; old rows backed up in side_batches/2026_12.
- Uploaded 8 teleprompter files, 8 editor briefs and 8 posting sets to Founder Content / Dec 2026 (folder was empty, nothing overwritten).

## 2026-12-05 (Script style v2)

- December scripts v2 saved after Tariq's edits plus four fixes. Teleprompter files, editor briefs and posting sets generated, not yet uploaded.
- January scripts v2 with the same style (D37); Plan tab and Gate 3 task now link to v2. knowledge/rules.md gains reel script rules.
- Found the TG Editor Tracker lists unposted pieces (TG-025 to TG-036 in revisions or with the editor) and a planned NC series for December. Several overlap with December and January topics. Raised with Tariq before uploading anything to the shared Founder Content folder.

## 2026-12-05 (December side batch)

- December side batch created: 8 reel scripts (Drive doc), 2 articles as WordPress drafts 278 and 279, image prompts doc. Copies in side_batches/2026_12.
- Decisions D33 to D36: review method, article images, Founder Content folder structure, side batch scope.
- Zoho Projects: review tasks added for January batches 2 and 3.

## 2026-12-05 (Phases and tracker)

- Terminology: monthly cycle is Phase 1 to 4; build stages are Rollout 1 and 2 (D30). Docs updated; decision log keeps original wording.
- Zoho Projects "ICS Marketing System" created with Rollout steps R01 to R16 and January Phases 1 to 4 (D31).
- January back on schedule: Gate 3 16 Dec, recording 17 to 19 Dec (D32). Calendar entries added; two old entries (Gate 3 on 9 Dec, recording week 7 to 13 Dec) could not be deleted by API.

## 2026-12-05 (Scripts)

- FV01 to FV08 scripts drafted for Gate 3; Google Doc in 2027_01 4 Production; Plan rows set to Draft ready with script links.
- WordPress test post 276 moved to the trash after Tariq approved in AI Engine.

## 2026-12-05 (Gate 2)

- Gate 2 locked (D28). Plan slots confirmed. Control B24 recording week set.
- Marketing calendar filled: 5 cycle dates plus every January piece. Steps 8 and 10 done.

## 2026-12-05 (Month Structure)

- January Month Structure built in the Plan tab: 35 pieces across FV, CS, FL, CL, WB, GB, SE, PD. Control B21 set to themes T1 to T4. Gate 2 pack in months/2027_01/gate_2.md.
- WordPress test draft 276 trash request waits on Tariq approval in AI Engine.

## 2026-12-05 (WordPress)

- Tariq installed AI Engine on live and connected it to claude.ai as an Editor user. WordPress draft test passed. Decision D27 added.

## 2026-12-05 (later)

- Zoho Calendar test marked Pass after Tariq confirmed the Marketing calendar event.
- WordPress access rechecked: no post creation route in any connector. Route choice sent to Tariq.

## 2026-12-05

- Tariq created the Marketing calendar (group 950061712). First event added: Gate 2 on 14 Dec.

- Step 7 started: Zoho Calendar connector cannot create calendars; no WordPress post route in the current connectors; Zoho Social test moved to step 12.

- Gate 1 passed: Tariq replied "ok". Decisions D18 to D26 recorded; Gate 1 publishing rules added to rules.md; Recommendations tab marked Approved.

- Gate 1 pack written (`months/2027_01/gate_1.md`), emailed to Tariq, and logged in the Recommendations tab: themes T1 to T4 and decisions G1 to G9.

- Added Tariq's personal LinkedIn analytics (12 posts) to the Review tab; export saved to the 1 Review folder. Step 4 closed.

- Step 3 closed except LinkedIn. Verified all company channels active in Zoho Social. Personal LinkedIn analytics tested through Composio: blocked (needs r_member_postAnalytics from the pending LinkedIn app). TikTok Composio connection deferred.

- Added company TikTok (9 videos, September) to the Review tab; 3 export files saved to the 1 Review folder.

- Added founder TikTok (6 videos) and company LinkedIn (20 posts) to the Review tab from Tariq's exports; exports saved in 02 Months › 2027_01 January › 1 Review. Two research rows added (LinkedIn competitor benchmark, page audience).

- D16 editor turnaround 2 to 4 days; D17 Organic Social lead source. LinkedIn company access waits on LinkedIn app approval. TikTok connection started in Composio, replacing the manual export if it completes.

- Repo moved from tariqgooro to the IntelliConnect-Systems organisation: https://github.com/IntelliConnect-Systems/ics-marketing-system

- Step 4: founder YouTube titles added to the Review tab; Bigin leads by source for Sep to Nov added to the review summary (43 of 48 from Meta ads, none credited to organic social).
- Step 5 first pass: 13 research findings written to the Research tab (Firecrawl, Search Console, Bigin).

- Created this repo as the source of truth (D15). Seeded `CLAUDE.md`, `STATUS.md`, `docs/plan.md` (from plan v2), `docs/decisions.md`, knowledge files, the Sep to Nov review summary and tool test results.
- Review window set to 1 Sep to 30 Nov 2026 (D14). 129 posts written to the Review tab of the Master.

## 2026-12-04

- Plan v2 written: two phases, four week cycle one month ahead, Composio analytics, lean company mode, Zoho Marketing calendar, Google Sheets Master.
- Created the Drive folder "IntelliConnect Marketing System" with 01 Knowledge, 02 Months (2027_01 January with five subfolders), 03 Runbook, 04 Tool Tests, and the 00 Marketing Master with seven tabs.
- Data access checked across Instagram, Facebook, YouTube, Meta Ads, Search Console. LinkedIn blocked on admin scope.
