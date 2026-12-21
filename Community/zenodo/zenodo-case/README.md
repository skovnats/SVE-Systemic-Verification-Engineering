# Zenodo account block: an open case file

**Status: OPEN.** Zenodo: awaiting human review. CERN Office of Data Privacy: 4 OC11 requests filed 21.12.2026; ID sent 21.12 for verification; ODP then assigns them to the Zenodo service, which has 90 days (clock paused during CERN's 14-day end-of-year closure) · last updated 2026-12-21

On **19 Dec 2026, 19:39 CET**, Zenodo's automated spam classifier blocked the account of an independent researcher while he was publishing a new version of one record ([drafts](https://www.dropbox.com/scl/fo/6wj4a51h0xapnqu33d5nw/APu6R_4Sbgpv-wQpLf6RxVE?rlkey=njmr124pkbmxvzjvn0txs58ii&dl=0)). Within minutes, his entire community `sve` (67 DOI-registered publications, about 9,400 downloads over 12 months) was taken offline, and DOIs cited by others stopped resolving. This repository documents the case in the open, with primary sources, as an n=1 case study of how an automated moderation system treats a single researcher. It will be updated with every reply.

> Facts only. Every claim below links to a screenshot or document in this folder. No assessment of Zenodo staff, no legal advice.

## Key facts

| | |
|---|---|
| Account | `@skovnats`, Zenodo User ID 1503754 |
| Trigger | Publishing a new version of record [25395927](https://zenodo.org/records/25395927) (community `sve`) |
| Likely cause (author's guess) | Two PDFs with deliberately satirical file names (`…Check-&-Mate-by-Artiom-The-Fool=Pawn-in-your-Great-Chess-Board-bla-bla-bla.pdf`) |
| Zenodo tickets | Support form #564897051, e-mail Ticket#3334225 |
| CERN data requests (OC11) | RQF4091907 (first, referred back); RQF4093735 preserve data, RQF4093737 human review, RQF4093739 copy of data, RQF4093741 correct labels |
| Promised response time | "up to 3 to 4 weeks" |
| Backup of all works | [SVE Research Archive](https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering) (full backup of 26.11.2026, checksums, OpenTimestamps) |

## Timeline (19 Dec 2026, CET)

| Time | Event | Evidence |
|---|---|---|
| 19:39 | Publish clicked → banner: *"classified as spam by our automated spam protection system. Your account has therefore been blocked"* | [01](evidence/01_1939_block-banner-on-publish.png) |
| 19:39 | E-mail "Notice of account suspension": *"blocked by our detection system for uploading content that is not permitted"*. No file or criterion named. | [PDF](correspondence/2026-12-19_1939_IN_zenodo-suspension-notice.pdf), [04](evidence/04_1957_suspension-notice-email-a.png) |
| 19:49 | Author's own draft files: `403 "Permission denied."` | [02](evidence/02_1949_own-draft-file-403-a.png), [03](evidence/03_1949_own-draft-file-403-b.png) |
| 20:09 | First SVE publication (DOI [10.5281/zenodo.18108307](https://doi.org/10.5281/zenodo.18108307), 31.12.2025): **Gone**, reason *Spam*, removed by *System (automatic)* | [06](evidence/06_2009_doi-18108307-gone-spam-automatic.png) |
| 20:09 | Content of the blocked record: an audit of RAND report PEA5505-1 | [07](evidence/07_2009_record-25395927-description-1.png)–[10](evidence/10_2010_record-25395927-description-4.png), [poster](record-25395927/AUDIT-POSTER-zenodo.png) |
| 20:17 | Reply to the notice e-mail with letters and annexes A1–A5 | [PDF](correspondence/2026-12-19_2017_OUT_reply-to-notice.pdf) |
| 20:17 | Auto-acknowledgement, Ticket#3334225: response in ~3–4 weeks, "do not send follow-ups" | [PDF](correspondence/2026-12-19_2017_IN_auto-ack-ticket-3334225.pdf) |
| 20:18 | Support form request #564897051 | [11](evidence/11_2018_support-request-564897051.png) |
| 20:22 | Community `sve`: **Gone**, reason *Misconduct*, removed by *Admin* | [12](evidence/12_2022_community-sve-gone-misconduct-admin.png) |
| 20:33 | Data subject request to CERN under OC11 → ticket RQF4091907 | [13](evidence/13_2033_cern-oc11-data-request-form.png), [14](evidence/14_2033_cern-ticket-RQF4091907.png) |
| **21.12** 16:45 | CERN Office of Data Privacy: read the Zenodo Privacy Notice, contact Zenodo Support; for an OC11 right, *"create a specific new ticket"* | [PDF](correspondence/2026-12-21_1645_IN_cern-dpo-reply.pdf) |
| **21.12** 16:46 | "Proposed solution" = link to the Privacy Notice; ticket closes automatically on 29.12 unless answered within 5 working days | [PDF](correspondence/2026-12-21_1646_IN_cern-proposed-solution-autoclose.pdf) |
| **21.12** 18:15 | Author replies: not resolved, do not close; access, objection, preserve logs | [PDF](correspondence/2026-12-21_1815_OUT_reply-to-cern-RQF4091907.pdf) |
| **21.12** 18:27–18:31 | 4 new OC11 requests, one right per form as the portal requires: preserve data (RQF4093735), review of automated decision (RQF4093737), copy of data (RQF4093739), correct the "Spam"/"Misconduct" labels (RQF4093741) | [15](evidence/15_2026-12-21_1827_refrain-from-deletion-form.png)–[22](evidence/22_2026-12-21_1831_ticket-RQF4093741.png) |
| **21.12** 18:58 | ODP closes RQF4091907: it answered the category selected ("legal basis"); the new tickets will be handled individually | [PDF](correspondence/2026-12-21_1858_IN_cern-RQF4091907-closed-again.pdf) |
| **21.12** 19:06 | ODP on RQF4093735: identity check (once, for all tickets), then assignment to Zenodo; 90 days + 14-day closure pause | [PDF](correspondence/2026-12-21_1906_IN_cern-odp-id-verification.pdf) |
| **21.12** 19:15–19:20 | Author confirms; the upload link opens a CERN SSO login, so the ID is sent by e-mail instead | [PDF](correspondence/2026-12-21_1920_OUT_id-sent-by-email-RQF4093739.pdf), [23](evidence/23_2026-12-21_1918_cernbox-upload-link-requires-sso.png) |

<p>
<img src="evidence/01_1939_block-banner-on-publish.png" width="49%">
<img src="evidence/04_1957_suspension-notice-email-a.png" width="49%">
<img src="evidence/06_2009_doi-18108307-gone-spam-automatic.png" width="49%">
<img src="evidence/12_2022_community-sve-gone-misconduct-admin.png" width="49%">
</p>

## Impact

Daily statistics snapshots of community `sve` (author's own automated backups, Annex A4):

| Date | Public records | Views | Downloads |
|---|---|---|---|
| 2026-06-29 | 27 | 2,116 | 1,747 |
| 2026-12-18 (last before block) | 67 | 8,446 | 9,365 |
| 2026-12-19 (hours after block) | 12 | 3,693 | 4,527 |
| 2026-12-20 | 2 | 242 | 337 |

Since 19.12 the version DOIs return 404 at the DataCite API but remain registered in the DOI Handle System.

## Observations (open questions for the case study)

1. **One file event, whole account removed.** One new version of one record triggered removal of all 67 published records, which had been accepted earlier without objection.
2. **Two different labels for one event.** Records: *Spam, System (automatic)*. Community: *Misconduct, Admin*. Was a person involved, and when?
3. **No reason given.** The notice names neither the file nor the criterion from "What content is not suitable for Zenodo".
4. **No access to own data.** The author cannot see or fix the draft that triggered the block (403).
5. **Timing gap.** Removal is instant and automatic; review takes "3–4 weeks", during which cited DOIs do not resolve.
6. **Referral loop (resolved on CERN's side).** The Privacy Notice says objections to automatic decisions go to Zenodo Support; CERN's privacy office also sends the user back to Zenodo Support, whose queue is 3–4 weeks. Note: the request was filed under the form category "Enquire about the legal basis and purpose", and the office answered that category, not the attached access request and objection. After separate requests were filed, the ODP took them up within ~30 minutes.
7. **Log retention.** Per the Privacy Notice, community audit logs are kept 5 months, other logs 13 months. Without a preservation request the evidence of the decision may expire before a review ends.
8. **Precedent.** A similar automated block at OSF (COS) in 2025–26 was reversed after review, and COS acknowledged in writing that the appeal had been mishandled (Annex A5, pp. 6–7).

## What was asked

From Zenodo ([appeal](correspondence/attachments/01_Appeal_Zenodo_Support_2026-12-19.pdf), [reply](correspondence/attachments/03_Reply_to_Suspension_Notice_2026-12-19.pdf)):
human review and reinstatement; immediate restoration of public access to the 67 records; the specific file and criterion, with an offer to rename, remove or restrict it; preservation of the draft, records and logs.

From CERN ([OC11 request](correspondence/attachments/02_Data_Request_OC11_Zenodo_2026-12-19.pdf)):
copy of personal data; classifier result, score and triggering features; logic of the decision; objection to the automated decision; statement of reasons; recipients; retention until review ends.

## Correspondence log

Append one row per message, newest last. Put files in `correspondence/` as `YYYY-MM-DD_HHMM_IN|OUT_short-name.pdf`.

| Date (CET) | Dir | From → To | Summary | File |
|---|---|---|---|---|
| 2026-12-19 19:39 | IN | Zenodo (noreply) → author | Suspension notice, User ID 1503754 | [pdf](correspondence/2026-12-19_1939_IN_zenodo-suspension-notice.pdf) |
| 2026-12-19 20:17 | OUT | author → Zenodo Support | Reply to notice + 01, 02, 03, Annexes A1–A5 | [pdf](correspondence/2026-12-19_2017_OUT_reply-to-notice.pdf), [attachments](correspondence/attachments/) |
| 2026-12-19 20:17 | IN | Zenodo Support → author | Auto-ack Ticket#3334225, 3–4 weeks | [pdf](correspondence/2026-12-19_2017_IN_auto-ack-ticket-3334225.pdf) |
| 2026-12-19 20:18 | OUT | author → Zenodo support form | Request #564897051 | [png](evidence/11_2018_support-request-564897051.png) |
| 2026-12-19 20:33 | OUT | author → CERN Data Privacy | OC11 request, ticket RQF4091907 | [png](evidence/13_2033_cern-oc11-data-request-form.png) |
| 2026-12-21 16:40 | IN | CERN Service Desk → author | Ticket RQF4091907 opened ("Confidential") | [pdf](correspondence/2026-12-21_1640_IN_cern-ticket-RQF4091907-opened.pdf) |
| 2026-12-21 16:45 | IN | CERN Office of Data Privacy → author | Referral to Privacy Notice and Zenodo Support | [pdf](correspondence/2026-12-21_1645_IN_cern-dpo-reply.pdf) |
| 2026-12-21 16:46 | IN | CERN Service Desk → author | Proposed solution, auto-close 29.12.2026 | [pdf](correspondence/2026-12-21_1646_IN_cern-proposed-solution-autoclose.pdf) |
| _pending_ | IN | Zenodo Support | _Human review result_ | |
| 2026-12-21 18:15 | OUT | author → CERN Service Desk | Rejects proposed solution: access + objection + preservation of logs | [pdf](correspondence/2026-12-21_1815_OUT_reply-to-cern-RQF4091907.pdf) |
| 2026-12-21 18:16 | IN | CERN Service Desk → author | Automatic ticket update (echo of the reply, no new answer) | [pdf](correspondence/2026-12-21_1816_IN_cern-ticket-update-echo.pdf) |
| 2026-12-21 18:27 | OUT | author → CERN Data Privacy | Refrain from deletion (legal claims) → RQF4093735 | [form](evidence/15_2026-12-21_1827_refrain-from-deletion-form.png), [ticket](evidence/16_2026-12-21_1827_ticket-RQF4093735.png) |
| 2026-12-21 18:29 | OUT | author → CERN Data Privacy | Review of automated decision-making → RQF4093737 | [form](evidence/17_2026-12-21_1829_review-automated-decision-form.png), [ticket](evidence/18_2026-12-21_1829_ticket-RQF4093737.png) |
| 2026-12-21 18:30 | OUT | author → CERN Data Privacy | Obtain a copy of personal data → RQF4093739 | [form](evidence/19_2026-12-21_1830_obtain-copy-form.png), [ticket](evidence/20_2026-12-21_1830_ticket-RQF4093739.png) |
| 2026-12-21 18:31 | OUT | author → CERN Data Privacy | Correct the "Spam"/"Misconduct" labels → RQF4093741 | [form](evidence/21_2026-12-21_1831_correct-labels-form.png), [ticket](evidence/22_2026-12-21_1831_ticket-RQF4093741.png) |
| 2026-12-21 18:58 | IN | CERN ODP → author | RQF4091907 closed again (category answered) | [pdf](correspondence/2026-12-21_1858_IN_cern-RQF4091907-closed-again.pdf) |
| 2026-12-21 19:03 | IN | CERN Service Desk → author | RQF4093735 opened | [pdf](correspondence/2026-12-21_1903_IN_cern-ticket-RQF4093735-opened.pdf) |
| 2026-12-21 19:06 | IN | CERN ODP → author | ID verification requested; then assignment to Zenodo, 90 days | [pdf](correspondence/2026-12-21_1906_IN_cern-odp-id-verification.pdf) (upload link removed) |
| 2026-12-21 19:13 | IN | CERN Service Desk → author | RQF4093739 opened | [pdf](correspondence/2026-12-21_1913_IN_cern-ticket-RQF4093739-opened.pdf) |
| 2026-12-21 19:15 | OUT | author → CERN ODP | ID copy for all 4 requests; agrees RQF4091907 stays closed | [pdf](correspondence/2026-12-21_1915_OUT_id-uploaded-RQF4093735.pdf) (upload link removed) |
| 2026-12-21 19:18 | IN | CERN Service Desk → author | Automatic update on RQF4093735 (echo of the reply) | [pdf](correspondence/2026-12-21_1918_IN_cern-RQF4093735-update-echo.pdf) (upload link removed) |
| 2026-12-21 19:20 | OUT | author → CERN ODP | Upload link required CERN SSO login; ID sent as e-mail attachment instead (attachment not published) | [pdf](correspondence/2026-12-21_1920_OUT_id-sent-by-email-RQF4093739.pdf), [png](evidence/23_2026-12-21_1918_cernbox-upload-link-requires-sso.png) |
| _pending_ | IN | CERN ODP | _Identity confirmed, requests assigned to Zenodo_ | |
| _pending_ | IN | Zenodo service via ODP | _Responses to RQF4093735/37/39/41 (90 days from assignment + closure pause)_ | |

**Right of reply.** Zenodo / CERN are welcome to respond; any reply will be published here in full and unedited, next to the author's answer.

## Folder map

```
README.md                  this file
evidence/                  screenshots, numbered in time order (HHMM, CET)
correspondence/            e-mails in and out (IN / OUT)
  attachments/             letters 01–03 and Annexes A1–A5 as sent
record-25395927/           content of the blocked record
assets/                    author photo
```

Author: Dr. Artiom A. Kovnatsky, Systemic Verification Engineering (SVE). The home address is redacted in letters 01 and 02; nothing else was changed.
