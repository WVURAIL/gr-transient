# GNU Radio out-of-tree modules

`gr-dedispersion_oot` holds the 2019 dedispersion, pulse detection and Kelvin-to-jansky blocks.
`gr-howto` holds the jansky-to-joule, decimator and tutorial blocks.
Both use SWIG and need GNU Radio 3.7.2, so they do not build with GNU Radio 3.10.

The bench graphs in [`gr_testbenches`](../gr_testbenches) run in GNU Radio 3.10 and carry their own copies of this code, so they do not need these modules.
The 2019 versions of the graphs, for GNU Radio 3.7, are in [this earlier commit](https://github.com/WVURAIL/gr-transient/tree/5312c5de945e4f29bb8ba795d1c259130ac39db1/gr_testbenches).

To build a module on a system with GNU Radio 3.7:

```sh
cd gr-dedispersion_oot   # or gr-howto
mkdir build && cd build
cmake ..
make
sudo make install
sudo ldconfig
```
