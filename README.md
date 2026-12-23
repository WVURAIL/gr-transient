# Transient search

Notebooks, GNU Radio graphs and data for finding pulsars and fast radio bursts (FRBs).

Andrew Dyck developed the search at West Virginia University in 2019. Pranav Sanghavi set up and documented the project.

![A simulated pulse train with noise, spread out in time by dispersion](docs/images/transients/simulations/dispersed-pulse-with-noise-dm-400.png)

*A simulated pulse train with noise. Dispersion delays the lower frequencies, and the search has to undo that delay.*

## What is here

| Folder | Contents |
| --- | --- |
| [examples/transients](examples/transients/) | Notebooks that simulate and search for a pulsar, the 2019 samples, and [graphs for GNU Radio 3.10](examples/transients/bench/) |
| [docs/transients](docs/transients/) | How the search works, with [figures](docs/images/) and the [first notebooks](docs/transients/early-notebooks-2019/) |
| [reference/experiments](reference/experiments/) | A recorded event from 2021, and the original notebooks and block designs |
| [docs/rfi](docs/rfi/buckhannon-field-test-2018/), [docs/interferometry](docs/interferometry/) | Pranav Sanghavi's 2018 notes on radio interference, telescope beams and interferometry |

You can [read the notebooks online](https://rail.wvu.edu/dspira/research-examples/) without installing anything.
They are research code, and the search has not been validated.

## Get the files

These commands are for Ubuntu 22.04, 24.04 or 26.04:

```sh
sudo apt-get update
sudo apt-get install git
git clone https://github.com/WVURAIL/transient-search.git
cd transient-search
```

## Run a graph

Install GNU Radio 3.10, open a graph in GNU Radio Companion and press Run:

```sh
sudo apt-get install gnuradio gir1.2-gtk-3.0
gnuradio-companion examples/transients/bench/dual-stream-detection.grc
```

This one searches the 2019 samples, prints `PULSAR DETECTED` and plots the pulses. The [bench page](examples/transients/bench/) describes the other graphs.

`noise-collection.grc` also needs the HDF5 recorder from gr-rail, the lab's GNU Radio package. [Install gr-rail](https://github.com/WVURAIL/gr-rail/blob/main/docs/installation.md) to use that graph.

## Run a notebook

```sh
sudo apt-get install jupyter-notebook python3-scipy python3-matplotlib
jupyter notebook examples/transients/pulsar-simulation.ipynb
```

Then run all cells. Each notebook needs about 10 GB of memory.

## Related repositories

- [gr-rail](https://github.com/WVURAIL/gr-rail): the lab's GNU Radio blocks and programs, with the dedispersion block that used to be here
- [gr-transient](https://github.com/WVURAIL/gr-transient): Andrew Dyck's original 2019 project, kept as it was

The [repository notes](docs/organization.md) explain file names and earlier paths.
