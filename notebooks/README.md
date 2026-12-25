# Recover a periodic pulse

Run [pulse-folding.ipynb](pulse-folding.ipynb) to see how a delay between
radio channels affects a measured pulse. The exercise generates 32 channels
of noisy power samples and compares three trial dispersion measures. It
then estimates the period and folds the aligned samples by phase.

Two short experiments follow the period measurement.

- Give each channel the same one-sided tail. Aligning the channels
  undoes the delay between them and leaves the tail in place. The
  recovered pulse is lower and wider than the original, with the same
  area. Change the decay time and the tail changes, but the delay does
  not. The same tail in every channel is a simplification. A real
  scattering tail grows toward low frequency, roughly as frequency to
  the power -4.
- Compare two receivers during three matched integrations. The two
  auto spectra let you distinguish cancellation across channels from
  a loss of power in one receiver.

From the repository root, with the packages in
[requirements.txt](../requirements.txt) installed, run

```sh
cd notebooks
python3 -m unittest -v
jupyter notebook pulse-folding.ipynb
```

Run the cells in order. Matplotlib adds an optional plot. No observation
files, receiver or network connection are needed. The deterministic
example recovers a period of 64 ms. Each of its 32 phase bins contains
128 samples. Try a slightly different folding period and watch the peak
broaden.

## Use the functions on other arrays

The functions in [spectra.py](spectra.py) take arrays in memory. Keep
original captures and their metadata together outside this repository.

- Read a time-by-channel block of real power samples. Confirm which axis
  represents time. Supply one frequency in MHz per column, in the same
  order as the columns. The time between integrations is in seconds.
- `dedisperse` uses a positive cold-plasma delay at lower frequencies
  and rounds it to the nearest sample. Use a uniformly sampled block.
  If there are gaps, split the data into continuous stretches first.
  Compare trial DMs over the common valid interval.
- `power_spectrum` takes one real value per regularly spaced integration.
  Its output is unscaled squared Fourier magnitude after mean removal.
  A spectral peak alone cannot establish a detection.
- `fold` uses elapsed seconds from a common phase origin. It accepts
  irregular times and weights each observed sample equally. It returns
  both the phase-bin means and the sample counts.
- For complex visibilities, `band_mean` keeps real and imaginary components.
  Use the same times, channel order and masks in both auto spectra and
  the cross spectrum. The example assumes the selected channels can be
  averaged together. Check the phase convention before comparing receivers.
  The normalized amplitude can be zero even when both powers are positive.
  If either power is zero, the ratio is undefined.

## Where the exercise came from

WVU RAIL's 2018 lab work supplied the questions behind this new Python 3
example. The source notebooks do not establish individual authorship.
The 2018 scripts use a workstation account in the author field. The
exercise uses newly written code and synthetic data. This folder holds
teaching versions. The 2018 notebooks and scripts named in the table
below are not in this repository. Send questions to
[rail@wvu.edu](mailto:rail@wvu.edu).

| 2018 source | Idea carried forward |
| --- | --- |
| `Simple_dedispersion.ipynb` and `Data_Simulation_Dedispersion.ipynb` | Test channel delays at several DMs, avoid circular wrap and compare pulse shapes before and after broadening. |
| `Folding_pulsar.ipynb` and `Data_Dedispersion.ipynb` | Build a broadband series and average by phase using observed times. |
| `Pulsar detection.py` | Inspect periodicity in a Fourier spectrum after combining frequency channels. |
| Two `sun transit anilyzer.py` scripts from the interferometer and heat-sink trials | Average complex spectra per integration, then examine amplitude, phase and auto spectra. |

For a voltage-level simulation like `pulsar_simulator-10mhz.ipynb`,
see the separate [2019 simulation](pulsar-simulation.ipynb).
The [tests](test_spectra.py) check
the numerical conventions of this exercise. They do not validate a
telescope, a calibration or a pulsar detection.
