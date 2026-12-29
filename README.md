# A 4-bit flash ADC in 180 nm CMOS

**Cadence Virtuoso · Spectre · GPDK180 · 1.8 V supply**

The first output transition should have occurred at **6.25 µs**. In the original ramp simulation it appeared around **11 µs**. I checked the resistor ladder and encoder, then looked at the comparator near the lower rail.

| Before input adaptation | After input adaptation |
|---|---|
| ![Delayed first edge](images/before.png) | ![Corrected conversion, three low bits](images/bits.webp) |

These are excerpts of the original Virtuoso traces. The right panel shows the low bits. The full ramp test in my project presentation recorded all sixteen codes in order.

## Locating the error

Sixteen equal resistor sections provide fifteen thresholds. A 0–1.8 V ramp lasting 100 µs crosses a new threshold every 6.25 µs.

$$\mathrm{LSB}=\frac{1.8}{16}=112.5\ \mathrm{mV}$$

1. **Reference ladder.** The first four taps sit at 112.5, 225, 337.5 and 450 mV.
2. **Comparator.** A [DC sweep at 0.9 V](images/dc.webp) and a [transient test](images/transient.webp) exercise the [original core](images/schematic.webp). The midrange test alone misses the problem at the first tap.
3. **Encoder.** I drove the [encoder bench](images/encoder.webp) with a thermometer sequence and inspected the [digital outputs](images/outputs.webp) independently.
4. **Low inputs.** The input pair had too little drive near ground. I added matched PMOS followers with 50 kΩ resistors to the signal and reference paths on C0–C3, keeping the remaining eleven comparators, ladder and encoder unchanged.

![Two input branches ahead of the comparator](images/input.webp)

The [AC plot](images/ac.webp) characterizes the analog stage. The delay on the input ramp is a threshold-crossing observation, not a standalone measurement of propagation delay.

## Two ways to inspect the design

**Compare the first channel in Spectre.** [test_C0.scs](spectre/test_C0.scs) contains the original core and a parallel adapted path. In a local working copy, point the include at your licensed GPDK180 model file and select the matching model section. Run `spectre test_C0.scs` and compare `C_old` and `C_new` against `vin` at 112.5 mV. The stimulus rises in 100 µs and falls in the next 100 µs. The deck covers one channel. PDK models and proprietary libraries are excluded.

**Check ideal quantization in Python.** At 1.05 V, nine thresholds are crossed. C0 through C8 are high and the result is `1001`. Equality at a threshold selects the upper code.

```sh
python flash.py
python -m unittest -v
```

The reference checks all sixteen code bins and both sides of every transition. Its invalid-pattern check is a software diagnostic. It makes no claim of bubble correction in the circuit, measured linearity or silicon performance.

---

[Mohammed El Ouaghra](https://github.com/MOELOUAGHRA) · [Project page](https://moelouaghra.vercel.app/projects/flash-adc/)
