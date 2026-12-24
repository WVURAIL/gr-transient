# Finding pulsars and fast radio bursts

Notebooks, notes and records of a search for pulsars and fast radio bursts (FRBs).

**Who it is for:** students and researchers who want to see how such a search works. The notebooks use simulated signals, so you need no telescope. This is research code, and the search has not been validated.

**Where to read it:** [rail.wvu.edu/dspira/research-examples](https://rail.wvu.edu/dspira/research-examples/) shows the notebooks without installing anything.

**Related:** gr-rail, in [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient), has the 2019 pulse search as flowgraphs, and the simulated data.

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

## Get the files

These commands are for Ubuntu 22.04, 24.04 or 26.04:

```sh
sudo apt-get update
sudo apt-get install git
git clone --branch new-site --single-branch https://github.com/WVURAIL/gr-transient.git
cd gr-transient
```

## Run a notebook

```sh
sudo apt-get install jupyter-notebook python3-scipy python3-matplotlib
jupyter notebook examples/transients/pulsar-simulation.ipynb
```

Then run all cells. Each notebook needs about 10 GB of memory.

To run the search in GNU Radio, use the [flowgraphs in gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient).

## Which repository do you need?

Each part of the lab's telescope projects has a page on the website and a repository:

| You want to | On the website | Repository |
| --- | --- | --- |
| Teach a class with ready activities and worksheets | [For teachers](https://rail.wvu.edu/dspira/teach/) | [cra](https://github.com/WVURAIL/cra/tree/new-site) |
| Learn the subject, from signals to observations | [Course](https://rail.wvu.edu/dspira/course/) | [dspira](https://github.com/WVURAIL/dspira/tree/new-site) |
| Build a horn telescope and observe with it | [Build a telescope](https://rail.wvu.edu/dspira/start/) | [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site) |
| Run the telescope software, or use its GNU Radio blocks | [Telescope software](https://rail.wvu.edu/dspira/software/) | [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site), where the package is called gr-rail |
| Make the telescope's amplifier | [Amplifier](https://rail.wvu.edu/dspira/hardware/) | [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) |
| Read what other telescope builders made and measured | [LightWork memos](https://rail.wvu.edu/lightwork/) | [lightwork](https://github.com/WVURAIL/lightwork/tree/new-site) |
| See how a search for pulsars works | [Pulsar search](https://rail.wvu.edu/dspira/research-examples/) | **This one** |
| Change the website itself | [rail.wvu.edu](https://rail.wvu.edu/) | [rail.wvu.github.io](https://github.com/WVURAIL/rail.wvu.github.io) |

[This picture](https://github.com/WVURAIL/rail.wvu.github.io/blob/main/.github/REPOSITORIES.md) shows how they fit together.

## Two versions

This is the `new-site` branch, with the current version. The [`main` branch](https://github.com/WVURAIL/gr-transient) keeps Andrew Dyck's original 2019 project, with a notice about the new website.
The [repository notes](docs/organization.md) explain file names and earlier paths.
