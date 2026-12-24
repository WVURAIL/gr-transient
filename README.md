# Finding pulsars and fast radio bursts

Two notebooks about finding pulsars, an explanation of the search, and results from 2019.

**Who it is for:** students and researchers who want to see how a search for pulsars and fast radio bursts (FRBs) works. Both notebooks use simulated signals, so you need no telescope. This is research code, and the search has not been validated.

**GNU Radio:** the blocks and flowgraphs of this search are in [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient), on its branch `new-site`.

**On the web:** [rail.wvu.edu/dspira/research-examples](https://rail.wvu.edu/dspira/research-examples/) shows the notebook without installing anything.

![Simulated pulses in a plot of frequency against time. Each one is a slanted line](docs/images/dispersed-pulses.png)

*Simulated pulses. On the way through space, the low frequencies of a pulse fall behind the high ones. The search has to undo this delay.*

## What is here

| File | What it holds |
| --- | --- |
| [Recover a periodic pulse](notebooks/pulse-folding.ipynb) | A short exercise in aligning channels, folding pulses and averaging complex spectra |
| [Pulsar simulation](notebooks/pulsar-simulation.ipynb) | The notebook. It makes the signal of a pulsar and looks for it |
| [How the search works](docs/how-the-search-works.md) | The same search step by step, in Python and in GNU Radio |
| [Results from 2019](docs/results.md) | A real pulsar, three simulated ones, and an observation with the 40-foot telescope in Green Bank |
| [Radio interference in Buckhannon (PDF)](docs/rfi-test-buckhannon-2018.pdf) | Pranav Sanghavi's measurement at three places in Buckhannon, West Virginia, on March 29, 2018 |

## Run the notebooks

For a short introduction, start with [Recover a periodic pulse](notebooks/pulse-folding.ipynb). The calculations need only NumPy. See the [observing notes](notebooks/README.md) for instructions and tests.

### Run the 2019 simulation

On Ubuntu 22.04, 24.04 or 26.04:

```sh
sudo apt-get update
sudo apt-get install git jupyter-notebook python3-scipy python3-matplotlib
git clone --branch new-site https://github.com/WVURAIL/transient-search.git
cd transient-search
jupyter notebook notebooks/pulsar-simulation.ipynb
```

Then run all cells. This needs about 5 GB of memory and takes a minute or two.

## Who wrote it

Andrew Dyck wrote the search in 2019 at West Virginia University, and Pranav Sanghavi set up the project.
Their [original files](https://github.com/WVURAIL/transient-search/tree/5312c5d) are in the history of this repository.

Questions: [rail@wvu.edu](mailto:rail@wvu.edu) or an [issue](https://github.com/WVURAIL/transient-search/issues)

## Which repository do you need?

Each part of the lab's telescope projects has a page on the website and a repository:

| You want to | On the website | Repository |
| --- | --- | --- |
| Teach a class with ready activities and worksheets | [For teachers](https://rail.wvu.edu/dspira/teach/) | [cra](https://github.com/WVURAIL/cra/tree/new-site) |
| Learn the subject, from signals to observations | [Course](https://rail.wvu.edu/dspira/course/) | [dspira](https://github.com/WVURAIL/dspira/tree/new-site) |
| Build a horn telescope and observe with it | [Build a telescope](https://rail.wvu.edu/dspira/start/) | [dspira-lessons](https://github.com/WVURAIL/dspira-lessons/tree/new-site) |
| Run the telescope software, or use its GNU Radio blocks | [Telescope software](https://rail.wvu.edu/dspira/software/) | [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/tree/new-site) |
| Make the telescope's amplifier | [Amplifier](https://rail.wvu.edu/dspira/hardware/) | [os_radio_astro_hw](https://github.com/WVURAIL/os_radio_astro_hw/tree/new-site) |
| Read what other telescope builders made and measured | [LightWork memos](https://rail.wvu.edu/lightwork/) | [lightwork](https://github.com/WVURAIL/lightwork/tree/new-site) |
| See how a search for pulsars works | [Pulsar search](https://rail.wvu.edu/dspira/research-examples/) | **This one** |
| Change the website itself | [rail.wvu.edu](https://rail.wvu.edu/) | [rail.wvu.github.io](https://github.com/WVURAIL/rail.wvu.github.io) |

[This picture](https://github.com/WVURAIL/rail.wvu.github.io/blob/main/.github/REPOSITORIES.md) shows how they fit together.
