# gr-transient: a radio transient detector pipeline, 2019

gr-transient was Andrew Dyck's 2019 project to detect pulsars and fast radio bursts with GNU Radio.
A Python notebook simulates a dispersed pulse train and writes it to a file.
A GNU Radio flowgraph then reads that file, forms a spectrum, removes the dispersion over a list of trial dispersion measures (DMs) and searches for pulses.
The notebook runs the same steps so that each block can be checked against it.

This page carries over the project page from the [`main` branch](https://github.com/WVURAIL/gr-transient), which holds the original project.
The notebooks, figures and notes are on this branch, `new-site`, and the flowgraphs are in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient); the table below lists where.

## How the pipeline works

The simulation draws a Gaussian noise pulse centred at 1400 MHz, keeps a 10 MHz band, mixes it to baseband and downsamples it.
The pulse repeats every 5 ms with a 0.4 ms width.
The notebook disperses the pulse train, adds white noise and saves 150 ms of int16 samples.
It also saves a noise-only file so that the background can be measured.

![Dispersed pulse train with noise, DM 400](../images/transients/simulations/dispersed-pulse-with-noise-dm-400.png)

The flowgraph reads the file on repeat and passes it through these stages:

1. A four-branch polyphase filter bank and a 400-point FFT form the spectrometer.
   A multiply-conjugate block and an integrator give the power in each channel.
   The integration time must be shorter than the pulse width.
2. A throttle sets the rate, and two stream-to-vector blocks stack the spectra into a frequency-by-time matrix.
3. `dedisperse_roll` shifts each channel by the delay for each trial DM and sums over frequency.
4. `Pulse_Detection` filters each DM row with a Gaussian matched filter.
   The noise-only file runs through the same chain into its second input and sets the background level.
   If more than one trial DM has a signal-to-noise ratio above 10, the block outputs the row with the highest ratio; otherwise it outputs zeros.

![Full detection flowgraph with separate signal and noise paths](../images/transients/bench/dual-stream-detection.png)

The dispersed pulse sweeps across the band in the spectrometer output.
After dedispersion, the power summed over frequency forms a bow tie in DM and time, brightest at the correct DM.
The signal-to-noise ratio stays above 10 over a range of DMs around it.

![Waterfall of a dispersed pulsar, DM 600](../images/transients/simulations/dispersed-pulsar-dm-600.png)

![Summed power against DM and time, DM 400 with noise](../images/transients/simulations/dispersion-measure-vs-time-dm-400-noisy.png)

![Signal-to-noise ratio against trial DM, DM 200 with noise](../images/transients/simulations/snr-vs-dm-dm-200-noisy.png)

The [simulation notes](simulation-notes.md) and [bench procedure](bench-notes.md) give the original step-by-step account.
The [bench comparisons](bench.md) and [plot descriptions](plot-notes.md) show the rest of the figures.

## Where the parts are

| Folder on the `main` branch | Where it is now |
| --- | --- |
| `jupyter/` notebooks | [Transient examples](../../examples/transients/README.md): three notebooks with portable paths. Five saved notebook states with outputs are in the [pulse notebooks archive](../../reference/experiments/README.md#pulse-notebooks). Four June notebooks, with their original bytes, and Python 3 copies of three of them are in [early transient notebooks](early-notebooks-2019/README.md). |
| `jupyter/` data files | Original bytes under shorter names: the signal, the noise and the correlation in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient/data), the others in [data/pulse-simulation-2019](../../examples/transients/data/pulse-simulation-2019/) |
| `jupyter/` plots | Two PDFs and two PNGs in [images/transients/early-notebooks-2019](../images/transients/early-notebooks-2019/), described in [early transient notebooks](early-notebooks-2019/README.md) |
| `jupyter/README.md` | [Simulation notes](simulation-notes.md) |
| `documentation/` | [Plot descriptions](plot-notes.md), with figures in [images/transients/simulations](../images/transients/simulations/) |
| `gr_testbenches/` | The flowgraphs in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient), two [notebooks](../../examples/transients/bench/README.md), the [bench procedure](bench-notes.md) and figures in [images/transients/bench](../images/transients/bench/) |
| `gr_oot_modules/gr-dedispersion_oot` | The blocks for GNU Radio 3.10 in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/docs/blocks.md): Dedispersion Search, Pulse Detection and others. The 2019 sources in the [block designs archive](../../reference/experiments/README.md#block-designs) |
| `gr_oot_modules/gr-howto` | Selected examples and tests in the same archive |
| `c/` | A README only; it held no code |

The gr-rail blocks [dedispersion](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/lib/dedispersion_impl.cc) and [detect](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/lib/detect_impl.cc), in C++, are not from this project.
The notebooks and blocks have not been validated; read the [example guide](../../examples/transients/README.md) before using them.

The rest of the gr-howto template was not copied. It is on the [`main` branch](https://github.com/WVURAIL/gr-transient/tree/main/gr_oot_modules).
The build files and generated Doxygen pages of the modules are only in the [history](https://github.com/WVURAIL/gr-transient/tree/5312c5d/gr_oot_modules).

## Credits

- Andrew Dyck wrote the pipeline, notebooks, flowgraphs, bench tests and documentation in 2019.
- Pranav Sanghavi created the repository and wrote its project documentation.

This page is adapted from the gr-transient README and the notes in its folders.
See the [project contributors](../../examples/transients/CONTRIBUTORS.md) and [source notices](../../examples/transients/SOURCE-NOTICE.txt) for authorship and licensing.
