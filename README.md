# Transient search

Notebooks, GNU Radio graphs and data for finding pulsars and fast radio bursts (FRBs).

Andrew Dyck developed the search at West Virginia University in 2019. Pranav Sanghavi set up and documented the project.

![A simulated pulse train with noise, spread out in time by dispersion](docs/images/transients/simulations/dispersed-pulse-with-noise-dm-400.png)

*A simulated pulse train with noise. Dispersion delays the lower frequencies, and the search has to undo that delay.*

## Find what you need

| Folder | Contents |
| --- | --- |
| [examples/transients](examples/transients/) | Notebooks that simulate and search for a pulsar, the 2019 samples, and [graphs for GNU Radio 3.10](examples/transients/bench/) |
| [docs/transients](docs/transients/) | How the search works, with [figures](docs/images/) and the [first notebooks](docs/transients/early-notebooks-2019/) |
| [reference/experiments](reference/experiments/) | A recorded event from 2021, and the original notebooks and block designs |
| [docs/rfi](docs/rfi/buckhannon-field-test-2018/), [docs/interferometry](docs/interferometry/) | Pranav Sanghavi's 2018 notes on radio interference, telescope beams and interferometry |
| [lib](lib/), [include](include/), [python](python/), [grc](grc/) | A dedispersion block for GNU Radio, in C++ and GNU Radio's standard package layout |

You can [read the notebooks online](https://rail.wvu.edu/dspira/research-examples/) without installing anything.
They are research code, and the search has not been validated.

## Install the dedispersion block

The notebooks and graphs above do not need this block. It is for your own graphs in GNU Radio 3.10 on Ubuntu 22.04, 24.04 or 26.04.

```sh
sudo apt-get update
sudo apt-get install gnuradio-dev cmake build-essential git python3-yaml
```

```sh
git clone https://github.com/WVURAIL/transient-search.git
cd transient-search
cmake -S . -B build -DPYTHON_EXECUTABLE=/usr/bin/python3
cmake --build build
ctest --test-dir build --output-on-failure
sudo cmake --install build
sudo ldconfig
python3 -c "from gnuradio import transient_search; print(transient_search.__file__)"
```

The block appears in GNU Radio Companion under **Transient search**.
Its identifier is still `radio_astro_dedispersion`, so graphs saved with `gr-radio_astro` open here too.

## Related repositories

- [lightwork-software](https://github.com/WVURAIL/lightwork-software): Glen Langston's programs for hydrogen spectra and event detection
- [dspira-software](https://github.com/WVURAIL/dspira-software): telescope programs for classrooms
- [gr-transient](https://github.com/WVURAIL/gr-transient): Andrew Dyck's original 2019 project, kept as it was
- [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro): the older GNU Radio package that the dedispersion block comes from

The [repository notes](docs/organization.md) explain file names and earlier paths.
