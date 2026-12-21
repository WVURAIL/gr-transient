// A simulated PlutoSDR for SoapySDR: same names and ranges as SoapyPlutoSDR, prints every setting it is given.
#include <SoapySDR/Device.hpp>
#include <SoapySDR/Formats.hpp>
#include <SoapySDR/Registry.hpp>
#include <chrono>
#include <complex>
#include <cstdio>
#include <map>
#include <thread>
using namespace SoapySDR;
static const char* D(int d) { return d == SOAPY_SDR_TX ? "TX" : "RX"; }
class Sim : public Device
{
    std::map<int, double> rate, freq, gain, bw;
    size_t sent = 0;

public:
    std::string getDriverKey() const override { return "PlutoSDR"; }
    std::string getHardwareKey() const override { return "simulated"; }
    size_t getNumChannels(int) const override { return 1; }
    bool getFullDuplex(int, size_t) const override { return true; }
    std::vector<std::string> getStreamFormats(int, size_t) const override { return { SOAPY_SDR_CF32 }; }
    std::string getNativeStreamFormat(int, size_t, double& fs) const override { fs = 1; return SOAPY_SDR_CF32; }
    Stream* setupStream(int d, const std::string& f, const std::vector<size_t>&, const Kwargs&) override
    {
        printf("SIM %s stream %s\n", D(d), f.c_str());
        return reinterpret_cast<Stream*>(new int(d));
    }
    void closeStream(Stream* s) override
    {
        int d = *reinterpret_cast<int*>(s);
        printf("SIM %s final rate=%.0f freq=%.0f bw=%.0f gain=%g sent=%d\n", D(d), rate[d], freq[d], bw[d], gain[d], sent > 0);
        fflush(stdout);
    }
    size_t getStreamMTU(Stream*) const override { return 4096; }
    int activateStream(Stream*, int, long long, size_t) override { return 0; }
    int deactivateStream(Stream*, int, long long) override { return 0; }
    int readStream(Stream*, void* const* b, size_t n, int& flags, long long&, long) override
    {
        n = std::min<size_t>(n, 4096);
        auto* x = static_cast<std::complex<float>*>(b[0]);
        for (size_t i = 0; i < n; i++) x[i] = { 0.01f * float(rand() % 200 - 100) / 100, 0.01f * float(rand() % 200 - 100) / 100 };
        std::this_thread::sleep_for(std::chrono::microseconds(n));
        flags = 0;
        return int(n);
    }
    int writeStream(Stream*, const void* const*, size_t n, int&, long long, long) override
    {
        n = std::min<size_t>(n, 4096);
        sent += n;
        std::this_thread::sleep_for(std::chrono::microseconds(n));
        return int(n);
    }
    std::vector<std::string> listAntennas(int d, size_t) const override { return { d == SOAPY_SDR_RX ? "A_BALANCED" : "A" }; }
    std::string getAntenna(int d, size_t) const override { return d == SOAPY_SDR_RX ? "A_BALANCED" : "A"; }
    bool hasGainMode(int d, size_t) const override { return d == SOAPY_SDR_RX; }
    void setGainMode(int d, size_t, bool a) override { printf("SIM %s automatic gain %d\n", D(d), a); }
    std::vector<std::string> listGains(int, size_t) const override { return { "PGA" }; }
    void setGain(int d, size_t, double v) override { gain[d] = v; printf("SIM %s gain %g\n", D(d), v); }
    void setGain(int d, size_t c, const std::string&, double v) override { setGain(d, c, v); }
    double getGain(int d, size_t, const std::string&) const override { return gain.count(d) ? gain.at(d) : 0; }
    Range getGainRange(int d, size_t) const override { return Range(0, d == SOAPY_SDR_RX ? 73 : 89); }
    Range getGainRange(int d, size_t, const std::string&) const override { return Range(0, d == SOAPY_SDR_RX ? 73 : 89); }
    void setFrequency(int d, size_t c, double f, const Kwargs& a) override { setFrequency(d, c, "RF", f, a); }
    void setFrequency(int d, size_t, const std::string&, double f, const Kwargs&) override { freq[d] = f; printf("SIM %s frequency %.0f\n", D(d), f); }
    double getFrequency(int d, size_t) const override { return freq.count(d) ? freq.at(d) : 0; }
    double getFrequency(int d, size_t c, const std::string&) const override { return getFrequency(d, c); }
    std::vector<std::string> listFrequencies(int, size_t) const override { return { "RF" }; }
    RangeList getFrequencyRange(int, size_t) const override { return { Range(70e6, 6e9) }; }
    RangeList getFrequencyRange(int, size_t, const std::string&) const override { return { Range(70e6, 6e9) }; }
    ArgInfoList getFrequencyArgsInfo(int, size_t) const override { return {}; }
    void setSampleRate(int d, size_t, double r) override { rate[d] = r; printf("SIM %s rate %.0f\n", D(d), r); }
    double getSampleRate(int d, size_t) const override { return rate.count(d) ? rate.at(d) : 0; }
    RangeList getSampleRateRange(int, size_t) const override { return { Range(25e6 / 96, 61.44e6) }; }
    void setBandwidth(int d, size_t, double b) override { bw[d] = b; printf("SIM %s bandwidth %.0f\n", D(d), b); }
};
static KwargsList find(const Kwargs& a)
{
    if (a.count("driver") && a.at("driver") != "plutosdr") return {};
    return { { { "driver", "plutosdr" }, { "label", "simulated Pluto" } } };
}
static Device* make(const Kwargs&) { return new Sim(); }
static Registry reg("plutosdr", &find, &make, SOAPY_SDR_ABI_VERSION);
