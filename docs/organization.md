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
Until December 2026 this repository was called `radio-research-software` and also held Glen Langston's programs. Those are now in [lightwork-software](https://github.com/WVURAIL/lightwork-software).

Run `python3 scripts/check_repository.py` to check the file map, links and graph IDs.

## Add a block

The dedispersion block has GNU Radio's standard package layout. The package is `gr-transient_search`, and Python loads it with `from gnuradio import transient_search`.
GNU Radio's own tool makes the files for a new block, for example `gr_modtool add square_ff`. End the name with the input and output types: `ff` is float in and out, `cc` is complex in and out, and a `v` means vectors.
Keep the ID of the existing block, `radio_astro_dedispersion`, because saved graphs look for it.
