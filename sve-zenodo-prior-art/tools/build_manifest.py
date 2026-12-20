"""Rebuild ZENODO_MANIFEST.csv and STATS_TIMELINE.csv from a Zenodo backup and stats snapshots.
Usage: python3 build_manifest.py <zenodo_backup_dir> <snapshots_root> <out_dir>"""
import csv, glob, hashlib, json, os, re, sys
from datetime import date

BACKUP, SNAPS, OUT = sys.argv[1:4]
CUTOFF = date(2026, 12, 19)
FULL_SNAPSHOT = '2026-12-18'
LICENSE_V6 = 'SVE Meta-License v6.0 (effective 2026-12-22T21:22 CET = 2026-12-22T20:22:00Z)'
STATUS = {'done': 'published', 'inprogress': 'published_pending_edit', 'unsubmitted': 'unpublished_draft_doi_not_registered'}
LIC_RE = re.compile(r'S\.?V\.?E\.?[\w\s.-]{0,25}?License v[\d.]+\+?')

def hashes(path):
    md5, sha = hashlib.md5(), hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            md5.update(chunk); sha.update(chunk)
    return md5.hexdigest(), sha.hexdigest()

records, disk = {}, {}
for p in glob.glob(os.path.join(BACKUP, '*', 'metadata.json')):
    d, m = os.path.dirname(p), json.load(open(p, encoding='utf-8'))
    if m['id'] not in records or m['modified'] > records[m['id']]['modified']:
        records[m['id']] = m
    for f in os.listdir(d):
        if f not in ('metadata.json', 'info.md'):
            disk[(m['id'], f)] = os.path.join(d, f)

stats = {int(r['id']): r for r in csv.DictReader(open(os.path.join(SNAPS, FULL_SNAPSHOT, 'raw_community_stats.csv'), encoding='utf-8'))}
STAT_COLS = ('views', 'unique_views', 'downloads', 'unique_downloads')

COLS = ['record_id', 'concept_record_id', 'title', 'version', 'version_doi', 'concept_doi', 'zenodo_url', 'doi_url',
        'datacite_api_url', 'wayback_lookup_url', 'upload_type', 'access_right', 'zenodo_state', 'status',
        'publication_date', 'deposit_created_utc', 'last_modified_utc', 'days_online_until_2026_12_19',
        'creators', 'orcid', 'filename', 'file_size_bytes', 'md5_zenodo', 'md5_backup', 'md5_match', 'sha256_backup',
        'in_backup', *STAT_COLS, 'stats_snapshot_utc', 'license_metadata', 'license_mentioned_in_text', 'license_update_2026_12_22']
rows = []
for rid, m in sorted(records.items(), key=lambda kv: (kv[1]['metadata']['publication_date'], kv[0])):
    md, doi = m['metadata'], m.get('doi') or m['metadata'].get('doi', '')
    published = m['state'] != 'unsubmitted'
    st = stats.get(rid, {})
    base = {
        'record_id': rid, 'concept_record_id': m['conceptrecid'], 'title': md.get('title') or m['title'],
        'version': md.get('version', ''), 'version_doi': doi, 'concept_doi': m.get('conceptdoi', ''),
        'zenodo_url': f'https://zenodo.org/records/{rid}', 'doi_url': f'https://doi.org/{doi}' if doi else '',
        'datacite_api_url': f'https://api.datacite.org/dois/{doi}' if published and doi else '',
        'wayback_lookup_url': f'https://web.archive.org/web/*/zenodo.org/records/{rid}*',
        'upload_type': md.get('upload_type', ''), 'access_right': md['access_right'],
        'zenodo_state': m['state'], 'status': STATUS[m['state']],
        'publication_date': md['publication_date'], 'deposit_created_utc': m['created'], 'last_modified_utc': m['modified'],
        'days_online_until_2026_12_19': (CUTOFF - date.fromisoformat(md['publication_date'])).days if published else '',
        'creators': '; '.join(c['name'] for c in md.get('creators', [])),
        'orcid': '; '.join(c.get('orcid', '') for c in md.get('creators', [])),
        **{c: st.get(c, '') for c in STAT_COLS}, 'stats_snapshot_utc': FULL_SNAPSHOT if st else '',
        'license_metadata': (md.get('license') or {}).get('id', md.get('license', '')) if isinstance(md.get('license'), dict) else md.get('license', ''),
        'license_mentioned_in_text': '; '.join(sorted({re.sub(r'\s+', ' ', x) for x in LIC_RE.findall(re.sub('<[^>]+>|&nbsp;', ' ', md.get('description', '') + md.get('notes', '')))})),
        'license_update_2026_12_22': LICENSE_V6,
    }
    files = {f['filename']: f for f in m['files']} | {f: {} for (r, f) in disk if r == rid and not any(x['filename'] == f for x in m['files'])}
    for name, f in sorted(files.items()) or [('', {})]:
        path = disk.get((rid, name))
        md5b, sha = hashes(path) if path else ('', '')
        rows.append(base | {
            'filename': name, 'file_size_bytes': f.get('filesize') or (os.path.getsize(path) if path else ''),
            'md5_zenodo': f.get('checksum', ''), 'md5_backup': md5b, 'sha256_backup': sha,
            'md5_match': '' if not (md5b and f.get('checksum')) else str(md5b == f['checksum']).lower(),
            'in_backup': '' if not name else str(bool(path)).lower(),
        })

with open(os.path.join(OUT, 'ZENODO_MANIFEST.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, COLS); w.writeheader(); w.writerows(rows)

KPI = ('publications', 'total_views', 'unique_views', 'total_downloads', 'unique_downloads')
snaps = sorted(d for d in os.listdir(SNAPS) if re.match(r'\d{4}-\d{2}-\d{2}', d) and os.path.isfile(os.path.join(SNAPS, d, 'kpi_snapshot.csv')))
tl, prev = [], None
for d in snaps:
    k = {r[0]: r[1] for r in csv.reader(open(os.path.join(SNAPS, d, 'kpi_snapshot.csv'))) if len(r) == 2}
    row = {'snapshot_date': d[:10], 'snapshot_folder': d, **{c: int(k[c]) for c in KPI}}
    row |= {f'delta_{c}': (row[c] - prev[c]) if prev else '' for c in KPI}
    row['note'] = 'community largely inaccessible on Zenodo (suspension 2026-12-19)' if d >= '2026-12-19' else ''
    tl.append(row); prev = row
with open(os.path.join(OUT, 'STATS_TIMELINE.csv'), 'w', newline='', encoding='utf-8') as fh:
    w = csv.DictWriter(fh, tl[0].keys()); w.writeheader(); w.writerows(tl)
print(len(records), 'records,', len(rows), 'manifest rows,', len(tl), 'snapshots')
