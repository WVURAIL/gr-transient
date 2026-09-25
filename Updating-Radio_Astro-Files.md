# Updating DSPIRA software

DSPIRA applications and their processing blocks now belong to [dspira-software](https://github.com/WVURAIL/dspira-software).
Follow the [current update steps](https://wvurail.org/dspira/install-software/#update-an-existing-installation).
Preserve local receiver settings and customized flowgraphs before updating.

After installation, restart GNU Radio Companion and reopen `flowgraphs/spectrometer_w_cal.grc` from the DSPIRA checkout.
Regenerate saved flowgraphs so their Python code imports the current DSPIRA package.
The [software guide](https://wvurail.org/dspira/software/) explains receiver requirements and recording paths.

Research applications remain in [radio-research-software](https://github.com/WVURAIL/radio-research-software).
The former repository name redirects there; it no longer contains the classroom blocks.
