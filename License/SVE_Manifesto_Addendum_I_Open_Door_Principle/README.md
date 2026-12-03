# 🚪 S.V.E. Manifesto — Addendum I: The Open-Door Principle — Signed & Timestamped Release

**S.V.E. Entry 009.999** · Supplement to the signed S.V.E. Manifesto *Open Knowledge, No Secret Enclosure* v1.0

> Any intervention affecting human consciousness, attention, and will must enter “through the door” and in the light — via transparent disclosure of purpose, informed consent, and independent audit. — Addendum I, §II (cf. John 10:1)

## ✅ Signed, 2026-12-03

*Signed via DigiDoc4 (eIDAS/QES, Estonian ID card, issuer ESTEID2018 / SK ID Solutions AS). The signing time in `META-INF/signatures0.xml` is **2026-12-03T18:29:59Z (19:29:59 CET)**, and the signature also carries its own RFC 3161 timestamp. Both the `.pdf` and the `.asice` were submitted separately to OpenTimestamps on the same day. The `.asice` is the authoritative signed artifact. The `.pdf` is the signed content copy.*

*All sizes, SHA-256 and MD5 values below were computed directly from the supplied files, not copied forward. They were also cross-checked as follows:*
- *The standalone `.pdf` is byte-identical to the PDF inside the `.asice`. As with every earlier release, DigiDoc4 wraps the original PDF in the container instead of rewriting it.*
- *The SHA-256 digest that the signature covers matches the `.pdf` below.*
- *The digest each `.ots` proof commits to matches the file it is named after.*

**Legal relationship.** Like the Manifesto it supplements, this Addendum is a signed ethical and policy statement. It is **non-operative**, and it does not alter the License. That means it changes neither v5.5, which is operative until v6.0 takes effect, nor the signed v6.0, whose Effective Date is **22 December 2026, 21:22 CET**. Under its own §VIII, its tests bind within the S.V.E. terms only to the extent that an operative S.V.E. instrument incorporates it.

| File | Size | SHA-256 | MD5 | Timestamp Proof |
|------|------|---------|-----|-----------------|
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf` | 91,147 B | `32f57692e41cd58da38ec2ab01df9dcb55b0e57bf78e9a0cca2dbfbfe3b101e3` | `92033f7d70c21170034094c7aa8de8cd` | [OpenTimestamps (.ots)](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf.ots) |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice` | 94,438 B | `68e04c77c35a0d4e5596db51805f98932586c228d649436c0e36cb7f71c02fbf` | `3b0ee983705b67edbc8dbeefb4d228c8` | [OpenTimestamps (.ots)](SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice.ots) — authoritative signed artifact |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf.ots` | 724 B | `b6e03d5da14bc62e188da427d1dd997edba19304005d6085e9942e7195f657e7` | `f788bc1353dc0304ec24652e6d7fa70e` | *(hash of the proof file itself, pre-upgrade)* |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice.ots` | 829 B | `f6fb3121e0fb94f4b67f60f5a4c43d0ff8f4284f83d922cd4e244c67b137f423` | `ef427dabca83d3a509e150ee1f905f50` | *(hash of the proof file itself, pre-upgrade)* |

**Timestamp status — open item.** At the time of writing, both proofs are still *pending* in the calendars (alice, bob, finney) and are not yet anchored in a Bitcoin block. After anchoring, run `ots upgrade` on both proofs. The upgraded `.ots` files will have new bytes, so the two *pre-upgrade* proof-file hashes above have to be recomputed then and replaced in this table and in `SHA256SUMS.txt`. The `.pdf` and `.asice` hashes do not change.

## 🔗 Parent Document

| File | SHA-256 | Location |
|------|---------|----------|
| `SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.pdf` | `1b9fecd6926d1186da6759ea452e89032802d0e745d184bbee531e79094d227b` | repository root |
| `SVE_Manifesto_Open_Knowledge_No_Secret_Enclosure_v1.0.asice` | `5813d1bb8260b9684ece2b65528de8ccd9a591d74f0766feb0f57f6bfd79b0dc` | repository root — authoritative signed artifact |

- **Earlier public record of the Principle:** https://doi.org/10.5281/zenodo.24710586
- **Registry:** https://zenodo.org/communities/sve. Zenodo relation for this record: `IsSupplementTo` → the Manifesto v1.0.

## 📄 Contents

| File | Description |
|------|-------------|
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf` | ✅ Signed-content PDF — Addendum I, The Open-Door Principle (EN, with Annex A in RU) |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice` | ✅ Qualified Electronic Signature (QES) container — authoritative signed artifact |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf.ots` | ✅ OpenTimestamps proof (Bitcoin anchor pending) |
| `SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice.ots` | ✅ OpenTimestamps proof (Bitcoin anchor pending) |
| `README.md` | Context and verification guide (this file) |

## 📌 Entries for `SHA256SUMS.txt`

```
32f57692e41cd58da38ec2ab01df9dcb55b0e57bf78e9a0cca2dbfbfe3b101e3  SVE_Manifesto_Addendum_I_Open_Door_Principle/SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.pdf
68e04c77c35a0d4e5596db51805f98932586c228d649436c0e36cb7f71c02fbf  SVE_Manifesto_Addendum_I_Open_Door_Principle/SVE_Manifesto_Addendum_I_Open_Door_Principle_v1.0.asice
```

## 🔍 Verify

**Web:** [https://opentimestamps.org/](https://opentimestamps.org/) · Signature: open the `.asice` in [DigiDoc4](https://www.id.ee/en/article/install-id-software/)

**CLI** (run inside this folder):
```bash
sha256sum *.pdf *.asice                       # cross-check against the table above
unzip -p *.asice '*.pdf' | sha256sum          # must equal the standalone .pdf hash
ots upgrade *.ots && ots verify <filename>.ots
```

The cryptographic checks (`ots verify` and DigiDoc4) are authoritative. This table is not.

*By their fruits you will know them. — Matthew 7:20*
