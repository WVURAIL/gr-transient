# Radio research software

[![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.14583457.svg)](https://doi.org/10.5281/zenodo.14583457)

Research applications and GNU Radio blocks for radio astronomy with software-defined receivers.
This repository was formerly named `gr-radio_astro`.

## What belongs here

- NSF Integrate and Detect applications for spectral acquisition and event recording.
- Research blocks for integration, event detection, median filtering, and dedispersion.
- Transient simulation notebooks, reference data, and bench graphs.

Classroom telescope applications and all twelve DSPIRA processing blocks are in
[dspira-software](https://github.com/WVURAIL/dspira-software).
They are installed together from that repository.
Board designs belong in [dspira-hardware](https://github.com/WVURAIL/dspira-hardware).

The [DSPIRA website](https://rail.wvu.edu/dspira/) provides classroom installation and observing instructions.
The [LightWork memo series](https://rail.wvu.edu/lightwork/) documents research and instrument development.

## Installing from source

The research package targets GNU Radio 3.10. On Ubuntu 22.04, 24.04 or 26.04, install dependencies:

```sh
sudo apt-get update
sudo apt-get install gnuradio-dev gr-osmosdr airspy cmake build-essential pkg-config libboost-all-dev libgmp-dev liborc-0.4-dev libsndfile1-dev python3-dev python3-numpy python3-h5py python3-ephem pybind11-dev python3-pybind11
```

Clone, build, test, and install:

```sh
git clone https://github.com/WVURAIL/radio-research-software.git
cd radio-research-software
cmake -S . -B build -DPYTHON_EXECUTABLE=/usr/bin/python3
cmake --build build
ctest --test-dir build --output-on-failure
sudo cmake --install build
sudo ldconfig
python3 -c "from gnuradio import radio_astro; print(radio_astro.__file__)"
```

The Python module remains `gnuradio.radio_astro` for compatibility with research applications.
The repository name does not change the research block identifiers or C++ interface.
Leave the old repository name unused so that GitHub keeps redirecting it here.

## Find what you need

| Folder | Contents |
| --- | --- |
| [applications/nsf](applications/nsf/) | Spectral acquisition and event recording applications, with shared observing settings |
| [examples](examples/) | Receiver and vector demonstrations, transient notebooks, reference data, and bench graphs |
| [python/radio_astro](python/radio_astro/) | Installed Python blocks, astronomy utilities, and native bindings |
| [lib](lib/) and [include](include/gnuradio/radio_astro/) | Native block implementations and public C++ headers |
| [grc](grc/) | GNU Radio Companion block definitions |
| [tests](tests/) | The nine research block QA tests |
| [scripts](scripts/) | Repository catalog and naming checks |
| [data](data/) | Timestamped telescope spectra |
| [docs](docs/) | Research notes, figures, migration guidance, and history |
| [reference](reference/) | Historical observations, research code, timing configuration and uninstalled Python utilities |

Start with the [NSF application catalog](applications/nsf/README.md) or the [example catalog](examples/README.md).
Some historical flowgraphs require retired blocks or an older GNU Radio environment.
Their catalogs distinguish these references from the tested library.

See [organization and naming](docs/organization.md) for conventions and the old-to-new file map.

## History

The [research archive](reference/experiments/README.md) connects a 2021 I/Q capture to its event log.
It also includes original calibration spectra, saved pulsar notebooks and earlier GNU Radio block designs.
Each source file has a recorded revision and SHA-256 checksum.

Earlier import records and branch notes remain available in Git history.
Old tags preserve earlier environments, including the GNU Radio 3.8 releases.
The published DOI and original notices remain unchanged.
