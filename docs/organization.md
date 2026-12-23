# Repository notes

## Names

- Documents, images and folders use lowercase names with hyphens. Python files use underscores.
- Each graph in [bench](../examples/transients/bench/) has its file name as its ID, with underscores for hyphens.
- Figures are in `docs/images`, grouped by topic. Identical figures are stored once.

## Original records

The 2019 samples, notebooks and figures, the 2018 notes and the files in [reference/experiments](../reference/experiments/README.md) keep their original bytes.
Changed copies have their own names, such as `-python3`.

## Earlier paths

Most files were copied from `gr-transient` and `gr-radio_astro`. [file-map.json](file-map.json) gives the current place of each earlier path.
Until December 2026 this repository was called `radio-research-software` and also held GNU Radio blocks and Glen Langston's programs. Those are now in [gr-rail](https://github.com/WVURAIL/gr-rail).

## Checks

Run these after a change:

- `python3 scripts/check_repository.py` checks the file map, links and graph IDs.
- `python3 scripts/check_experiments.py` checks that the original records are unchanged.
- `python3 scripts/check_graphs.py` generates the bench graphs with GNU Radio. It needs gr-rail, or `GRC_BLOCKS_PATH` set to the `grc` folder of a copy of it.
