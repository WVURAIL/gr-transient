# Earlier Python utilities

- [system_temperature.py](system_temperature.py): an earlier hot/cold-load calibration helper, formerly `tsys.py`.
- [chrony_status.py](chrony_status.py): a chrony status helper, formerly `getchrony.py`.

The research package does not install or import these utilities.
Their code is unchanged, and the package QA suite does not cover them.
The calibration helper still expects the older top-level `radioastronomy` import.
The clock helper requires a suitable chrony service and host configuration.
