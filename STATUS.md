# Status

Last updated: 2026-12-06 (21:45)

## Where we are

- Phase: 1 (system built and run by hand)
- Month being planned: January 2027
- Cycle: January 2027 is in Phase 3 (Production). Phases 1 and 2 done 5 Dec. Gate 3 (scripts) due Wed 16 Dec, recording 17 to 19 Dec, editor handoff Mon 21 Dec, Phase 4 ends Thu 31 Dec.
- Process tracker: Zoho Projects "ICS Marketing System" (portal 880716882, project 2449564000001165003). Rollout steps R01 to R16 and the monthly phases live there; this file mirrors it.
- Review window for this cycle: 1 Sep to 30 Nov 2026 (one off; posting stopped between 10 Oct and 28 Nov)

## Build tracker

Status values: Not started, In progress, Waiting on Tariq, Done.

| Step | What happens | Owner | Due | Status |
|---|---|---|---|---|
| 1 | Marketing System folder and Marketing Master skeleton: seven tabs, Control filled | Claude | Sat 5 Dec | Done |
| 2 | Data access check: Instagram x3, Facebook, YouTube, Meta Ads, Search Console, LinkedIn | Claude | Sat 5 Dec | Done, except LinkedIn (needs reconnect) |
| 3 | Access fixes | Tariq | Sat 5 Dec | Done, except LinkedIn: company Instagram, LinkedIn page and both TikToks are active in Zoho Social; founder YouTube connected in Composio; TikTok and LinkedIn data come from monthly exports until the LinkedIn app is approved and the Composio TikTok setup is rebuilt |
| 4 | Review (1 Sep to 30 Nov) in the Review tab: per post results, hooks, formats, buyer profiles, leads by source | Claude | Sun 6 Dec | Done (company YouTube titles still pending on API quota) |
| 5 | Market and trend research in the Research tab | Claude | Sun 6 Dec | Done, first pass (13 findings) |
| 6 | Gate 1: Tariq locks the view of Sep to Nov and the January themes | Tariq | Mon 7 Dec | Done: "ok" on 5 Dec, all as recommended (D18 to D26) |
| 7 | Remaining tool tests: Drive folder generation, Zoho Calendar, Zoho Social scheduling, WordPress draft, Zoho Mail approval | Claude, Tariq checks | Thu 10 Dec | Done: Drive, Mail (dedicated sender and folder), Calendar, WordPress and Zoho Social scheduling all pass (6 Dec reshares scheduled). Telegram set to notifications only (D41) |
| 8 | Marketing calendar in Zoho Calendar with the January cycle deadlines | Claude | Thu 10 Dec | Done: cycle dates and every January piece added (caluid 7c83937387b5426096afe57bbe937fc1) |
| 9 | Knowledge files, first versions: context, rules, Hook Bank, 5 format templates | Claude | Sun 13 Dec | In progress: rules and Hook Bank seeded |
| 10 | Recommendations and the January Month Structure; Gate 2 | Claude, then Tariq | Mon 14 Dec | Done: Gate 2 locked 5 Dec, 35 pieces (months/2027_01/gate_2.md) |
| 11 | Production pack, Gate 3 on scripts, recording, editor handoff | Claude, Tariq, editor | Mon 21 Dec | In progress: FV01 to FV08 scripts Draft ready for Gate 3 (Drive 4 Production, months/2027_01/fv_scripts_gate3.md) |
| 12 | January posting week 1 delivered and scheduled; Gate 4 per piece | Editor, Tariq | Thu 31 Dec | Not started |
| 13 | Runbook pages for weeks 1 to 4; skill tidy up | Claude | Thu 31 Dec | Not started |
| 14 | Rollout 1 exit test | Tariq | End of January | Not started |

## Side work

- December 2026 side batch (D36): 8 reels and 2 articles outside the cycle. See side_batches/2026_12/README.md. Reels: one folder per reel in 2 Raw & Briefs with its brief; recording Mon 7 or Tue 8, then raws to the editor after Tariq's yes. Articles: A1 scheduled 8 Dec and A2 18 Dec with images; reshares scheduled in Zoho Social; Tariq posts the Instagram carousels 9 and 19 Dec at 19:00.
- Lesson: Phase 1 review must read the TG Editor Tracker for recorded but unposted pieces, not only posted results (found 5 Dec: TG-025 to TG-036 still in revisions or with the editor).
- January Phase 3 review batches now in Zoho Projects: batch 2 LinkedIn by 23 Dec, batch 3 blogs and Google Business by 28 Dec.

## Blockers

- LinkedIn: company page and personal post analytics both wait on LinkedIn approving the IntelliConnect LinkedIn app (Community Management API). When it is approved, the Composio auth config needs r_organization_admin, r_organization_social and r_member_postAnalytics. Tariq exports personal post stats in the meantime.
- TikTok: Composio connection deferred by Tariq; monthly TikTok Studio exports are the source until then.
- Bigin: "Organic Social" must be added to the Lead Source dropdown in Bigin settings by Tariq (the Bigin connector cannot edit fields).
- Company YouTube titles: the company channel's Data API quota is still exhausted. Retry on 6 Dec.

## Next actions

1. Tariq: record D01 to D08 (Mon 7 or Tue 8 Dec).
2. Tariq: Gate 3 review of FV01 to FV08 scripts by Wed 16 Dec.
3. Claude: finish knowledge files (step 9) by Sun 13 Dec, including the process specs for reels, LinkedIn and the monthly cycle (D38).
4. Claude: January Phase 3 drafts, LinkedIn batch by 23 Dec, blogs and Google Business by 28 Dec.
5. Claude: scheduling agent groundwork for January posting (D40, automation step 1).

## Open questions for Tariq

- Editor availability over 22 to 31 Dec.


## Automation readiness (D38)

Approvals (D41, 6 Dec): email from marketing.system@ is the only official approval channel until Rollout 2. Telegram sends notifications only; the n8n listener points any reply back to email.

Standing principle from Tariq (6 Dec): every process is built so it can run automatically later. For each process, keep four things: a written spec in the repo, inputs read from systems, data in the Master sheet with a status per row, and a single approval point. Built so far: article distribution (Distribution tab, spec in knowledge/formats/article_distribution.md). To do: write the same specs for reel production, LinkedIn posts and the Phase 1 to 4 cycle before R14.


Process map and automation plan for Tariq's review (6 Dec): Claude doc https://claude.ai/artifact/MjP6NEktW6MKNqqAp5YE7n. Once he decides on the open points, copy the agreed version into runbook/ as the source of truth.
