# Repository notes

## Names

- Documents, images and folders use lowercase names with hyphens. Python files use underscores.
- Figures are in `docs/images`, grouped by topic. Identical figures are stored once.

## Original records

The 2019 data, notebooks and figures, the 2018 notes and the files in [reference/experiments](../reference/experiments/README.md) keep their original bytes.
Changed copies have their own names, such as `-python3`.

## Earlier paths

Most files were copied from `gr-transient` and `gr-radio_astro`. [file-map.json](file-map.json) gives the current place of each earlier path.
This is the `transient-search` branch of `gr-transient`. Until December 23, 2026 it was a repository of its own, called `radio-research-software` and then `transient-search`. It also held GNU Radio blocks, graphs and Glen Langston's programs. Those are now in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/gr-rail), with the data that the graphs read.

## Checks

Run these after a change:

- `python3 scripts/check_repository.py` checks the file map and links.
- `python3 scripts/check_experiments.py` checks that the original records are unchanged.
