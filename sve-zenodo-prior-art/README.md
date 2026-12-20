# Zenodo Prior-Art Manifest — SVE Community (Artiom Kovnatsky)

**Author:** Artiom Kovnatsky · ORCID [0009-0002-1230-1639](https://orcid.org/0009-0002-1230-1639) · Independent Researcher, Systemic Verification Engineering (SVE)
**Former location:** `https://zenodo.org/communities/sve`
**Manifest generated:** 2026-12-20 (UTC)

## 1. Purpose

This folder is a neutral, machine-readable record of the research archive previously hosted on Zenodo, which became inaccessible after account suspension on **2026-12-19**.

It is published for **researchers, courts, patent offices and other examiners** to document prior art: what was published, when, under which identifiers, with which file checksums, and how it was used, independently of Zenodo's availability.

It states facts taken from the Zenodo deposit metadata and periodic statistics snapshots. It contains no assessment of the suspension.

## 2. Contents

| File | What it is |
|---|---|
| `ZENODO_MANIFEST.csv` | One row per file per Zenodo record (one row for records without files). IDs, DOIs, dates, status, MD5 (Zenodo) + MD5/SHA-256 (backup), per-record usage stats, licenses. |
| `STATS_TIMELINE.csv` | 109 community statistics snapshots, 2026-06-29 → 2026-12-20, with deltas. |
| `SHA256SUMS.txt` | SHA-256 of the files in this folder and of the backup archive. |
| `SHA256SUMS.txt.ots` | OpenTimestamps proof of `SHA256SUMS.txt`. |
| `tools/build_manifest.py` | Script that regenerates both CSVs from the backup and snapshots. |

## 3. Key facts

**Backup (Zenodo deposit metadata):**

- **185** unique Zenodo record IDs, **68** concept records among the published ones (a concept = one work with all its versions).
- **175** published (154 `done`, 21 published with a pending unsaved edit), **3** of them embargoed.
- **10** unpublished drafts: the DOI was only reserved, never registered. Listed for completeness; they are **not** citable prior art via DOI.
- Publication dates of backed-up records: **2025-12-31 → 2026-11-27**.
- **670** files listed by Zenodo with MD5. **604** are in the backup and **all 604 match** Zenodo's MD5. **66** (~20.3 GB) are not in the backup (`in_backup=false`), but their Zenodo MD5 is recorded, so any copy can still be verified.

**Usage (last complete snapshot, 2026-12-18):**

- **67** publications in the community · **8,446** views (7,312 unique) · **9,365** downloads (8,573 unique).
- On 2026-12-19 the public listing dropped to 2 records (see `STATS_TIMELINE.csv`).

Top 5 by downloads (2026-12-18):

| Downloads | Views | Published | DOI | Title |
|---:|---:|---|---|---|
| 1,472 | 1,116 | 2026-09-12 | 10.5281/zenodo.22727320 | CogOS: From Gödel to AGI — Integrated Edition |
| 1,204 | 633 | 2026-09-05 | 10.5281/zenodo.22334932 | The Ultimate Trolley Problem: Which Ethical Kernel Survives Generations? Final Boss — Integrated Edition 4.0 |
| 715 | 520 | 2026-06-02 | 10.5281/zenodo.20512792 | ADAM-PentaD (QNexus): A Sovereign Complex-Spectral Wavefront Accelerator … |
| 357 | 314 | 2026-12-18 | 10.5281/zenodo.25385593 | Systemic Verification Engineering: A Meta-Licensing Framework … & S.V.E. Public Meta-License v6.0 … |
| 335 | 357 | 2026-10-17 | 10.5281/zenodo.23441297 | S.V.E. CogOS / CANTGBoost: Comprehensive Architecture Register, Idea Catalog and Master Implementation Roadmap |

## 4. Archive access and mirrors

Full backup archive: `zenodo_backup-26-11-2026.zip` (Zenodo metadata and files; the latest timestamp inside is 2026-11-27T20:49:26Z).

**SHA-256:** `8d14438813625a184539eb58ae974a0e8df5ec4ddecba4af374ed07b6fee7b57`

| Mirror | Link |
|---|---|
| MEGA | https://mega.nz/file/h9IGgK4b#VQxa05C6lgderP1onS7FbxndPH86E--Ow0SrAqmLYco |
| Proton Drive | https://drive.proton.me/urls/39GVQ9HCWC#YynTpRtjENPO |
| Google Drive (1) | https://drive.google.com/file/d/1AbQvCYAowzqyH73iKaOetn3GCXjCZTdX/view?usp=sharing |
| Google Drive (2) | https://drive.google.com/file/d/12AHDKQyY7-oa4QlYyvPzigqZLE5vooej/view?usp=sharing |

Verify a download with `shasum -a 256 zenodo_backup-26-11-2026.zip`. Further mirrors (e.g. Internet Archive, Software Heritage, Codeberg, HAL) may be added later and will be listed here.

## 5. Licensing notice

- The license under which each item was originally published is kept for the historical record: `license_metadata` (Zenodo license field) and `license_mentioned_in_text` (SVE licenses named in the record description and notes).
- **Effective 2026-12-22, 21:22 CET (20:22 UTC)**, as previously announced and including all its addenda, the **SVE Meta-License v6.0** applies to the entire corpus listed in this manifest. Announcement: [10.5281/zenodo.25385593](https://doi.org/10.5281/zenodo.25385593) (published 2026-12-18). License texts: [GitHub](https://github.com/skovnats/SVE-Systemic-Verification-Engineering/tree/master/License) · [Codeberg](https://codeberg.org/skovnats/SVE-Systemic-Verification-Engineering/src/branch/master/License).
- This does not affect rights already granted under earlier licenses.

## 6. How to verify

1. **This folder (and the archive, if downloaded next to it):** `sha256sum -c --ignore-missing SHA256SUMS.txt`
2. **A file from the backup:** compute its MD5 and compare it with `md5_zenodo` (the checksum Zenodo itself reported), and its SHA-256 with `sha256_backup`.
3. **Independent registry:** registered DOIs and their metadata (title, creators, publication year) stay queryable at DataCite: `datacite_api_url`, i.e. `https://api.datacite.org/dois/<DOI>`.
4. **Web captures:** `wayback_lookup_url` lists any Internet Archive captures of each record page.
5. **Time proof:** `SHA256SUMS.txt.ots` is an OpenTimestamps proof (Bitcoin-anchored) that `SHA256SUMS.txt` existed no later than the anchoring block. `SHA256SUMS.txt` lists the hashes of this folder's files and of the backup archive, so the proof covers all of them. Check with `ots verify SHA256SUMS.txt.ots`.
6. **Rebuild:** `python3 tools/build_manifest.py <zenodo_backup_dir> <snapshots_dir> <out_dir>` reproduces both CSVs.

## 7. Field notes and known gaps

- `publication_date` is the date Zenodo shows as the publication date (day precision). `deposit_created_utc` is the exact UTC time the deposit was created, the earliest timestamp Zenodo kept for a record. Zenodo's deposit metadata has no separate time-of-publication.
- `days_online_until_2026_12_19` = days from `publication_date` to 2026-12-19.
- Usage stats are per record ID, as listed in the community statistics on 2026-12-18. Older versions that were not listed have no stats.
- The backup was taken on 2026-11-26/27, so records published after it are missing. Three records in the 2026-12-18 statistics are **not** in this backup: 25385593 (Meta-License v6.0), 25395927, 24716518.
- Record 24543181 appears twice in the raw backup (two metadata variants); the more recently modified one is used. Its 3 files are in the backup but not in the saved metadata, so they have only backup checksums.
- Zenodo record IDs and DOIs are historical identifiers. DOIs are not reassigned.

This is a factual record, not legal advice.
