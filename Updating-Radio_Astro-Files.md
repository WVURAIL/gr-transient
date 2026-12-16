# Updating DSPIRA software

DSPIRA applications and their processing blocks now belong to [dspira-software](https://github.com/WVURAIL/dspira-software).
Follow the [current update steps](https://rail.wvu.edu/dspira/install-software/#update-an-existing-installation).
Preserve local receiver settings and customized flowgraphs before updating.

After installation, restart GNU Radio Companion and reopen `applications/spectrometry/calibrated-spectrometer.grc` from your `dspira-software` checkout.
Regenerate saved flowgraphs so their Python code imports the current DSPIRA package.
The [software guide](https://rail.wvu.edu/dspira/software/) explains receiver requirements and recording paths.

Research applications remain in [radio-research-software](https://github.com/WVURAIL/radio-research-software).
The [older research repository](https://github.com/WVURAIL/gr-radio_astro) remains available for historical versions.
