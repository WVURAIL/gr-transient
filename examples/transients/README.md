# Transient simulation examples

Research notebooks, simulation data, and bench references from Andrew Dyck's 2019 transient project.
Classroom programs are in [dspira-software](https://github.com/WVURAIL/dspira-software).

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
The [dedispersion block](../../README.md#install-the-dedispersion-block) here and the `detect` block in [lightwork-software](https://github.com/WVURAIL/lightwork-software) are separate C++ code. They do not reproduce these notebooks.

## Reference data

The six 2019 files in [data/pulse-simulation-2019](data/pulse-simulation-2019/) preserve their original bytes.
Shorter filenames describe each processing stage; the original names remain in the source manifest.

| Current filename | Original suffix | Recorded writer format |
| --- | --- | --- |
| [signal-int16.bin](data/pulse-simulation-2019/signal-int16.bin) | `.bin` | Interleaved signed 16-bit complex samples |
| [noise-int16.bin](data/pulse-simulation-2019/noise-int16.bin) | `_noise.bin` | Interleaved signed 16-bit complex samples |
| [integrated-fft.bin](data/pulse-simulation-2019/integrated-fft.bin) | `_integrated_FFT.bin` | Version-dependent; see below |
| [dispersed.bin](data/pulse-simulation-2019/dispersed.bin) | `_dispersed.bin` | Later notebook writes float32 |
| [correlation.bin](data/pulse-simulation-2019/correlation.bin) | `_corr.bin` | Later notebook writes float32 |
| [snr.bin](data/pulse-simulation-2019/snr.bin) | `_SNR.bin` | Producer not identified |

[noise-dedispersed-dm20.bin](data/pulse-simulation-2019/noise-dedispersed-dm20.bin) was made in 2026 from `noise-int16.bin` with [noise-collection.grc](bench/noise-collection.grc).
It holds one frame of 750 float32 samples, dedispersed at DM 20.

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
- [Bench graphs for GNU Radio 3.10](bench/README.md)
- [Full detection flowgraph](bench/dual-stream-detection.grc)

The original notes describe the older experiment and may reference its former paths.
The bench graphs run in GNU Radio 3.10 on the 2019 samples. They hold their own copies of the retired blocks.
Do not install the retired block packages.

Original credits and notices are retained in CONTRIBUTORS.md and SOURCE-NOTICE.txt.
See LICENSE.txt and notices within individual files for licensing.

The dual-stream graph has separate signal and noise processing paths.
The other detection graph, bench/full-detection-flowgraph.grc, compares the signal with recorded noise.
