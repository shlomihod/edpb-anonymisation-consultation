# Replies to the EDPB consultation on anonymisation

A static page describing the 174 submissions to the EDPB public consultation on draft
[Guidelines 02/2026 on Anonymisation](https://www.edpb.europa.eu/public-consultations/guidelines-022026-on-anonymisation_en).

**Page:** https://shlomi.hod.xyz/edpb-anonymisation-consultation/

> **Made by an AI model and only lightly checked by a human.** Claude Opus 5.5 produced this end to end: it read and
> labelled the submissions, ran the counts, and wrote the charts and text. Some of it will be wrong. Read the
> original submissions before relying on or quoting anything here.

- `docs/` is the published page: one self-contained HTML file.
- `links.csv` and `download.py` fetch the submissions from the EDPB website.
- `submissions.csv` has one row per submission.
- `analysis/` has the codebook, the labels, the scripts and the page source. See `analysis/README.md`.

## The submissions themselves

This repository does not contain the submissions or their text, only links, labels, summaries and one short quote
from each. The documents are public on the EDPB website but belong to their authors. To get your own copies:

```
python3 download.py                  # all 174 PDFs (57 MB) into submissions/
python3 download.py --ids 1734 1839  # only some
```

The script waits a second between files and compares each one with the copy used here.

If you wrote one of the submissions and want something about it corrected, please open an issue.

Font: Schibsted Grotesk (SIL Open Font License). Map outlines: Natural Earth.
