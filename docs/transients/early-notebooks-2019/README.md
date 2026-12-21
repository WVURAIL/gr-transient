# Early transient notebooks, 2019

Andrew Dyck wrote these four notebooks in June 2019, early in the [gr-transient](../gr-transient.md) project.
Together they build up the simulation: a pulse is generated at radio frequency, mixed to baseband, dispersed, channelized and searched over trial dispersion measures (DMs).
Four plots saved in the same folder are kept with them.

## Read the record

| Notebook | Cells | Contents |
| --- | ---: | --- |
| [Analogue chain simulator](analogue-chain-simulator.ipynb) | 17 | The analogue front end alone: a Gaussian noise pulse sampled at 12 GHz, band-limited to 1395–1405 MHz, mixed to baseband, low-pass filtered and downsampled to 10 MHz |
| [Pulsar detection algorithm](pulsar-detection-algorithm.ipynb) | 10 | An unfinished start on detection: a 4096-sample Gaussian pulse and one dispersion-delay estimate; the remaining cells are empty |
| [Pulsar simulator](pulsar-simulator.ipynb) | 57 | The first full simulation, headed "FRB Pipeline Simulation": the analogue chain, 30 repeated pulses, dispersion at DM 600, a 400-channel spectrometer and a brute-force search over DMs 400 to 799 |
| [Pulsar simulator, correct dispersion technique](pulsar-simulator-correct-dispersion.ipynb) | 111 | The later June version; it writes the two PDF plots below and two of the sample files |

- [Original paths, checksums and commits](provenance.json)

Plots in [images/transients/early-notebooks-2019](../../images/transients/early-notebooks-2019/):

- [Dispersed pulse (PDF)](../../images/transients/early-notebooks-2019/dispersed-pulse.pdf) and [with noise (PDF)](../../images/transients/early-notebooks-2019/dispersed-pulse-with-noise.pdf), written by the correct-dispersion notebook
- [Dispersed pulse, labelled DM 400](../../images/transients/early-notebooks-2019/dispersed-pulse-dm-400.png) and [with noise](../../images/transients/early-notebooks-2019/dispersed-pulse-with-noise-dm-400.png)

All four plots are titled "Dispersed downsampled mixed pulsar (DM=600)", regardless of filename.
The similarly named figures in [images/transients/simulations](../../images/transients/simulations/) are different files.

## Use

The notebooks hold no saved outputs except one number in the detection notebook.
They were written for Python 3.6.
Three of them pass float sample counts to `numpy.linspace`, which current NumPy rejects.
The two simulators save their output to absolute paths under the author's home directory.
These notebooks are a historical record and are not maintained. For a working simulation, use the [transient examples](../../../examples/transients/README.md).
Python 3 copies of three of them run on current NumPy, SciPy and Matplotlib: [analogue chain simulator](analogue-chain-simulator-python3.ipynb), [pulsar detection algorithm](pulsar-detection-algorithm-python3.ipynb) and [pulsar simulator](pulsar-simulator-python3.ipynb). Each lists its changes in its first cell. The two simulators need about 9 GB of memory.
The correct-dispersion notebook is the original of [pulsar-search-development.ipynb](../../../examples/transients/pulsar-search-development.ipynb), which has portable paths and integer sample counts.

## Sources and attribution

Imported from the `jupyter/` folder of [WVURAIL/gr-transient](https://github.com/WVURAIL/gr-transient/tree/1b1ba13bdcd4498a070205c89ad14d58d552eec7/jupyter).
All eight files keep their original bytes; only their names changed, and the provenance record lists the original names.
Git history attributes every file to commits by Andy between 7 and 25 June 2019, and the gr-transient README lists Andrew Dyck as a contributor.
Earlier revisions of some of these files remain in the gr-transient history.

See the [project contributors](../../../examples/transients/CONTRIBUTORS.md) and [source notices](../../../examples/transients/SOURCE-NOTICE.txt).
The notebooks and plots carry no license notice of their own.
This historical import does not assign them the software repository's GPL license.
