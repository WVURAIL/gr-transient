# Results from 2019

Andrew Dyck tried the search on a real pulsar, on simulated ones, and with a telescope in Green Bank.

## The pulsar B0329+54

This is one of the brightest pulsars in the northern sky. It turns every 0.7145 seconds, and its DM is 26.8.
The recording is five minutes long. Andrew called it the Princeton data; it is [lost](https://github.com/WVURAIL/rail.wvu.github.io/issues/31).

![Power against frequency and time. A bright line at 1380 MHz lasts from 250 to 290 seconds](images/b0329-spectra-over-time.png)

*The recording. The pulses are too weak to see here. The bright line at 1380 MHz is interference.*

A long recording has many pulses. A Fourier transform of the power collects them all: a pulsar makes a row of lines at 1.4 Hz, 2.8 Hz, 4.2 Hz and so on.

![A row of lines that get weaker toward 60 Hz. Most are higher for DM 28 than for DM 0](images/b0329-power-spectrum.png)

*The lines of B0329+54, with DM 28 (blue) and without a correction (orange).*

| If the period is known | If the period is not known |
| --- | --- |
| ![Ratio against trial DM. It is about 70 up to DM 80 and falls to 19 at DM 200](images/b0329-known-period.png) | ![Ratio against trial DM. It is above 70 up to DM 90 and about 25 at DM 200](images/b0329-unknown-period.png) |
| Add up the lines at multiples of 1.4 Hz | Find the peaks with a matched filter |

Both ways find the pulsar easily: a ratio of 10 is enough. They don't measure its DM, because the ratio is above 10 for every trial DM up to 200.

## Simulated pulsars

The same method on simulated pulses with DM 20, 100 and 600:

| DM of the pulses | If the period is known | If the period is not known |
| --- | --- | --- |
| 20 | ![Ratio against trial DM. It is about 70 near DM 25 and falls below 10 after DM 160](images/simulated-dm-20-known-period.png) | ![Ratio against trial DM. It is about 43 near DM 20, falls to 32 at DM 89, and is then below zero](images/simulated-dm-20-unknown-period.png) |
| 100 | ![Ratio against trial DM. It is about 62 near DM 100 and about 19 at DM 0 and DM 200](images/simulated-dm-100-known-period.png) | ![Ratio against trial DM. It is highest, 39, near DM 100, and below zero outside DM 46 to 139](images/simulated-dm-100-unknown-period.png) |
| 600 | ![Ratio against trial DM. It is about 70 near DM 600 and about 18 at DM 500 and DM 700](images/simulated-dm-600-known-period.png) | ![Ratio against trial DM. It is highest, 42, near DM 600, and below zero outside DM 543 to 667](images/simulated-dm-600-unknown-period.png) |

The ratio is well above 10 at the right DM each time.

## The 40-foot telescope

In August 2019 Andrew looked for the same pulsar with the 40-foot telescope in Green Bank and did not find it.

A LimeSDR recorded a band of 20 MHz around 1420 MHz while the pulsar crossed the beam. The spectrum had a line near 4.3 Hz, but it was also there when the pulsar was out of the beam. So it was interference.

| Pulsar in the beam | Pulsar out of the beam |
| --- | --- |
| ![Spectrum with a line near 4.3 Hz](images/forty-foot-on-pulsar.png) | ![Spectrum with a line near 4.3 Hz](images/forty-foot-off-pulsar.png) |

Andrew's [notes, notebook and recording program](https://github.com/WVURAIL/gr-radio_astro/tree/887e94dfb34783a065bb6b9febfe14650ca4b065/examples/Pulsar_detection_python) say more. The two recordings are [lost](https://github.com/WVURAIL/rail.wvu.github.io/issues/32).

## GNU Radio against Python

To test the flowgraph, Andrew subtracted the result of the notebook after each step:

| Step | Difference |
| --- | --- |
| Reading the signal | None |
| Spectra, without the polyphase filter bank | None |
| Spectra, with the filter bank | About 1% of the signal. The filter bank shifts the pulses a little |
| Undoing the delay, DM 600 to 604 | Very small, except for a spike at the start of each DM. Andrew did not find its cause |
| Detection | Compared by eye. Both show the same pulses |
