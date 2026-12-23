# Historical radio astronomy experiments

Use the [recorded event](#recorded-event) to compare a receiver capture with its log without an SDR. The [pulse notebooks](#pulse-notebooks) show how the search and background estimates evolved. The [block designs](#block-designs) preserve the implementations behind earlier experiments.

To detect events with a receiver, use the [NSF programs](https://github.com/WVURAIL/dspira-software/tree/main/applications/nsf) in DSPIRA software. The files here stay outside the installed package. All downloads are local to this repository.

## Recorded event

The [I/Q capture](records/21-02-01T150541_807.eve) and [event log](records/Event-21-02-01.log) record a trigger on February 1, 2021 at 15:05:41.807480 UTC in Green Bank. The capture header identifies an SDRPlay RSP1A, a pyramid horn, a center frequency of 1,422 MHz and a bandwidth of 8 MHz. The 4,096 rows after the header contain in-phase and quadrature values in that order.

To find this trigger in the log, match `EMJD` in the capture to the first column of the ten-field event row. Its modified Julian date is 59246.628956105204. Event 1 has a peak of 0.012797 and an RMS value of 0.002580 at the precision of the log. The six-field rows record status. A trigger alone does not identify its source.

The separate [hot](records/Hot.hot) and [cold](records/Cold.ast) spectra use a common grid of 2,048 frequencies. Read each data row as channel number, frequency in Hz and measured counts. Both headers identify a bubble-wrap horn and later acquisition times. Keep those samples separate from the pyramid-horn event and the [current observing settings](https://github.com/WVURAIL/dspira-software/tree/main/applications/nsf).

From the repository root, run the following check with Python 3. It checks the downloads, matches the event time and statistics, and compares both channel grids. It uses the standard library and does not execute the archived programs.

```sh
python3 scripts/check_experiments.py
```

## Pulse notebooks

[Download five saved notebook states](pulse-notebooks-2019.zip) from Andrew Dyck's 2019 transient project. The first three preserve intermediate work. Output counts refer to notebook output entries, including text and interactive display data.

| Notebook in the ZIP | Cells | Outputs | Related example |
|---|---:|---:|---|
| `checkpoint-dispersion.ipynb` | 61 | 33 | [Pulse generation and dispersion](../../examples/transients/pulsar-simulation.ipynb) |
| `checkpoint-search.ipynb` | 105 | 47 | [Dispersion-measure search](../../examples/transients/pulsar-search-development.ipynb) |
| `checkpoint-background.ipynb` | 106 | 51 | [Background comparison](../../examples/transients/pulsar-background-comparison.ipynb) |
| `simulation-original.ipynb` | 105 | 49 | [Pulsar simulation](../../examples/transients/pulsar-simulation.ipynb) |
| `background-original.ipynb` | 105 | 57 | [Background comparison](../../examples/transients/pulsar-background-comparison.ipynb) |

For the recorded calculations, inspect the saved cells with notebook trust disabled. The originals contain local file paths and interactive output, including HTML and JavaScript. For a new simulation, use the [portable examples and reference samples](../../examples/transients/README.md).

## Block designs

[Download the 2019 pulse blocks and bench](pulse-blocks-2019.zip). Compare the two implementations using the original directory names inside the ZIP.

- `gr-transient` contains the July 13 bench, its `dedispersion_oot` block sources and XML definitions, plus selected `gr-howto` examples and tests. The bench runs two inputs through `dedisperse_roll` and `Pulse_Detection`. The [July 17 bench](https://github.com/WVURAIL/transient-search/blob/15bb4bb807a49b5737a4b5045db397a7ddb1c81f/examples/transients/bench/legacy_bench.py) uses `radio_astro` to remove the dispersion instead. For a comparison of the designs, see the [bench notes](../../docs/transients/bench-notes.md).
- `gr-radio_astro` contains `Pulse_detection.py` and `Period_Pulse_detection.py` with their Companion definitions. Read the two threshold decisions and the handling of multiple input vectors before porting either block.

The conversion exercises retain the original `10e-26` literal, which evaluates to `1e-25`. Check units and scale factors before using them for calibration.

[Download receiver experiments](receiver-experiments.zip). Each folder uses the source branch name.

| Folder | Contents and use |
|---|---|
| `legacy-2021` | Inspect the GNU Radio 3.7-era `vmedian3` source and Companion definition. |
| `gr310-old` | Compare the Python vector median with the C++ implementation. |
| `gr310` | Compare the 6 MHz integration and mapping flowgraphs, generated code and settings. The `vselect` and `vsum` sources, headers and block definitions document the channel operations. |
| `systemp_calibration` | Follow the experimental calibration and dedispersion code alongside the spectrometer and block definition. |

In `NsfMap60`, `vselect` selects the middle half of the spectrum. The block named `vsum` scales the channel sum by the reciprocal of the selected width. Its Companion identifier is `radio_astra_vsum` in both the graph and the definition. The prototype work loops count input streams via `ninput_items.size()` and advance by individual samples. Before porting, test multiple distinct vectors, nonzero starting channels and output capacity. These design extracts omit the old module build systems.

## Sources and attribution

The [source manifest](manifest.json) records all 53 original files by repository, branch, revision, path, byte count and SHA-256 digest. Each ZIP includes a manifest for its members and copies of the relevant project notices. The archive keeps original file contents and uses shorter names for the notebooks.

- Andrew Dyck developed the transient notebooks, blocks and experiments. See [project contributors](../../examples/transients/CONTRIBUTORS.md) and [source notices](../../examples/transients/SOURCE-NOTICE.txt).
- Glen Langston contributed the 2021 records, receiver applications and vector-processing work. Relevant source files retain Quiet Skies LLC and GNU Radio notices. Kevin Bandura contributed the earlier calibration work.
- The [project notice](../../NOTICE) and [GPL text](../../LICENSE) accompany the software. File-specific terms remain in effect. Inclusion of a recording or notebook does not confer additional reuse rights.
