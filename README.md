# A ring resonator for 780 nm light

<p align="center">
  <img src="figures/ring_diagram.svg" width="85%" alt="Diagram of a ring resonator: light travels along a straight waveguide, and some of it couples across a small gap into a ring">
</p>

This is where I model a tiny ring of silicon nitride that traps light. Rings like this are a building block of photonic chips: they can filter colors of light, sense small changes, and even create pairs of photons for quantum experiments. I'm designing mine for **780 nm** light, which sits right next to a rubidium atom line that's often used in quantum and timing work.

## How it works

Light travels down a straight waveguide on the chip. A ring sits just beside it, with a very small gap in between, so some light leaks across into the ring.

For most colors, that light goes around the ring, falls out of step with itself, and simply carries on down the straight waveguide. For certain colors, one full trip around the ring is a whole number of wavelengths. That light lines up with itself, builds up inside the ring, and gets used up there. Those colors go missing from the output, so you see sharp **dips** in the transmission. Those dips are the ring's resonances.

## What the model shows

<p align="center">
  <img src="figures/ring_780nm.png" width="85%" alt="Two plots: evenly spaced narrow dips in transmission, and a zoom on one dip comparing three coupling strengths">
</p>

**Top: the dips repeat.** A ring with a 100 µm radius has a resonance about every 0.5 nm. This spacing is called the free spectral range (FSR).

**Bottom: one dip, up close.** The size of the gap sets how much light crosses into the ring, and that changes the shape of the dip:

- **Undercoupled** (too little light crosses): a shallow, narrow dip.
- **Critically coupled** (just right): the dip goes all the way to zero, because the light entering the ring exactly balances what the ring loses.
- **Overcoupled** (too much light crosses): a wide dip that doesn't reach zero.

The sharpness of a dip is measured by the **Q factor**. With 0.1 dB/cm of loss, this ring reaches a loaded Q of about 3.4 million at critical coupling.

| Setting | Value |
|---|---|
| Wavelength | 780 nm |
| Ring radius | 100 µm |
| Effective / group index | 1.85 / 1.95 (starting guesses for a SiN waveguide) |
| Propagation loss | 0.1 dB/cm |
| Resonance spacing (FSR) | ~0.50 nm |
| Intrinsic Q | ~6.8 million |

These numbers are starting values. Next, I'll replace the guessed indices with results from a mode solver, so the model matches a real waveguide shape.

## Try it

```bash
python -m venv .venv
source .venv/bin/activate        # on Windows: .venv\Scripts\activate
pip install -r requirements.txt
python src/ring_780nm.py         # prints the key numbers and saves the plot
```

To try different designs, change the settings at the top of `src/ring_780nm.py`: radius, loss, or wavelength.

## What's in here

| Folder | What's inside |
|---|---|
| `src/ring_780nm.py` | The ring model: transmission, FSR, Q factor and coupling cases |
| `notebooks/` | Jupyter notebooks (starting with a double-slit warm-up) |
| `figures/` | Plots and diagrams |
| `data/` | Measurement data, once I have it (large files aren't committed) |

## How I built this

I used AI coding tools to help write the code. I chose the ring's design values, decided what the model needed to show, and checked its results against the theory by hand.
