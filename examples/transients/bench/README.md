# Transient bench graphs

Andrew Dyck built these GNU Radio graphs in 2019 to test a pulse search on simulated data.
They now open and run in GNU Radio 3.10.

| File | Purpose | Expected result |
| --- | --- | --- |
| [dual-stream-detection.grc](dual-stream-detection.grc) | Pulse search with separate signal and noise paths | Prints `PULSAR DETECTED` and plots the pulses |
| [pipeline-comparison.grc](pipeline-comparison.grc) | The same search, plotted beside the notebook's saved result | Prints `PULSAR DETECTED` and plots the pulses |
| [full-detection-flowgraph.grc](full-detection-flowgraph.grc) | Signal-to-noise ratio for one dispersion measure (DM), using recorded noise | A ratio of about 3.7 at DM 20 |
| [pulsar-file-detection.grc](pulsar-file-detection.grc) | Search for a known pulse period in the spectrum, DM 1 to 200 | Prints `NO PULSAR DETECTED` |
| [noise-collection.grc](noise-collection.grc) | Records dedispersed noise | Writes an HDF5 file in your home folder |
| [spectrometer-bench.grc](spectrometer-bench.grc) | The spectrometer alone | Plots the spectrum |
| [legacy_bench.py](legacy_bench.py) | Python program: signal and noise side by side at DM 20 | Plots a ratio of about 3.7 |
| [bench-development.ipynb](bench-development.ipynb) | Original trial-and-error notebook | Kept with its saved results |
| [bench-development-python3.ipynb](bench-development-python3.ipynb) | Python 3 copy of that notebook | Compares two output files you supply; see [below](#python-3-copy-of-the-notebook) |

## Run a graph

1. [Install GNU Radio 3.10](../../../README.md#run-a-graph).
2. Download or clone the whole repository. The graphs read the [2019 samples](../README.md#reference-data) by relative path.
3. Open a graph in GNU Radio Companion and press Run.

To run the Python program, use `python3 legacy_bench.py`.

`noise-collection.grc` also needs the HDF5 recorder, `rail_hdf5_sink`, from [gr-rail](https://github.com/WVURAIL/gr-rail/blob/main/docs/installation.md).
Without gr-rail the graph opens and shows the recorder as a missing block, but you cannot run it.
Set `DSPIRA_OUTPUT_DIR` to save its file in another folder.
In `pulsar-file-detection.grc` the recorder is turned off, so that graph also runs without gr-rail.

Set `dms` to choose the DMs to try. The signal file gives its highest ratio near DM 600, although its original name says 60.
A graph that tries only low DMs therefore finds nothing in it.

## Python 3 copy of the notebook

[bench-development-python3.ipynb](bench-development-python3.ipynb) runs on current NumPy and Matplotlib.
It compares two float32 output files: `python_file` from the Python pulse search and `gnuradio_file` from GNU Radio.
Andrew Dyck's 2019 files are not included. Put your own files with these names next to the notebook.
It is saved without outputs.

These parts changed on December 21, 2026:

- `%matplotlib notebook` is now `%matplotlib inline`, which current Jupyter supports.
- The files are read with `np.fromfile` from the notebook's folder. Current SciPy no longer provides `scipy.fromfile` or `scipy.float32`.
- `numpy` is imported as `np`, the name the notebook uses.

## Changes from 2019

The retired blocks for dedispersion and pulse detection are now Python blocks inside each graph.
Double-click one to read or edit its code. Nothing else has to be installed for them.
Frame sizes are fixed in that code: 750 spectra of 400 channels.
`legacy_bench.py` has the same code in the file. It was a Python 2 program and now runs in Python 3.

On the 2019 samples, the ported blocks give the same results as the original Python code.
They differ from the original blocks in three places:

- The C++ `dedispersed` block placed some samples wrongly at the start of each frame. The ported block shifts them correctly.
- `Period_Pulse_detection` started some sections of the spectrum from the wrong place when their lengths were unequal. The ported block lines them up.
- The detection blocks stopped with an error when a frame had no peaks. The ported blocks count that frame as no detection.

`full-detection-flowgraph.grc` read a signal file as its recorded noise.
It now reads `noise-dedispersed-dm20.bin`, one frame recorded with `noise-collection.grc`.

The GNU Radio 3.7 versions are in the [Git history](https://github.com/WVURAIL/transient-search/tree/3f158dea3b6052c9e2005bc627da83afac970dbd/examples/transients/bench), with the Python 2 program.
Read the [bench notes](../../../docs/transients/bench.md) for the 2019 tests and figures.
