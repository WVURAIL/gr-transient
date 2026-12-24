# Transient simulation examples

Research notebooks and simulation data from Andrew Dyck's 2019 transient project.
The GNU Radio graphs of the project are in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient).

## Notebooks

- [Pulsar simulation](pulsar-simulation.ipynb): pulse generation, dispersion, channelization, and a dispersion-measure search.
- [Background comparison](pulsar-background-comparison.ipynb): an alternative noise-subtraction method with correlation outputs.
- [Search development](pulsar-search-development.ipynb): earlier peak-search and averaging heuristics for comparison.

Use Python 3, Jupyter, NumPy, SciPy, and Matplotlib.
Start Jupyter in this directory. Outputs go to generated/; the original samples in data/ stay untouched.
The notebooks simulate high-rate signals and can allocate large arrays: each needs about 10 GB of memory and runs in about two minutes.

The [research archive](../../reference/experiments/README.md#pulse-notebooks) preserves five original notebook states with saved outputs and the earlier detection blocks.
The examples here use portable paths and integer sample counts, with old outputs cleared.
Each notebook runs from top to bottom with current NumPy, SciPy and Matplotlib. The research algorithms have not been validated.
Dependencies remain unpinned; random seeds and the original environment were not recorded.
Circular shifts, peak-selection heuristics, and noise estimates need review before scientific use.

## Reference data

The project saved six files in 2019. They keep their original bytes.
Three of them are in gr-rail, next to the graphs that read them. The others are in [data/pulse-simulation-2019](data/pulse-simulation-2019/).
Shorter filenames describe each processing stage; the original names remain in the source manifest.

| Current filename | Original suffix | Recorded writer format |
| --- | --- | --- |
| [signal-int16.bin](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/examples/transient/data/signal-int16.bin) in gr-rail | `.bin` | Interleaved signed 16-bit complex samples |
| [noise-int16.bin](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/examples/transient/data/noise-int16.bin) in gr-rail | `_noise.bin` | Interleaved signed 16-bit complex samples |
| [integrated-fft.bin](data/pulse-simulation-2019/integrated-fft.bin) | `_integrated_FFT.bin` | Version-dependent; see below |
| [dispersed.bin](data/pulse-simulation-2019/dispersed.bin) | `_dispersed.bin` | Later notebook writes float32 |
| [correlation.bin](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/examples/transient/data/correlation.bin) in gr-rail | `_corr.bin` | Later notebook writes float32 |
| [snr.bin](data/pulse-simulation-2019/snr.bin) | `_SNR.bin` | Producer not identified |

The filename parameters are historical labels, not independently verified metadata.
Notebook parameters changed during development, so rerunning them need not reproduce these samples.
The .bin and _noise.bin writers use interleaved signed 16-bit real and imaginary samples.
Later notebooks write _integrated_FFT.bin, _dispersed.bin, and _corr.bin as float32 arrays.
The earlier search notebook instead writes integrated spectra as int16.
The stored files have no headers; confirm layout, endianness, and producing version before analysis.
The program that wrote _SNR.bin is not known.
See [source-manifest.json](source-manifest.json) for original paths, byte counts, and checksums.
The [file map](../../docs/file-map.json) connects those paths to the current filenames.

## Notes and bench material

- [Original simulation explanation](../../docs/transients/simulation-notes.md)
- [Original bench procedure](../../docs/transients/bench-notes.md)
- [Plot descriptions](../../docs/transients/plot-notes.md)
- [Existing diagnostic plots](../../docs/transients/pipeline.md)
- [Notebooks for the bench tests](bench/README.md)
- [Graphs for GNU Radio 3.10](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient), in gr-rail

The original notes describe the older experiment and may reference its former paths.

Original credits and notices are retained in CONTRIBUTORS.md and SOURCE-NOTICE.txt.
See LICENSE.txt and notices within individual files for licensing.
