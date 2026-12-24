# Interferometry notebook

This Jupyter notebook works through convolution, correlation, and the two-element interferometer.
It ends with the uv coverage of the VLA A configuration at 1420 MHz, built from the antenna positions in `vla_a.txt`.
The notebook does not record its author or a date.

## Read the record

- [Notebook with saved outputs](interferometry.ipynb)
- [Python 3 copy](interferometry-python3.ipynb), the one to run
- [VLA A antenna positions](vla_a.txt): east and north offsets in metres, one antenna per row
- [Original paths and checksums](provenance.json)
- The [interferometry and correlators memo](../interferometry-and-correlators-2018/README.md) from the same repository covers the same topics.

The saved outputs, including plots and widget states, are kept as recorded.
The original was written for Python 2.7 and does not run in Python 3.
It is a historical record and is not maintained.

## Run the Python 3 copy

The copy needs NumPy, SciPy, Matplotlib, Jupyter, and ipywidgets.
Start Jupyter in this directory so the notebook finds `vla_a.txt`.
It is saved without outputs.

The copy has the same text and examples. These parts changed on December 21, 2026:

- `print` statements, whole-number division, the plot style and font names, the unit impulses, and the slider code follow current versions.
- The uv plots are corrected. The original passes the azimuth of each baseline as its elevation, and measures it from east instead of north. At transit this gives u = 0 for every baseline. The uv plots saved in the original have this error.
- The axes of the uv plots now show every point. The original cut off the longest baselines.

## Sources and attribution

Imported from directory `Jupyter` of the former WVURAIL/memos repository, from the copy kept in the lab's file library; that repository is no longer on GitHub.
The original notebook, renamed from `Interferometry.ipynb`, and `vla_a.txt` retain their original bytes.
The directory also held a Jupyter autosave of the notebook with the same cells and fewer saved outputs; it was not imported.

Several cells closely follow the [Fundamentals of Radio Interferometry](https://github.com/ratt-ru/foi-course) course notebooks.
They include the convolution examples, the cross-correlation equations, the aperture-diameter calculation, the cosine and sine correlator plot, and the uv-track functions with their sliders.
The comparison used the course's current repository, which has been revised since.
`vla_a.txt` holds the same values as that course's `4_Visibility_Space/configs/vlaa.enu.txt`, without its final newline.
The notebook credits its definition of convolution to Wikipedia.

The course is distributed under GPL-2.0; material from it keeps the course's terms, in the Python 3 copy too.
The source repository supplied no separate license for the notebook.
This historical import does not assign it the software repository's GPL license.
