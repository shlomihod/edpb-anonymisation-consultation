# How the page was built

- `../docs/index.html` is self-contained: data, code and font are embedded, and it loads nothing from other sites.
- `../submissions.csv` has one row per submission. `direction` runs from -2 (much looser) to 2 (much tighter). Rows with `counted` = no are left out of the direction, topic, length and citation counts.
- `codebook.md` and `AGENT_BRIEF.md` are the instructions used for labelling. `coded/b0.json` to `b9.json` hold the labels, `dbl.json` the second labelling of 20 submissions.
- `scripts/build_data.py` merges everything into `data.json`; `scripts/build_page.py` puts it into `page/template.html` and `page/app.js`; `scripts/build_geo.mjs` prepares the map.
- The scripts ran in a temporary folder. Paths were changed to `work/` afterwards and the scripts were not run again in this layout. The extracted texts are not included; `../download.py` fetches the PDFs they come from.
- To remove the "my reply" marks, set `MINE` to 0 in `page/app.js` and rebuild.
