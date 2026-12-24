# How the search works

A pulsar is a star that sends a radio pulse to us at every turn. On the way, the pulse crosses thin gas with free electrons. They delay low frequencies more than high ones, so a short pulse arrives spread out in time.
The dispersion measure (DM) says how much, in units of pc/cm³. Nobody knows the DM of a new pulsar, so a search tries many values.

Andrew Dyck wrote this search twice in 2019: as a [Python notebook](../notebooks/pulsar-simulation.ipynb), and as a GNU Radio flowgraph that can also run while a telescope records.
Both take the same steps, so one can check the other.

## The signal

The notebook makes the signal of a pulsar at 1400 MHz with a bandwidth of 10 MHz. A pulse comes every 5 ms and is 0.4 ms wide.
The notebook delays the low frequencies, adds noise, and saves 150 ms of samples. It also saves a recording with noise alone.

![Thirty slanted lines in a plot of frequency against time](images/dispersed-pulses.png)

*Pulses with DM 600, before noise is added. The lowest frequencies arrive 18 ms after the highest.*

## The search

1. **Split the signal into 400 frequency channels.** A Fourier transform does this for a short piece of the signal. The power in each channel is added up over 0.2 ms, which must be shorter than a pulse.
2. **Undo the delay.** For each trial DM, shift every channel back by its delay, and add up all channels. With the right DM the pulses line up and the sum is highest.
3. **Look for pulses.** Compare the sum with the shape of a pulse at every time. This is a matched filter, the best way to find a known shape in white noise.
4. **Compare with noise.** The recording with noise alone goes through the same steps. The signal-to-noise ratio is the average height of the peaks above this noise, divided by its standard deviation. Above 10, it counts as a detection.

![Bright spots at regular times, near a trial DM of 400](images/dm-and-time.png)

*Step 2 for noisy pulses with DM 400: the sum for every trial DM. The pulses are brightest near DM 400.*

![The ratio rises to 11 at DM 400 and falls to 4 or 5 far from it](images/signal-to-noise.png)

*Step 4 for the same signal: the signal-to-noise ratio is highest near DM 400.*

One high value can be interference. The notebook therefore wants a ratio above 10 for more than five trial DMs, and the GNU Radio block for more than one.

## In GNU Radio

The flowgraph [dual-stream-detection.grc](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/examples/transient/dual-stream-detection.grc) reads both recordings and takes the same steps. Its blocks are in [gr-radio_astro](https://github.com/WVURAIL/gr-radio_astro/blob/new-site/docs/blocks.md), under **Pulsars**.
Before the Fourier transform it has a polyphase filter bank, which keeps a strong signal in one channel from leaking into the others.

![Two rows of blocks, for the signal and the noise, that meet at the detection block](images/dual-stream-detection.png)

*The flowgraph in 2019. The signal and the noise go through the same blocks.*

The [guide there](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient) says how to run it. The [results](results.md) show what the search found.
