# Topic 8 — The Ear, Hearing, Noise and Measurement

Everything in this sprint ends at one instrument: the ear. It detects pressure swings of 20 µPa, survives (briefly) swings a million times larger, separates a voice from a crowd, and locates sounds in space — and it is damaged, permanently and without pain at first, by exactly the levels Topic 3 tabulated. Understanding its mechanism explains A-weighting, hearing loss, and why noise measurement is done the way it is.

## From pressure to nerve signals

Sound enters the ear canal, a tube about 2.5 cm long, closed at the eardrum: a closed–open pipe (Topic 4) with f₁ = v/(4L) = 343/(0.10) ≈ 3400 Hz. That resonance is why hearing is most sensitive near 3–4 kHz, and why A-weighting peaks there. The eardrum (area about 55 mm²) drives three middle-ear bones, the ossicles, which lever the force onto the oval window of the cochlea (area about 3.2 mm²). Area ratio about 17, lever ratio about 1.3: pressure amplification of roughly 22 times, matching the impedance jump from air (ρv ≈ 412) to cochlear fluid (ρv ≈ 1.5 × 10⁶). Without this transformer, 99.9% of sound energy would reflect off the fluid surface, as it does at a water surface.

The **cochlea** is a fluid-filled spiral containing the basilar membrane, stiff and narrow at the base, floppy and wide at the apex. A travelling wave on this membrane peaks at a position depending on frequency: high frequencies near the base, low near the apex — a mechanical spectrum analyser, place-coded. Hair cells at the peak position bend and fire nerve signals. About 16,000 hair cells per ear cover 20 Hz–20 kHz logarithmically, roughly equal numbers per octave. Loudness is coded by firing rate and by how many cells a larger wave recruits. Two ears give localisation: interaural time difference (up to about 0.6 ms for a side source) for low frequencies, level difference (head shadow, Topic 1's diffraction) for high.

> **Misconception:** "Hearing loss from noise is like turning the volume down; louder speech fixes it." Noise destroys hair cells, typically first near 4 kHz (the ear-canal resonance concentrates energy there), producing a notch in sensitivity, not uniform attenuation. Speech consonants (s, f, th) live at high frequencies and low intensity; a damaged ear hears vowels loudly but consonants not at all — speech is audible but unintelligible, and shouting does not restore the missing cells. Hair cells in humans do not regenerate. The damage is cumulative, painless while it happens, and irreversible; tinnitus, a phantom ringing, often accompanies it.

## Noise measurement

A **sound-level meter** is a calibrated microphone plus filters and averaging. Reported quantities: instantaneous SPL, A-weighted level dBA (Topic 3), time-averaged equivalent level Leq over a period (energy average, not dB average), and peak level for impulses. Calibration against a 94 dB / 1 Pa reference (Topic 3) before and after measurement is what separates data from opinion. Microphone placement matters: at the worker's ear position, not across the room; free-field versus pressure response; windscreen outdoors. A phone app without calibration is indicative at best, typically ±5 dB — enough to find a problem, not to prove compliance.

Exposure assessment combines level and duration with the equal-energy rule: dose adds as energy. Brazilian occupational rules (NR-15) and international practice both anchor near 85 dBA for 8 h with halving per +3 dB (some regimes use +5 dB exchange, less protective). Impulsive noise (gunshots, hammer blows, 140+ dB peak) damages by peak pressure in microseconds, before any protective reflex; it needs peak limits, not just averages.

## Controlling noise

Engineering control follows a hierarchy, in order of reliability. **At source:** quieter machine, slower fan (fan noise scales roughly as speed^5 — a 20% speed cut buys about 5 dB), isolation mounts, damping of ringing panels. **On the path:** distance (6 dB per doubling, Topic 3), barriers (effective when they break line of sight and are large versus λ — good for high frequencies, poor for bass), enclosures (mass and sealing; a 1% open area caps reduction near 20 dB), absorption in rooms (reduces reverberant build-up, not direct sound). **At the receiver:** hearing protection, earplugs/muffs rated by attenuation (real-world fit typically half the lab rating), rotation of workers, quiet refuges. Administrative controls and PPE are last because they depend on behaviour every day; a barrier works while everyone sleeps.

Absorption is quantified by coefficient α (0 = perfect reflector, 1 = perfect absorber) and total absorption A = sum of α × area, in sabins (m²). Reverberation time RT60, the time for level to drop 60 dB after source stops, follows Sabine's formula RT60 = 0.161 V/A (V room volume in m³). A classroom needs RT60 near 0.6 s for speech clarity; a cathedral's 6 s is glorious for chant and hopeless for lectures. Rooms are acoustic instruments, tuned or not.

**Worked check 1 — ear-canal resonance and damage notch.** L = 0.025 m closed–open: f₁ = 343/(4 × 0.025) = 3430 Hz. Noise-induced hearing loss characteristically notches at 3–6 kHz, centred where the canal amplifies most. The anatomy predicts the audiogram.

**Worked check 2 — dose.** A worker: 2 h at 91 dBA, 6 h at 82 dBA. Allowed times (85/8 h, 3 dB): 91 dBA → 2 h; 82 dBA → 16 h. Dose = 2/2 + 6/16 = 1.375, i.e. 137% of allowed. Overexposed despite most of the shift being "quiet" — the 2 loud hours dominate the energy budget, as Topic 3's source-addition rule warned.

**Worked check 3 — room.** Classroom V = 180 m³, surfaces giving A = 30 sabins. RT60 = 0.161 × 180/30 = 0.97 s. Add acoustic ceiling raising A to 50: RT60 = 0.58 s, in the good range for speech. Reverberant level also falls by 10 log₁₀(50/30) = 2.2 dB.

Hearing thresholds shift with age (presbycusis): the 20 kHz top of youth falls to 12–14 kHz by middle age, more with noise history. A "mosquito tone" at 17 kHz audible to teenagers and not to their parents is this curve weaponised as a deterrent — and a reminder that "inaudible" always needs "to whom, at what age" attached.

## Exercises — calculation

1. Ear canal L = 2.7 cm. Resonance frequency? A child's canal 1.8 cm: resonance? Consequence for sensitivity peak?
2. Eardrum area 60 mm², oval window 3.0 mm², lever 1.3. Pressure amplification? In dB?
3. Interaural time difference for a source directly to the side, ear spacing 0.18 m (straight-line approximation)? At what frequency is this half a period (phase ambiguity)?
4. Dose: 4 h at 88 dBA, 4 h at 85 dBA (85/8 h, 3 dB exchange). Percent dose? Allowed extra time at 79 dBA after that?
5. A fan at 1000 rpm measures 80 dBA; noise ∝ speed^5 in power. Level at 800 rpm? At 1250 rpm?
6. Barrier/enclosure: an enclosure wall alone gives 35 dB reduction, but 2% of its area is open gaps. Estimate the cap on reduction from the open fraction (transmitted intensity at least 2% → max dB?).
7. Hall V = 5000 m³, A = 400 sabins. RT60? Absorption needed for RT60 = 1.8 s (concert use)?
8. A meter reads Leq = 87 dBA over 8 h at a workstation. Earplugs rated 25 dB lab, assume 12 dB real. Protected level and dose versus 85 dBA criterion?

## Solutions

1. f₁ = 343/(4 × 0.027) = 3180 Hz. Child: 343/(4 × 0.018) = 4760 Hz. Sensitivity peak shifts higher in children.
2. Amplification = (60/3.0) × 1.3 = 26. In dB: 20 log₁₀(26) = 28 dB pressure gain, impedance matching air to fluid.
3. Δt = 0.18/343 = 0.52 ms. Half period at f = 1/(2Δt) = 950 Hz; above roughly 1 kHz phase cues wrap and level cues take over — matching known localisation behaviour.
4. Allowed: 88 dBA → 4 h; 85 → 8 h. Dose = 4/4 + 4/8 = 150%. Already over; no extra time at any level keeps dose at 100% — controls required, not scheduling.
5. Power ratio (0.8)^5 = 0.328 → Δβ = 10 log₁₀(0.328) = −4.8 dB → 75 dBA. At 1250: (1.25)^5 = 3.05 → +4.8 dB → 85 dBA. Small speed changes, big noise changes.
6. Open 2% transmits at least 0.02 of intensity: max reduction = −10 log₁₀(0.02) = 17 dB. Gaps destroy enclosures; sealing beats thicker walls.
7. RT60 = 0.161 × 5000/400 = 2.0 s. For 1.8 s: A = 0.161 × 5000/1.8 = 447 sabins.
8. Protected: 87 − 12 = 75 dBA. Dose versus 85 criterion: allowed time at 75 dBA is 8 × 2^((85−75)/3) ≈ 81 h; 8 h is about 10% dose. Protection works if worn the whole shift — removing plugs for 30 loud minutes can dominate dose.

## Exercises — essay

1. Explain to a shopkeeper why his worker who "hears fine, just cannot understand speech in noise" may have classic noise damage, and why turning up the radio is the wrong test.
2. A factory buys earplugs instead of enclosing a 95 dBA machine. Rank this against the control hierarchy and state the failure modes of each level.
3. Why does a barrier stop traffic hiss but not the bass thump, and why does a small gap ruin an enclosure? Use wavelength and transmitted-intensity arguments.

## Summary

Ear canal resonance near 3.4 kHz, ossicle pressure gain about 22×, cochlear place-coding: a logarithmic spectrum analyser. Noise kills hair cells irreversibly, notching near 4 kHz. Measure dBA Leq with calibration; assess dose by equal energy; control at source, then path, then receiver. RT60 = 0.161V/A tunes rooms.

**What you can now do:** predict canal resonance, compute pressure gain and dose, estimate fan-speed and enclosure-gap effects, and size room absorption for a target RT60.

**Forward:** Acoustics feeds directly into thermo-acoustics and fluid mechanics later in the graph, and sideways into signal processing: every microphone, hearing aid, and noise-cancelling headphone is this sprint plus electronics.
