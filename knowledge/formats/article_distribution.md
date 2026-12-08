# Article distribution (reshares)

Every published article gets a reshare set on the company and personal channels. This spec is written so a person can run it by hand in Rollout 1 and an agent can run it unchanged in Rollout 2 (decision D38).

## Trigger

An article moves to Scheduled in WordPress (status `future`) after Tariq's yes.

## Inputs (all read from systems, never from memory)

| Input | Where it comes from |
|---|---|
| Post ID, title, publish date and time | WordPress (`wp_get_post`) |
| Article link | `https://intelliconnect.ae/?p=<ID>` (always resolves, before and after publish) |
| Featured image media ID | WordPress featured image |
| Graphic media IDs | Image blocks inside the post |
| Reel and post dates already planned | Master sheet Plan tab and the TG Editor Tracker |

## Channel set

| Brand | Channel | Format | Copy |
|---|---|---|---|
| Company | LinkedIn page | Link post | Company copy |
| Company | Facebook page | Link post | Company copy |
| Company | X | Not scheduled through the connector (see Connector limits) | Short copy, 280 characters max, for Tariq to post by hand |
| Company | Google Business | Update with the featured image | GBP copy ending with intelliconnect.ae |
| Company | Instagram | Carousel built for Instagram at 1080 by 1350 (4:5), never the 16:9 article graphics: cover slide (featured photo plus hook), one slide per article graphic redrawn for portrait, closing slide with the consultation CTA. Slides and a caption file go to Drive, IntelliConnect Marketing System / 05 Side Batches (or the month folder) / <article>_carousel, and the Media cell links that folder. Status Manual (Tariq posts): never scheduled through Zoho (D40) | IG copy, "Full article on our website", consultation CTA, 5 hashtags |
| Personal | LinkedIn profile | Link post | Founder copy, 150 to 250 words, ends with a question |
| Personal | Facebook page | Link post | Founder copy |
| Personal | X | Not scheduled through the connector | Short founder copy, for Tariq to post by hand |

Skip TikTok and YouTube (no links).

## Timing rules

Confirmed by Tariq on 8 Dec 2026 after the A1 run: article first, company an hour later, personal the next working day.

0. Article: WordPress publishes it at the scheduled time (default 10:00 Dubai) once Tariq approves.
1. Company link posts: publish day, one hour after the article goes live.
2. Company Instagram carousel: the next day at 19:00. If that day has a reel, move to the next free day.
3. Personal posts: the next working day (Monday to Friday) at 09:00, never the same day as the company posts.
4. Never on the same day and channel as a founder reel or a planned post.

5. Every row with Status Manual (Tariq posts) also gets a task in Zoho Projects "ICS Content Posting" under that month's task list, dated and timed to the publish slot, with the Drive link and row ID in the description.

## Copy rules

1. All rules in `knowledge/rules.md` apply.
2. The opening line is a question, doubt or curiosity hook.
3. Do not reuse a reel hook from the same month.
4. Company copy is "we"; personal copy speaks with Tariq's authority and never uses admission hooks.
5. Sign offs and mentions use "IntelliConnect Systems".

## Output

One row per channel in the Master sheet **Distribution** tab:

`Dist ID | Source piece | Source URL | Brand | Channel | Format | Publish (Dubai) | Copy | Media | Status | Approved by | Zoho Social ID | Notes`

Dist ID format: `DS-YYMM-NN`. Status values: Draft, Awaiting approval, Approved, Manual (Tariq posts), Scheduled, Published, Failed, Cancelled.

## Approval and scheduling

1. Rows go in as Awaiting approval and the copy is sent to Tariq (chat in Rollout 1, email in Rollout 1 automation, Telegram in Rollout 2).
2. On his yes: Status to Approved, Approved by filled in with name and date.
3. Each approved row is scheduled in Zoho Social (portal 881427762; company brand 1510304000000022017, personal brand 1510304000000784014). The Zoho Social post ID goes into the row and Status moves to Scheduled.
4. After the publish time, the run checks Zoho Social and sets Published or Failed.

## Zoho Social channel IDs

| Brand | Channel | Channel ID |
|---|---|---|
| Company | Facebook page | 1510304000000022113 |
| Company | X | 1510304000000022193 |
| Company | LinkedIn page | 1510304000000022301 |
| Company | Instagram | 1510304000000678051 |
| Company | Google Business | 1510304000000031083 |
| Personal | Facebook page | 1510304000000784033 |
| Personal | X | 1510304000000784083 |
| Personal | LinkedIn profile | 1510304000000784185 |
| Personal | Instagram | 1510304000000784189 |

## Connector limits (tested 6 Dec 2026)

1. X: Zoho Social's connector warns that X posts sent through it can be flagged as bot activity and the account suspended. Never schedule X through the connector. Write the copy, set the row to Cancelled with a note, and Tariq posts by hand if he wants.
2. Google Business: `call_to_action` fails validation (EXTRA_KEY_FOUND_IN_JSON). Post with the featured image and end the text with intelliconnect.ae. The button can be added by hand in Zoho Social.
3. Link posts: pass `link_preview` with url, title, description and the featured image as thumbnail_url, because the article is not public until its publish time.
4. Media: upload each image with uploadSocialMediaFromUrl from its WordPress URL, then reference it as /ViewProfilePicture.do?fileId=<file_path>.
5. Validate every post body with validateSocialPost before createSocialSchedule. One Zoho post can cover LinkedIn and Facebook together when the copy is the same; record the same Zoho ID on both rows.
