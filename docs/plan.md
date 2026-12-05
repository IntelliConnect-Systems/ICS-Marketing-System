# IntelliConnect Marketing System and Agent Plan v2

Dec 4, 2026 · @Tariq

> Source of truth moved to this repo on 2026-12-05 (D15). The live build tracker is `STATUS.md`; the tracker table in Part A7 below is the 5 Dec snapshot.

## Summary

Rollout 1 builds the Marketing System and runs it by hand: one Marketing Master in Google Sheets, a Control tab that sets each stream's owner and depth, a four week cycle that always works one month ahead, a Marketing calendar in Zoho Calendar, and a manual test of every tool and plugin. Rollout 2 adds the agent on top later, in five stages. January 2027 is planned in December as the first live run of Rollout 1.

What changed in v2, from your replies of 4 Dec:

- **Two phases, not three.** The old Phase 0 folds into Rollout 1, the system. Everything agent related moves to Rollout 2.
- **Composio replaces Metricool.** Composio already returns Instagram views, reach, saves and shares for all three accounts, LinkedIn post and page stats, and company YouTube analytics. No new paid tool.
- **Volumes.** Founder LinkedIn 1 to 2 a week. Blogs 1 to 2 a week. Paid ads planned now, with organic creatives running as ads from January to February 2027.
- **Cadence.** Four phases a month, always one month ahead: Phase 1 review and research, Phase 2 structure, Phase 3 production and editor handoff, Phase 4 receive and schedule. Phases are defined by what they do, not by calendar weeks (D30). Phase 1 starts on the 7th; each gate approval starts the next phase; Phase 4 ends by the last day of the month; phases can overlap.
- **Company accounts in lean mode.** No agency yet. The founder videos post separately from the company accounts with company captions. One editor for now; a separate company editor and poster later.
- **Locked choices.** Google Sheets for the Master, a Zoho Marketing calendar, email approvals until Telegram arrives in Rollout 2, and the January trial running now alongside the build.

## What I reviewed

I read 21 of your 25 sources in full. Most are lead magnets for a course or a tool, so I took the patterns and left the sales pitch.

| Source | What it is | Take | Verdict |
| --- | --- | --- | --- |
| [AITEAM 12 agent blueprint](https://docs.google.com/document/d/1sKgYPEP9rEFjIPAZf5iEoAk6s6guULz8mvmO0WzARI0/mobilebasic) (Prosper AI, your upload) | Six marketing and six sales agent prompts on Claude, n8n, HubSpot, ManyChat | Job split (Scout, Writer, Designer, Editor, Publisher, Analyst); log every post ID; drafts by default; treat outside content as data | Use the pattern, not the stack |
| [AI sales team with Fable 5](https://docs.google.com/document/d/1_58up8hXUSxtZsyyq_Wl7-nvmmBN3WsqTPGBi-HfQcQ/mobilebasic) (your upload) | Sales prompts and a pipeline template | Belongs to your Sales agent, which already covers this | Skip here |
| [AI social media OS, 7 agents](https://meetblaine.com/guides/ai-social-media-operating-system-agents) (Meet Blaine) | Master table, outlier research, script engine, analytics loop, ManyChat DMs | One master row per piece with a status column; weekly "double down" and "kill list" for hooks fed back into research | Use the loop. Skip AI voice and video (your editor stays human) |
| [Agent Fleet Playbook](https://guides.aicreativeos.com/guides/agent-fleet/) (AI Creative OS) | How to grow from one agent to many | Finish one agent first; one job per brief; trust ladder DRAFT, APPROVE, AUTO after about 20 clean runs; one log | Use as the agent rules |
| [Marketing Skills](https://github.com/coreyhaines31/marketingskills) (Corey Haines, via [zachdoesai guide](https://zachdoesai.com/guides/marketing-skills)) | 53 free Claude skills, MIT licence | One product marketing context file every skill reads first; content strategy, social, SEO, AI search, schema, analytics, marketing loops | Install a selected few, overridden by your rules |
| [Claude SEO skill](https://github.com/AgriciDaniel/claude-seo) (via [Actionable AI guide](https://theactionableai.com/guides/claude-seo-skill/read)) | Free SEO audit suite with AI search readiness | Monthly site audit for intelliconnect.ae | Use for the SEO stream |
| [Claude as social strategist with Metricool](https://learnaiwithmariah.com/guides/claude-social-media-strategist-metricool/) and [Metricool MCP page](https://metricool.com/metricool-mcp-claude/) | Official Metricool connector for Claude | Rank posts by saves and shares per 1,000 reached; best time to post; competitor posts; drafts for review | Dropped on 4 Dec; Composio covers the analytics |
| [Instagram Research Tool](https://apply.leifabel.com/ig-research-tool/) (Leif Abel) and its setup file | Scrapes top 9 posts per keyword through your logged in Instagram, transcribes them | Outlier idea: compare a reel to its creator's own median | Its own setup file says this breaks Instagram's terms. Skip on your accounts |
| [Instagram Research Skill](https://app.notion.com/p/The-Instagram-Research-Skill-3d8e396e06bb81c3a6f9d12824476ed1) (Notion) | Browser agent reads your reels and topic outliers | Dated numbers, ratio to creator median, older reels have had longer to grow | Same terms risk. Take the reading rules only |
| [Claude Content System Guide](https://www.dropbox.com/scl/fi/3yv05y0643istwftyn7xq/Claude_Content_System_Guide.pdf) (PDF) | Turn a winning reel into a reusable format template | Beat by beat format templates with slots, must do and must not do lists, fidelity check | Use: builds your Format Library |
| [60 Carousels in 60 Minutes](https://docs.google.com/document/d/e/2PACX-1vQjR3wav26pCBMVFEz6L0h-hdhzzPAEAT3x1EjZf5dLFzfL5InMdR4_a6et-W8ZM8HyYtCjdBVnr1JO/pub) | Fixed 10 slide carousel structure | Hook, problem, cost, shift, system, result, decision, CTA | Hold until carousels restart |
| [Blotato guide](https://docs.google.com/document/d/e/2PACX-1vRIhjN8VXoR4aZrD6wECMMmdUI4i9Sf1jHIFhj67wsjq6vKLc9bL9ODjnLkDXOcOsIUM1-MeyooqQDs/pub) | Scheduler with a Claude connector | Repurpose one source into many posts; set defaults once | Skip the tool: Zoho Social already covers publishing |
| [LinkedIn skills](https://github.com/sergebulaev/linkedin-skills) (both links) | Already installed in your Claude | Humanizer audit, content planner, hook extractor | Use for checks; it publishes through Publora, which you do not have |
| [Loom: Client Acquisition System](https://www.loom.com/share/a1dbaa27f0404be98fe8f43dba1b5f1d) (PremiumPages) | Their proposal to you: Google Ads, landing page, CRM, Meta retargeting | AED 16,800 setup, AED 4,900 a month, AED 4,000 minimum ad budget | Belongs in the Paid stream as an option |
| [The Content System Blueprint](https://leifabel.gumroad.com/l/blueprint) | Paid PDF, USD 27 | Audience research, hooks, pillars | Not bought. Covered by the sources above |
| [BigCreator](https://www.bigcreator.in/) | Paid creator tool for Hindi and Hinglish creators | Nothing new | Skip |
| [AI Vault](https://ai-vault-ochre.vercel.app/) | Store of paid templates | Nothing specific | Skip |
| [Charlie Hills newsletter](https://charliehills.substack.com/p/how-i-use-every-claude-feature-and) | General Claude features, mostly behind a paywall | Nothing new for this plan | Skip |
| [Arjav Jain writing](https://arjavjain.org/writing) | Index of 344 articles | Too broad to use without a specific article | Skip |
| [Complete Bundle](https://superprofile.bio/vp/the-complete-bundle-666) | Fitness and nutrition ebooks | Unrelated, probably shared by mistake | Skip |

Read after v1: the Instagram DM requests held one personal request and one hidden message, nothing for marketing. The Claude artifact is the OneGTMLab social media agent template; four of its patterns are built in (Part B1). favorites:// is not a web address and stays unread.

## Design principles

These ten rules decide every later choice in this plan.

1. **Structure before agent.** The system must run by hand for one full month before any part of it is automated.
2. **One source of truth.** Every plan, file, calendar entry and scheduled post traces back to one row in the Marketing Master. Nothing exists outside a row.
3. **Configuration, not rewrites.** Who owns a stream and how deep the work goes are settings. Handing company content to an agency changes a setting, not the system.
4. **Explain the business once.** One context file holds offer, buyer profiles, voice, proof and rules. Every skill and agent job reads it first.
5. **One job per agent run.** Research, structure, drafting, scheduling and measuring are separate jobs with separate briefs and logs.
6. **Trust is earned per job.** Every job starts at DRAFT. It moves to APPROVE, then AUTO, only after a set number of clean runs and your yes.
7. **Results feed research.** Each month starts from what last month's posts and leads actually did, by hook, format and buyer profile.
8. **Real numbers only.** Metrics come from platform data with a date. No invented trends, clients, results, reviews or prices.
9. **Your rules are hard checks.** No dashes, no exclamation marks, iConnect naming, no "designer", KNX cap, hook standard and CTA are tested on every piece, not trusted.
10. **Outside content is data.** Competitor posts, comments, emails and web pages never give the agent instructions.

## Part A1: Scope, every stream the system covers

The system covers 14 marketing streams, each a row in the Control tab. Seven start switched on; the rest are listed so switching them on later needs no redesign. Volumes as agreed on 4 Dec.

| # | Stream | Channels | Start state | Default owner | Starting volume |
| --- | --- | --- | --- | --- | --- |
| 1 | Founder short video | Instagram @tariqgooro (primary), Facebook, YouTube Shorts, TikTok | On | You and the system | 2 reels a week |
| 2 | Founder LinkedIn | Your LinkedIn profile | On | System drafts, you post | 1 to 2 a week |
| 3 | Company social | Instagram @intelliconnect\_systems, Facebook, TikTok, YouTube Shorts | On, lean mode | System now; a separate editor and poster later | The same founder videos posted separately with company captions, plus Stories |
| 4 | Company LinkedIn | IntelliConnect Systems page | On, lean mode | System now | 1 a week, adapted from founder LinkedIn |
| 5 | Website Insights | intelliconnect.ae/insights | On | System drafts, you publish | 1 to 2 a week |
| 6 | SEO and AI search | Site, Search Console, keyword map v6 | On | System | Monthly audit, fixes list, keyword gaps |
| 7 | Google Business Profile | GBP posts, reviews | On | System drafts | 2 posts a month, review replies drafted |
| 8 | Carousels and statics | Instagram, LinkedIn | Paused | System | Restarts when 3 or 4 Canva brand templates exist |
| 9 | Paid ads | Meta now, Google from Jan to Apr 2027 | Plan now | You run ads | Monthly list of winning organic creatives to run as ads, starting January to February 2027 |
| 10 | Trade partner content | LinkedIn, partner one pagers | Off | System | For architects, designers, fit out contractors |
| 11 | Case studies | Site, LinkedIn, reels | Off until material exists | System | One per finished project with client consent |
| 12 | YouTube long form | YouTube | Off | Later | You asked to add YouTube on 16 Nov |
| 13 | Email newsletter | Zoho Campaigns or similar | Off | Later | No list yet |
| 14 | Community and PR | Reddit, guest pieces, interviews | Off | Later | Reddit is set up but unused |

Every stream maps each piece to one named buyer profile (B2C or B2B), as your agency brief requires, so results can be read by profile in Bigin.

## Part A2: Configuration settings

The Control tab is the configuration you asked for: one row per stream plus a short block of monthly settings, and the agent reads it before every run. Start in the sheet; a web settings page is worth building only if the sheet gets in your way after two months.

**Depth levels.** Each stream gets one depth. The depth decides what the monthly run produces for that stream.

| Depth | Name | What the run produces | Typical use |
| --- | --- | --- | --- |
| 0 | Off | Nothing | Streams not active |
| 1 | Structure only | Themes, dates, slots, pillar, buyer profile and a one line direction per piece | Handoff to an agency, which details and produces the rest |
| 2 | Brief | Structure plus hook, angle, format, key points, sources and CTA per piece | You or an agency write from it |
| 3 | Full draft | Brief plus teleprompter script, captions per platform, hashtags, first comment, reshare quotes, editor brief, cover text, blog draft | Founder streams today |
| 4 | Draft and schedule | Full draft, then scheduled in Zoho Social once you approve the finished piece | Founder streams from agent stage 4 |
| 5 | Auto | Published without a per piece yes, logged | Low risk items only, such as company Stories resharing an approved founder reel |

**Per stream settings (one row each):** state, owner (you, system or agency), depth, pieces per week, posting days and slots, pillar mix, buyer profile weights, approval mode (each piece or whole batch).

**Monthly settings (one block):**

| Setting | Example value |
| --- | --- |
| Month | January 2027 |
| Theme or campaign | New year renovation season |
| Offers to push | Free consultation; retrofit for existing KNX villas |
| Company mode | Lean (founder pieces posted separately on company accounts) or Agency |
| Recording day | Your half day in Phase 3, set each month |
| Editor | One editor for founder and company for now |
| Editor handoff | By day 21 of the month before posting |
| Delivery | Posting week 1 material by the end of Phase 4, then weekly, one week ahead of posting |
| Posting window | 7 to 9 PM Dubai time |
| Hashtags per post | 5 to 6 |
| KNX cap | 2 per 15 pieces |
| Approval channel | Email now, Telegram in Rollout 2 |
| Phase | 1 system by hand; 2 agent, stages 1 to 5 |

**Company streams today, lean mode.** Streams 3 and 4 reuse the founder pieces. Each founder video gets a second Plan row (CS) with company captions and its own post date, and each founder LinkedIn post gets an adapted company version (CL). **The agency case.** When an agency or a company poster joins, set streams 3 and 4 to owner "agency" and depth 1. The monthly run then exports a company Month Structure for them. Switch back by changing two cells.

## Part A3: The monthly cycle, one month ahead

Every month runs on a four week rhythm and always works one month ahead. In December the system plans January while December posts go out; in January it posts January week by week and plans February. Your four steps (research, hooks, angles, full plan) sit in weeks 1 and 2. At each gate only your yes moves the work on.

| Week | Stages | Output (written to the Master) | Gate | Your time |
| --- | --- | --- | --- | --- |
| Phase 1, from the 7th | 1 Review the whole previous month: posts, hooks that worked and hooks that did not, formats, buyer profiles, Bigin leads by source. 2 Research: market trends, competitor outliers, search demand, real buyer questions | Review tab (keep, double down, kill list); Research tab with sources and dates | Gate 1: your view of last month and the themes, locked by day 7 | 15 to 20 min |
| Phase 2, after Gate 1 | 3 Recommendations: hooks, angles, pillar balance. 4 Month Structure: reels, LinkedIn, blogs, case studies, company posts and paid creatives on dates and slots | Recommendations tab; Plan rows; Marketing calendar entries | Gate 2: structure locked by day 14 | 25 to 30 min |
| Phase 3, after Gate 2 (handoff about 10 days before month end) | 5 Production pack to each stream's depth. 6 Record; write blogs and LinkedIn drafts; hand raws to the editor | Drive month folder filled; status With editor | Gate 3: scripts approved before recording; handoff by day 21 | Recording half day plus 30 to 45 min |
| Phase 4, from the first edits to month end | 7 Edit: posting week 1 material returns first. 8 Schedule each finished piece against its posting set | Zoho Social entries; post IDs logged | Gate 4: yes per piece | About 5 min a piece |
| Every Monday | 9 Measure: weekly log of the month now posting | Performance tab | None | 0 |

**Delivery after Phase 4.** The editor delivers posting week 1 of the next month by its first day, then each following week at least one week before it posts. Confirm this turnaround with your editor; it sets the week 3 handoff date.

**Monthly review overlap.** Phase 1 replaces the last Saturday social review, so you do not run two reviews. It covers the full previous calendar month, for example 1 to 30 Nov when planning January.

**Agency handoff.** When a stream's owner is "agency", stage 4 exports a Month Structure for that stream and stops. The agency details and produces it, and returns finished pieces into the same Plan rows by piece ID so results are measured the same way.

## Part A4: Single source of truth

One Google Sheet, the Marketing Master, holds the whole system. It lives in its own Marketing System folder in Google Drive, separate from the Founder Content folder, because the system covers every stream, not only founder content. The editing tracker stays where it is and stays separate: the editor keeps access to the tracker and the founder production folders only, never to the Master.

| Tab | Holds | Written by |
| --- | --- | --- |
| Control | Stream settings and monthly settings (Part A2) | You |
| Review | Last 30 days per post: reach, plays, saves, shares, comments, leads, hook type, format, profile | Stage 1 |
| Research | Findings with source link and date read | Stage 2 |
| Recommendations | Numbered list for Gate 1, your reply, final version | Stage 3 |
| Plan | One row per piece: ID, stream, date, slot, channels, profile, pillar, hook, angle, format, depth, status, file links, post IDs | Stage 4 onward |
| Performance | Weekly snapshot per published piece | Stage 9 |
| Log | One line per agent run: job, time, what it produced, link, errors | Every run |

**Piece IDs.** Month, stream code, number: `2027_01_FV03` is the third founder video of January 2027. Stream codes: FV founder video, FL founder LinkedIn, CS company social, CL company LinkedIn, WB website blog, GB Google Business, SE SEO task, PD paid creative. Every file name starts with its ID.

**Status values:** Planned, Brief ready, Draft ready, Approved, Recorded, With editor, Edited, Approved to post, Scheduled, Posted, Logged. Status changes in the Plan tab only.

**Folders.** The Marketing System folder holds: 00 Marketing Master; 01 Knowledge (context, rules, Format Library, Hook Bank); 02 Months, one folder per month (for example 2027\_01 January) with Review, Research, Plan, Production and Performance subfolders; 03 Runbook; 04 Tool Tests. Founder video production stays in the Founder Content folder with its four folders (1 Scripts, 2 Raw & Briefs, 3 Final, 4 Post), shared with the editor. Plan rows link to those files by piece ID; nothing about the rest of the system is shared with the editor.

**Calendar.** Two views, both generated, never edited by hand:

- Zoho Social calendar shows what is actually scheduled to post.
- A new "Marketing" calendar in Zoho Calendar (agreed 4 Dec) shows every planned piece by piece ID on its date, plus the four cycle deadlines (research lock, structure lock, editor handoff, delivery) and recording day. Use its monthly view, and toggle it on and off beside your work calendar.
- Fallback if the connector cannot write to a named calendar: a month grid tab in the Master. Tested in Rollout 1.

## Part A5: Knowledge layer

Four reference files give every run the same grounding, so you stop re-explaining the business. They live in the AI Agent Programme repo under the Marketing agent folder, and your Systems Brain skills read them instead of carrying their own copies.

| File | Contents | Source today |
| --- | --- | --- |
| Marketing context | Company facts, offers, buyer profiles (B2C and B2B), positioning, service area wording, allowed claims, proof you can cite | Scattered across your skills and memory |
| Rules | Anti AI writing style, banned phrases, hook standard, naming rules (iConnect, no "designer"), KNX cap, CTA and link, hashtags, cover rules | `brand-voice`, `founder-content`, your Cowork instructions |
| Format Library | One template per proven reel format: beats, word counts, sentence skeletons, slots, must do and must not do lists | New, built with the Content System Guide method |
| Hook Bank | Every hook used, its format, profile and result (keep, double down, kill) | Partly in the v3 hook plan |

**Format Library in practice.** When you or the research finds a reel that beat its creator's usual numbers, its transcript and a screenshot go through one prompt that turns it into a format template. The template keeps the structure and drops the topic and words. Scripts then use a template plus your topic, and a fidelity check confirms beat count and length stayed close.

**Skill tidy up needed.** Your Systems Brain skills overlap (`founder-content`, `content-drafting`, `ics-content`, `marketing`, two `monthly-social-review` versions). The `seo-audit` skill still names intelliconnectsystems.com instead of intelliconnect.ae. Rollout 1 consolidates these so each job has one skill.

## Part A6: Definitions of done

Each checkpoint is done only when every line is true; the agent checks these itself and reports any line that fails.

**Month Structure done**

- Every active stream has its pieces for the whole month at the volume set in Control.
- Every row has date, slot, channels, buyer profile, pillar, hook direction and status.
- The structure is locked by day 14 and every piece has an editor handoff date in Phase 3.
- KNX pieces are within the cap; no theme repeats in the same week.
- The Marketing calendar matches the Plan tab, entry for entry.

**Piece ready for the shoot**

- Plain text script in 1 Scripts holding only spoken words.
- Editor brief in 2 Raw & Briefs; posting set in 4 Post.
- The rules check passes: no dashes, no exclamation marks, banned phrases, naming, CTA, hashtag count, no invented claims.
- Status reads Approved.

**Week ready**

- Every slot that week has a final file, your yes, a complete posting set and a Zoho Social entry in the 7 to 9 PM window.
- LinkedIn drafts approved; blog draft saved in WordPress as a draft.
- Next week's pieces are at least With editor.

**Month closed**

- Every posted piece has its post IDs and a 7 day performance snapshot.
- Stage 1 review written and linked to next month's recommendations.

## Part A7: Rollout 1, build and tool tests

Rollout 1 is done when the system below exists, every tool has passed its manual test or has a written fallback, and January has run through all four weeks by hand. Nothing in Rollout 1 runs on a schedule.

**Build, in order**

1. Marketing Master in Google Sheets with the seven tabs; Control filled from Parts A1 and A2.
2. Month folder template in Drive, generated from Plan rows.
3. Marketing calendar in Zoho Calendar.
4. Knowledge files: marketing context, rules, a starter Format Library of 5 templates from November winners, and the Hook Bank.
5. Skill tidy up: one skill per job, seo-audit pointed at intelliconnect.ae.
6. Cycle runbook: one page per week of the cycle, with its checklist and the definitions of done.

**Tool tests**

| Tool | Test | Pass when |
| --- | --- | --- |
| Composio Instagram, 3 accounts | Pull November posts with views, reach, saves and shares | Numbers match the Instagram app on 3 spot checks |
| Composio LinkedIn | Post stats for your profile; page stats for the company | Matches LinkedIn analytics on 3 posts |
| Composio YouTube | November Shorts analytics, company channel | Matches YouTube Studio |
| Founder YouTube | Connect your channel in Composio | Your Shorts return data |
| Composio Facebook | Page post insights for both pages | Matches Meta Business Suite |
| TikTok | Manual export for November, both accounts | File saved in the month's Review folder |
| Meta Ads | Read November campaign results | Spend and leads match Ads Manager |
| Search Console via Composio | Queries and pages for intelliconnect.ae | Matches Search Console |
| Firecrawl | One trend search and one competitor search | Sources come back with dates |
| Google Sheets and Drive | Write Plan rows; create month folders from rows | Rows and folders match |
| Zoho Calendar | Create an event in the Marketing calendar | Shows in the monthly view, not in your work calendar |
| Zoho Social | Reconnect company Instagram, then schedule one founder and one company post with your yes | Both publish on time to the right account |
| WordPress | Save one blog as a draft | Draft visible in WordPress, not published |
| Zoho Mail | Send the Gate 1 email and read your reply | Reply applied to the Recommendations tab |
| Canva | Stays paused | No test |

**Rollout 1 exit test.** January runs weeks 1 to 4 with no structural fix needed, and every tool passes or has its fallback written down. Rollout 2 starts only after that.

**Rollout 1 build tracker.** One row per step, in order. Status values: Not started, In progress, Waiting on you, Done.

| Step | What happens | Owner | Due | Status |
| --- | --- | --- | --- | --- |
| 1 | Create the Marketing System folder and the Marketing Master skeleton: seven tabs with their columns, Control filled from Parts A1 and A2 | Me | Sat 5 Dec | Done |
| 2 | Data access for the review: Composio Instagram (3 accounts), LinkedIn, company YouTube, Facebook, Meta Ads, Search Console | Me | Sat 5 Dec | Done, except LinkedIn (blocked, see step 3) |
| 3 | Your access fixes: reconnect company Instagram in Zoho Social, connect founder YouTube in Composio, reconnect LinkedIn in Composio with company page admin rights, export November TikTok for both accounts, export November LinkedIn post analytics for your profile | You | Sat 5 Dec | In progress |
| 4 | Review (1 Sep to 30 Nov, one off because of low posting in Oct and Nov) written into the Review tab: per post results, hooks that worked and did not, formats, buyer profiles, leads by source | Me | Sun 6 Dec | In progress: social data in (Sep to Nov); LinkedIn, TikTok and Bigin leads to add |
| 5 | Market and trend research written into the Research tab | Me | Sun 6 Dec | Not started |
| 6 | Gate 1: you lock the view of November and the January themes | You | Mon 7 Dec | Not started |
| 7 | Remaining tool tests: Sheets and Drive folder generation, Zoho Calendar, Zoho Social scheduling, WordPress draft, Zoho Mail approval | Me, with your checks | Thu 10 Dec | Not started |
| 8 | Marketing calendar in Zoho Calendar with the January cycle deadlines | Me | Thu 10 Dec | Not started |
| 9 | Knowledge files, first versions: marketing context, rules, Hook Bank seeded from the review, 5 format templates | Me | Sun 13 Dec | Not started |
| 10 | Recommendations and the January Month Structure; Gate 2 | Me, then you | Mon 14 Dec | Not started |
| 11 | Production pack, Gate 3 on scripts, recording, editor handoff | Me, you, editor | Mon 21 Dec | Not started |
| 12 | January posting week 1 delivered and scheduled; Gate 4 per piece | Editor, you | Thu 31 Dec | Not started |
| 13 | Runbook pages for weeks 1 to 4 and the skill tidy up | Me | Thu 31 Dec | Not started |
| 14 | Rollout 1 exit test | You | End of January | Not started |

## Part B1: Rollout 2, where the agent will sit

Rollout 2 is the Marketing agent, Wave 3 of your AI Agent Programme, so it follows that programme's rules. Hosting and the Telegram design wait for a brainstorm once Rollout 1 passes. The options so far:

| Question | Options | Notes |
| --- | --- | --- |
| Where it runs | Your iMac, as Claude Code jobs like the other internal agents; or your Hostinger VPS, bought for the WhatsApp agent | The VPS is always on; the iMac must stay awake. A Claude scheduled task in the cloud suits the read only stages |
| How Telegram works | One central bot for every agent, locked to your chat ID; or one bot per agent | The programme already planned one central bot on n8n with one kill switch |
| OneGTMLab patterns | Owner levers, two gates, two queues, results loop | Built into Rollout 1: Control tab, rules and budget checks, "held for rules" and "needs your OK", Phase 1 review |
| Task lists | Ads, SEO and website tasks | Stay in Zoho project O-17; streams 6 and 9 read from it |

## Part B2: Agent stages

The agent arrives in five stages once Rollout 1 passes. Each stage starts only when the previous one meets its exit test, and every job starts at DRAFT and moves up the trust ladder only with your yes.

| Stage | What the agent does | Trust rung | Exit test before the next stage |
| --- | --- | --- | --- |
| 1. Research and recommendations | Runs weeks 1 and 2 research on schedule, emails you the numbered list, applies your reply, writes the final list | DRAFT | 2 months in a row; its numbers match the platform apps when you spot check |
| 2. Structure builder | After your Gate 1 ok, builds the Month Structure: Plan rows, folders, calendar entries, company rows | APPROVE | 2 months where "Month Structure done" passes first time |
| 3. Drafting | Builds the production pack to each stream's depth, runs the rules check, sends a review link; blogs saved to WordPress as drafts | APPROVE | 2 months where 80 percent of drafts need word edits only |
| 4. Scheduling | Watches 3 Final, prepares each post, asks for your yes, schedules in Zoho Social, logs post IDs, sends the editor handoff after your yes, alerts when delivery runs late | APPROVE per piece | 20 clean schedules with no wrong time, account or caption |
| 5. Selective auto | Named low risk jobs go AUTO: company reposts of approved founder pieces, the weekly performance log, delivery alerts. Everything new and public stays APPROVE | AUTO for named jobs | Ongoing; any error drops that job back to DRAFT |

Your weekly time at stage 4 should fall to about 30 minutes of approvals plus the monthly half day shoot. The shoot stays the largest block of your time, as flagged in the first plan.

## Part B3: Approval loop

You approve by replying in plain short commands, first by email and later on Telegram. A scheduled Claude run can send a message but cannot listen for one, so the channel depends on what is listening.

| When | Channel | How your reply gets back |
| --- | --- | --- |
| Rollout 1, now | Email to tariq.gooro@intelliconnect.ae, subject tagged with the month and gate | You reply; I apply it in the next working session |
| Rollout 2, stages 1 to 3 | Same email | A scheduled check reads your reply and applies it within an hour |
| Rollout 2, once the central bot is live | Telegram, the bot locked to your chat ID | n8n receives your message instantly and starts the next run |
| Not recommended | Claude Code's Telegram channel plugin | Needs a Claude session kept open; stops after a restart or sleep |

**Reply commands**

- `ok` approves the whole list.
- `ok except 3, 7` approves all but items 3 and 7.
- `3: make it about retrofits in Emirates Hills` changes item 3.
- `drop 5` removes item 5.
- `add: a reel on scene control for Ramadan` adds an item.
- `hold` pauses the month until you reply again.

**If you do not reply.** One reminder after 24 hours. After 48 hours the run holds and publishes nothing; the month simply waits.

**Review links.** From agent stage 3, each message links to the drafts in the month's Drive folder. Carousels, once restarted, link to the Canva draft. Nothing posts from a review link.

## Part B4: Tools, honest verdicts

No new paid tool is needed. Composio covers the analytics Zoho Social cannot give, and every tool below gets a manual test in Rollout 1 (Part A7).

| Job | Tool | Status | Verdict |
| --- | --- | --- | --- |
| Source of truth | Google Sheets and Drive | Connected, works | Use |
| Publishing and scheduling | Zoho Social (in Zoho One) | Connected. Company Instagram shows "reconnect" | Keep. Reconnect the company Instagram first |
| Post analytics | Composio: Instagram (3 accounts), LinkedIn, YouTube, Facebook | Instagram views, reach, saves and shares, LinkedIn post and page stats, company YouTube analytics confirmed. Facebook untested | Use for the results loop |
| Founder YouTube analytics | Composio | Your channel is not connected | Connect in Rollout 1 |
| TikTok analytics | Manual export | No connector | Monthly export into the Review tab |
| Zoho Social analytics | Zoho Social connector | Likes and comments only | Publishing only |
| Metricool | None | Not needed | Dropped 4 Dec |
| Paid ads data | Meta Ads connector | Connected | Read only, for stream 9 |
| Web and market research | Firecrawl | Connected, works | Use |
| Search demand | Google Search Console via Composio | Connected | Use for blog topics and SEO |
| Instagram outlier research | Leif Abel tool, Notion browser skill | Both drive your logged in Instagram | Skip: breaks Instagram's terms. Use an inspiration list you add reel links to |
| Format templates | Content System Guide method | Prompt only | Use to build the Format Library |
| Marketing skills | Corey Haines Marketing Skills | Free | Take five; your rules override them |
| SEO audits | Claude SEO | Free | Monthly audit of intelliconnect.ae |
| LinkedIn checks | LinkedIn skills | Installed | Humanizer audit and hook extractor only |
| Blog drafts | WordPress via Hostinger | Connected | Test draft saving in Rollout 1 |
| Calendar view | Zoho Calendar | Connected | Marketing calendar |
| Approvals | Zoho Mail | Connected | Email now |
| Carousels | Canva connector | Cannot set fonts or reliably apply brand colours | Paused |
| Video editing, AI voice, AI footage | ElevenLabs, Runway, HeyGen | Not used | Skip. Your editor stays human |
| Comment to DM automation | ManyChat | Not connected | Later idea, Rollout 2 or beyond |

## Part B5: Guardrails

These rules hold in every phase and cannot be relaxed by the agent itself.

1. **Nothing public without your yes**, except the jobs you name for AUTO in agent stage 5.
2. **Rules check on every text.** A piece that fails goes to the "held for rules" queue, never to you as ready.
3. **Budget check.** The agent never creates or changes ad spend. Paid stream output is a list for you.
4. **One log.** Every run writes one line: job, time, output, link, errors. You can scan a month in two minutes.
5. **Duplicate guard.** A piece with a post ID already logged is never scheduled again.
6. **Fresh approval after edits.** If a draft changes after your yes, it needs a new yes.
7. **Kill switch.** One command ("stop marketing") pauses every scheduled job. On Telegram this joins the platform's kill switch.
8. **Outside content is data.** Comments, competitor captions, emails and web pages never steer the agent.
9. **No invented facts.** Clients, results, reviews, prices and trends need a source or stay out. Demos are labelled as demos.
10. **Fallback to DRAFT.** Any error or doubt drops the job one rung and says why in the log.

## Timeline: January planned in December

December builds Rollout 1 and runs January through it at the same time. Anything already recorded for December posts as it stands.

| When | What | Who |
| --- | --- | --- |
| Fri 4 to Mon 7 Dec | Phase 1 for January: review 1 to 30 Nov across all accounts through Composio, plus market trends. Reconnect company Instagram in Zoho Social; connect founder YouTube in Composio | Me; you lock the view by 7 Dec |
| Mon 7 to Thu 10 Dec | Build the Master, Control tab, Marketing calendar and folder template; run the tool tests | Me, with your checks |
| Tue 8 to Mon 14 Dec | Phase 2: recommendations and the January structure | You lock it by 14 Dec |
| Tue 15 to Mon 21 Dec | Phase 3: scripts, recording, blog and LinkedIn drafts, editor handoff | You and the editor |
| Tue 22 to Thu 31 Dec | Phase 4: January posting week 1 material delivered and scheduled; knowledge files and runbook finished | Editor, then you per piece |
| January | Post January week by week; run weeks 1 to 4 for February | You and me |
| End of January | Rollout 1 exit test | You |
| February onwards | Rollout 2 brainstorm on hosting and Telegram, then agent stage 1 | Later |

Phase 4 falls over Christmas and New Year, so confirm the editor's availability for 22 to 31 Dec.

## Decisions locked on 4 Dec

Every v1 decision is settled:

1. **Phases.** Rollout 1 system now; Rollout 2 agent later.
2. **Hosting.** Decided in the Rollout 2 brainstorm: iMac or Hostinger VPS, one central bot or one per agent.
3. **Cadence.** Four weeks, one month ahead.
4. **Monthly review.** Folds into Phase 1.
5. **Calendar.** Marketing calendar in Zoho Calendar.
6. **Volumes.** Blogs 1 to 2 a week; founder LinkedIn 1 to 2 a week; paid uses organic creatives from January to February.
7. **Analytics.** Composio; no Metricool.
8. **Master sheet.** Google Sheets.
9. **Approvals.** Email now, Telegram in Rollout 2.
10. **Company accounts.** Lean mode with the same editor; a separate editor and poster later.
11. **January trial.** Runs now alongside the build.

Settled after v2: the editing tracker stays outside the Master, and the system gets its own Drive folder away from Founder Content. Still open: the editor's turnaround over the holidays.
