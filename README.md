# Transient search

Notebooks, notes and records for finding pulsars and fast radio bursts (FRBs).

Andrew Dyck developed the search at West Virginia University in 2019. Pranav Sanghavi set up and documented the project.

![A simulated pulse train with noise, spread out in time by dispersion](docs/images/transients/simulations/dispersed-pulse-with-noise-dm-400.png)

*A simulated pulse train with noise. Dispersion delays the lower frequencies, and the search has to undo that delay.*

## What is here

| Folder | Contents |
| --- | --- |
| [examples/transients](examples/transients/) | Notebooks that simulate and search for a pulsar, with some of their 2019 results |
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
git clone --branch transient-search --single-branch https://github.com/WVURAIL/gr-transient.git transient-search
cd transient-search
```

## Run a notebook

```sh
sudo apt-get install jupyter-notebook python3-scipy python3-matplotlib
jupyter notebook examples/transients/pulsar-simulation.ipynb
```

Then run all cells. Each notebook needs about 10 GB of memory.

To run the search in GNU Radio, use the [flowgraphs in gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/gr-rail/examples/transient).

## Related work

- [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/gr-rail): the lab's GNU Radio blocks and programs, with the [2019 pulse search as flowgraphs](https://github.com/WVURAIL/gr-radio_astro/tree/gr-rail/examples/transient) and the simulated data
- [gr-transient](https://github.com/WVURAIL/gr-transient): Andrew Dyck's original 2019 project, kept as it was on the `main` branch of this repository

The [repository notes](docs/organization.md) explain file names and earlier paths.
