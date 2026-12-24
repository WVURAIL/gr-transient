# Notebooks for the bench tests

In 2019 Andrew Dyck compared the pulse search in GNU Radio with the same steps in Python.
These two notebooks belong to that comparison. The GNU Radio graphs are in [gr-rail](https://github.com/WVURAIL/gr-radio_astro/tree/new-site/examples/transient).

| Notebook | What it is |
| --- | --- |
| [bench-development.ipynb](bench-development.ipynb) | The first version, with its saved results |
| [bench-development-python3.ipynb](bench-development-python3.ipynb) | A copy for Python 3 |

The [bench notes](../../../docs/transients/bench.md) show the 2019 tests and figures.
The GNU Radio 3.7 graphs are in the [archived history](https://github.com/WVURAIL/gr-transient/tree/3f158dea3b6052c9e2005bc627da83afac970dbd/examples/transients/bench).

## Python 3 copy of the notebook

[bench-development-python3.ipynb](bench-development-python3.ipynb) runs on current NumPy and Matplotlib.
It compares two float32 output files: `python_file` from the Python pulse search and `gnuradio_file` from GNU Radio.
Andrew Dyck's 2019 files are not included. Put your own files with these names next to the notebook.
It is saved without outputs.

These parts changed on December 21, 2026:

- `%matplotlib notebook` is now `%matplotlib inline`, which current Jupyter supports.
- The files are read with `np.fromfile` from the notebook's folder. Current SciPy no longer provides `scipy.fromfile` or `scipy.float32`.
- `numpy` is imported as `np`, the name the notebook uses.
