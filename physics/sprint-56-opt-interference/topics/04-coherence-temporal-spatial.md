# Topic 4 — Coherence: Temporal and Spatial

Two separate flashlights overlapping on a wall never make fringes, however carefully you align them. One flashlight split into two paths can. The difference is **coherence**: a stable, predictable phase relation between the interfering waves over the time and area of measurement. Coherence is not a property of light alone. It is a property of the source, the geometry, and the detector together. Understanding it explains why lasers transformed interferometry, why sunlight still makes thin-film colours, and why your double-slit pattern vanishes when the source pinhole is too wide.

## Why ordinary sources struggle

A hot filament or LED emits light from countless atoms, each radiating a short wave train, roughly a metre or far less, with random phase. The detector, eye or camera, averages over enormous numbers of trains. If two beams come from independent atoms, their phase difference jumps randomly many times during the exposure and the cos δ term averages to zero. Intensity adds; fringes wash out. If both beams come from the same wave train, split by slits, a film, or a beamsplitter, their phase difference is fixed by path difference alone. Fringes survive, provided the path difference is not so large that one train no longer overlaps its delayed copy.

That last clause is temporal coherence. **Temporal coherence** concerns phase stability over time delay. A source with a spread of wavelengths Δλ produces wave trains of finite length. The **coherence length** L_c is the path difference beyond which fringes fade:

$$ L_c ≈ λ² ÷ Δλ $$

and the **coherence time** τ_c = L_c ÷ c. Check units: λ² ÷ Δλ is a length. Check limits: perfectly monochromatic light, Δλ → 0, gives infinite coherence length, the ideal laser limit. Broad white light, Δλ ≈ 300 nm at λ ≈ 550 nm, gives L_c ≈ 550² ÷ 300 nm ≈ 1000 nm, about 1 μm, only a few wavelengths. That is why white-light fringes exist only near zero path difference, and why soap films, a few hundred nanometres thick, show colours while a windowpane does not.

Numbers by source: a red LED, Δλ ≈ 20 nm at 630 nm, gives L_c ≈ 630² ÷ 20 nm ≈ 20 μm. A filtered lamp line, Δλ ≈ 0.1 nm, gives about 3.6 mm. A helium-neon laser can exceed metres; stabilised lasers reach kilometres. Each step buys path-difference tolerance at the price of complexity. Choose the source to match the path difference your instrument needs, not the most impressive laser available.

## Spatial coherence and source size

**Spatial coherence** concerns phase relation across different points, for example across the two slits. An extended source is many point sources. Each point makes its own fringe pattern, shifted relative to the others. If shifts span a full fringe, patterns cancel into uniform light. Fringes survive when the source is small enough, or far enough, that all points produce nearly coincident patterns.

The criterion: source angular size as seen from the slits must be small compared with λ ÷ d. Equivalently, coherence width at the slits, roughly λL_s ÷ s for source size s at distance L_s, must exceed slit separation d. Sunlight at Earth has angular size about 0.0093 rad. At λ = 550 nm, coherence width is about λ ÷ 0.0093 ≈ 59 μm. Double slits separated by 0.25 mm under direct sunlight give poor fringes. A pinhole, small and distant, fixes it by shrinking effective source size, at the cost of brightness. Young used a pinhole first, then the double slit, for exactly this reason. The first slit is not decoration.

Lasers sidestep this: their output is spatially coherent across the beam, so no pinhole is needed and brightness stays high. The cost is speckle, the grainy pattern from scattered laser light, and stricter eye safety. LEDs sit between: small emitting area, moderate bandwidth, safe and cheap, ideal for bench interference with small path differences.

## Coherence in the three geometries

Double-slit and other **wavefront-splitting** systems divide the wavefront spatially, so spatial coherence is the binding constraint. Thin-film and Michelson systems use **amplitude splitting**: one beam is divided by partial reflection, both copies travel different paths, so temporal coherence, path difference against L_c, is the binding constraint. Naming which kind you have tells you which knob to turn when fringes vanish: shrink the source, or shrink the path difference, or narrow the bandwidth with a filter.

Filters trade light for coherence. A 10 nm interference filter on white light raises L_c to about 30 μm at 550 nm. Enough for thin films and a carefully equalised Michelson, not enough for a metre of path mismatch. Every coherence improvement costs photons or money. Instrument design is budgeting both.

Visibility ties it together. As path difference approaches L_c, V falls gradually, not at a cliff. Measuring V against path difference actually measures the source spectrum, through the Fourier relation between spectrum and coherence function. That is the basis of Fourier-transform spectroscopy, Topic 8. For now, treat L_c as the scale where fringes become hard to use.

> **Misconception:** "Coherent means laser, incoherent means everything else, and only lasers interfere." Wrong. Sunlight interferes in soap films because path differences are under a micrometre. LEDs interfere in double slits with a pinhole. Coherence is a matter of degree, matched to geometry. Lasers extend the usable range enormously; they did not invent interference.

## Partial coherence is the normal case

Perfect coherence and zero coherence are idealisations. Real sources sit between, and visibility degrades gradually as path difference or source size grows. That gradual fall is information: the visibility curve against path difference is the Fourier transform of the source spectrum, and against baseline it encodes source structure. Astronomers exploit this to measure star sizes; spectroscopists exploit it to measure spectra. For bench work the practical rule is margin. Keep path difference well under L_c, ideally under a tenth, and source size well under the spatial limit, so visibility stays high and small drifts do not collapse the pattern. Designing at the edge of coherence to save money on a source usually costs more in alignment time and failed measurements. Margin is not waste. Margin is what makes an instrument usable by a tired human at the end of a day.

## Worked examples

**Example 1 — LED coherence length.** Red LED, λ = 630 nm, Δλ = 25 nm. L_c ≈ 630² ÷ 25 nm = 15,876 nm ≈ 16 μm. A Michelson with arm mismatch under a few micrometres shows fringes; 1 mm mismatch shows none. Check scale: tens of wavelengths, 16 μm ÷ 0.63 μm ≈ 25 wavelengths, which is λ ÷ Δλ. Consistent.

**Example 2 — pinhole size.** Double slits d = 0.25 mm, λ = 550 nm, source pinhole 0.50 m before the slits. Coherence width λL_s ÷ s must exceed d, so s must be under λL_s ÷ d = 550 × 10⁻⁹ × 0.50 ÷ 0.25 × 10⁻³ = 1.1 mm. A 0.5 mm pinhole works; a 5 mm hole washes fringes out. Check direction: bigger pinhole, worse coherence. Correct.

**Example 3 — filter choice.** You need fringes at path difference 100 μm with λ = 550 nm. Require L_c above roughly 100 μm, so Δλ below λ² ÷ L_c = 550² ÷ 100,000 nm ≈ 3.0 nm. A 10 nm filter is insufficient; a 1 nm filter or an LED or laser is needed. Check: narrower bandwidth, longer coherence. Correct trade.

## Calculation exercises

1. Green LED, λ = 530 nm, Δλ = 30 nm. Find L_c and L_c in wavelengths.
2. White light, λ = 550 nm, Δλ = 300 nm. Find L_c. Could a 5 μm thick film, n = 1.40, show white-light colours at normal incidence? Use round-trip path 2nt.
3. A laser line has Δλ = 0.001 nm at 633 nm. Estimate L_c.
4. Source pinhole 0.40 m from slits with d = 0.30 mm, λ = 600 nm. Find maximum pinhole size for good fringes.
5. Sunlight coherence width at 550 nm, angular size 0.0093 rad. Compare with d = 0.10 mm slits.
6. A Michelson needs path difference up to 2.0 mm at λ = 589 nm. What Δλ is required?
7. Coherence time for L_c = 20 μm. Use c = 3.00 × 10⁸ m/s.
8. An LED with Δλ = 20 nm at 470 nm illuminates a film giving path difference 8.0 μm. Predict fringe quality, with L_c computed.

## Essay prompts

1. Explain why two independent LEDs never produce stable fringes, while one LED split two ways does, in terms of wave trains and detector averaging.
2. A student widens the source pinhole to get brighter double-slit fringes and the fringes vanish. Explain, and give two ways to recover brightness without losing contrast.
3. Wavefront splitting versus amplitude splitting: state which coherence each demands and give one instrument of each kind from this sprint.

## Solutions

1. L_c ≈ 530² ÷ 30 nm ≈ 9400 nm = 9.4 μm. In wavelengths, 9.4 ÷ 0.53 ≈ 18.
2. L_c ≈ 1.0 μm. Round trip 2 × 1.40 × 5 μm = 14 μm, far above L_c. No clear colours; film too thick for white light.
3. L_c ≈ 633² ÷ 0.001 nm = 4.0 × 10⁸ nm = 0.40 m. Real stabilised lasers do better; the estimate shows the scale.
4. s under λL_s ÷ d = 600 × 10⁻⁹ × 0.40 ÷ 0.30 × 10⁻³ = 0.80 mm.
5. Width ≈ 550 × 10⁻⁹ ÷ 0.0093 = 59 μm, less than d = 100 μm. Poor fringes in direct sunlight; use a pinhole.
6. Δλ below λ² ÷ L_c = 589² ÷ 2.0 × 10⁶ nm ≈ 0.17 nm. A filtered spectral line or laser is needed.
7. τ_c = 20 × 10⁻⁶ ÷ 3.00 × 10⁸ = 6.7 × 10⁻¹⁴ s, about 67 femtoseconds.
8. L_c ≈ 470² ÷ 20 nm ≈ 11 μm. Path difference 8.0 μm is within L_c but close; fringes visible with reduced visibility.

## Summary

Coherence is a stable phase relation over the measurement. Temporal coherence length L_c ≈ λ² ÷ Δλ limits usable path difference: about 1 μm for white light, tens of micrometres for LEDs, metres or more for lasers. Spatial coherence limits source size: coherence width must exceed slit separation, which is why Young used a pinhole. Wavefront splitting demands spatial coherence; amplitude splitting demands temporal coherence. Visibility falls gradually as limits are approached.

**What you can now do:** estimate coherence length from bandwidth, size a source pinhole, choose filters or sources for a required path difference, and diagnose vanished fringes by geometry type.

Forward link: Topic 5 turns to thin films, where amplitude splitting by two reflections and a phase change on reflection produce colours in soap, oil, and coatings.
