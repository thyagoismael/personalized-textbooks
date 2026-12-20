# Topic 2 — Intensity and Power

A 100 W light bulb and a 100 W loudspeaker are not comparable objects. The bulb turns most of its 100 W into light and heat; the loudspeaker, fed 100 W of electricity, might turn 1 W into sound and 99 W into heat in its voice coil — and 1 W of acoustic power is painfully loud, enough to fill a hall. Sound carries surprisingly little energy. This topic makes that precise: power is what the source emits, intensity is what arrives per square metre, and the inverse-square law connects them.

## Definitions

**Acoustic power** P (watts) is the total sound energy per second emitted by a source. **Intensity** I (W/m²) is power per unit area perpendicular to propagation:

$$I = P/A$$

For a point source radiating equally in all directions (isotropic), the power spreads over a sphere of area 4πr², so

$$I(r) = P/(4πr²)$$

This is the **inverse-square law**: double the distance, quarter the intensity. It is geometry, not absorption — the same power crosses a larger sphere. Real sources are directional (a loudspeaker beams forward, a voice mostly forward), which engineers describe with a directivity factor, but the 1/r² spreading underneath never goes away in open air.

Intensity also connects to pressure. For a travelling plane wave,

$$I = (Δp_rms)²/(ρv) = (Δp_max)²/(2ρv)$$

where Δp_rms = Δp_max/√2 is the root-mean-square pressure, the quantity microphones and sound-level meters report. The ρv in the denominator is Topic 1's impedance: a stiffer, denser medium needs more pressure for the same energy flow. In air ρv ≈ 412 Pa·s/m. Note the square: double the pressure amplitude, quadruple the intensity. Energy goes as amplitude squared, as it did for every oscillator and wave in this graph so far.

> **Misconception:** "A 100 W speaker is 100 W of sound, so it is as powerful as a 100 W bulb." The wattage printed on speakers is electrical power handling — how much it can survive — not acoustic output. Typical loudspeaker efficiency is 0.1–2%. A voice speaking normally emits about 10⁻⁵ W of acoustic power; shouting, about 10⁻³ W. A full orchestra peaks near 10 W acoustic. Sound is a low-energy phenomenon with a high-information content, which is why your ear needs nanometre sensitivity (Topic 1) and why logarithms (Topic 3) are unavoidable.

## How small is small?

Anchor numbers worth memorising. Threshold of hearing intensity: I₀ = 10⁻¹² W/m². Conversation at 1 m: about 10⁻⁶ W/m². A vacuum cleaner at 1 m: about 10⁻⁴ W/m². Threshold of pain: about 1 W/m². That is twelve orders of magnitude between barely audible and painful — no linear scale survives that, hence decibels next topic. For power: a whisper ≈ 10⁻¹⁰ W, normal speech ≈ 10⁻⁵ W, a chainsaw ≈ 0.1 W acoustic (from a 2 kW engine — most energy leaves as heat, vibration, and exhaust). When someone claims a device "produces powerful sound waves" with a battery, ask for the acoustic watts; the answer is almost always tiny.

## Worked checks

**Worked check 1 — speaker at distance.** A speaker emits P = 0.50 W acoustic, roughly isotropically for a first estimate. At r = 2 m: I = 0.50/(4π × 4) = 0.50/50.3 ≈ 0.0099 W/m². At r = 10 m: I = 0.50/(4π × 100) ≈ 0.00040 W/m², 25 times less, as (10/2)² = 25 demands. Units: W/m² throughout. Check magnitude: 0.01 W/m² is loud (Topic 3: 100 dB), plausible for half an acoustic watt at 2 m.

**Worked check 2 — pressure from intensity.** Conversation I = 10⁻⁶ W/m². Then Δp_rms = √(Iρv) = √(10⁻⁶ × 412) = √(4.12 × 10⁻⁴) ≈ 0.020 Pa. This matches Topic 1's 0.02 Pa for conversation — the two routes agree, as they must. Note how small this is next to atmospheric pressure 101,000 Pa: a fluctuation of two parts in ten million.

**Worked check 3 — two sources.** Two identical incoherent sources (independent, random relative phase — two people talking, two engines) each give intensity I at your ear. Intensities add: I_total = 2I. Two coherent sources in phase (same signal, equal path lengths) add amplitudes: pressure doubles, intensity quadruples, I_total = 4I. Out of phase, they cancel. This distinction — add intensities for incoherent, add amplitudes for coherent — is the single most common error in acoustics calculations, and it returns in noise control (Topic 8) and interference (already met in wave-superposition).

Absorption adds a second loss on top of spreading: air absorbs high frequencies measurably over hundreds of metres (a few dB per 100 m at 10 kHz, far less at 100 Hz), and walls, ground, and foliage absorb or reflect. Indoors, reflections build a reverberant field where intensity stops falling as 1/r² beyond a few metres — the room fills with sound energy bouncing until absorption balances input. That is why a hall is loud everywhere while the same source outdoors fades quickly. The inverse-square law is the free-field baseline; rooms and ground modify it.

## Direction, rooms, and where the simple law stops

Real sources beam. A voice radiates most power forward, little backward; a loudspeaker in a box beams high frequencies forward while bass wraps around the cabinet, because the cabinet is large compared with a treble wavelength and small compared with a bass wavelength — Topic 1's diffraction rule again. Engineers quote a directivity index: how many decibels louder on axis than an isotropic source of the same power. A horn can reach 10 dB or more, which is why stadium horns are heard across a field from a few acoustic watts. Indoors, the free-field law holds only near the source. Beyond the critical distance — where direct and reverberant intensity are equal, often just 1–3 m in a normal room — reflected energy dominates and level stays roughly constant across the room. That is why shouting across a hall works and why adding absorption, not moving seats, quiets a noisy restaurant. Outdoors over ground, reflection from the surface can add up to 6 dB (coherent pressure doubling at grazing incidence) or create interference dips at specific frequencies and heights. The inverse-square law is the skeleton; directivity, ground, and rooms put flesh on it, and a competent estimate states which regime it assumes.

## Exercises — calculation

1. A source emits 0.020 W acoustic isotropically. Intensity at 1 m, 3 m, and 10 m?
2. At what distance does that source fall to I = 10⁻⁶ W/m² (conversation level)?
3. Δp_rms = 0.20 Pa in air. Find I. Then Δp_max.
4. I = 10⁻⁴ W/m². Find Δp_rms and compare with atmospheric pressure as a ratio.
5. A directional speaker concentrates its 0.50 W into a cone covering 1/8 of the sphere. Intensity on axis at 5 m, assuming uniform in the cone and zero outside?
6. Three incoherent machines each produce I = 2 × 10⁻⁵ W/m² at a worker. Total I? If instead they were coherent and in phase (unrealistic for machines), total I?
7. A microphone diaphragm has area 1.0 cm². In a field of I = 10⁻⁶ W/m², how much acoustic power falls on it? Compare with the electrical power of a phone (about 1 W).
8. Sound intensity at 4 m from a source is 8 × 10⁻⁵ W/m². Assuming isotropic free field, find P, and I at 16 m.

## Solutions

1. I = 0.020/(4πr²). r = 1: 1.6 × 10⁻³ W/m². r = 3: 1.8 × 10⁻⁴. r = 10: 1.6 × 10⁻⁵ W/m².
2. r = √(P/(4πI)) = √(0.020/(4π × 10⁻⁶)) = √(1590) ≈ 40 m. In real air, background noise and absorption would bury it sooner.
3. I = (0.20)²/412 = 0.040/412 ≈ 9.7 × 10⁻⁵ W/m². Δp_max = √2 × 0.20 = 0.28 Pa.
4. Δp_rms = √(10⁻⁴ × 412) = √0.0412 ≈ 0.20 Pa. Ratio to 101 kPa: 2 × 10⁻⁶, two parts per million.
5. Area at 5 m covered: (4π × 25)/8 = 39.3 m². I = 0.50/39.3 ≈ 0.0127 W/m², eight times the isotropic value at 5 m (0.0016). Directivity buys intensity without more power.
6. Incoherent: I = 6 × 10⁻⁵ W/m² (intensities add). Coherent in phase: amplitudes add, factor 3 in pressure, 9 in intensity: 1.8 × 10⁻⁴ W/m².
7. P = I × A = 10⁻⁶ × 10⁻⁴ = 10⁻¹⁰ W. A phone uses 10¹⁰ times more power than the sound delivers to the microphone; the microphone is a sensor, not an energy harvester.
8. P = I × 4πr² = 8 × 10⁻⁵ × 4π × 16 = 8 × 10⁻⁵ × 201 ≈ 0.016 W. At 16 m, distance ×4, I ÷16: 5 × 10⁻⁶ W/m².

## Exercises — essay

1. Explain to a shopkeeper why moving his radio twice as far from a customer makes it much quieter, but adding a second identical radio beside the first does not make it twice as loud in energy terms — and what it does do.
2. A salesman says his 500 W speaker system will "fill the street with 500 watts of sound." Dismantle the claim with efficiency and inverse-square numbers.
3. Why does sound carry so little energy compared with light from a bulb of the same electrical power, yet still damage hearing? Where does the damage energy come from?

## Summary

Power P is emitted watts; intensity I = P/(4πr²) in free field falls as 1/r²; I = (Δp_rms)²/(ρv) ties intensity to pressure squared. Acoustic powers are tiny: speech 10⁻⁵ W, pain threshold intensity about 1 W/m², hearing threshold 10⁻¹² W/m². Incoherent sources add intensities; coherent sources add amplitudes.

**What you can now do:** convert between P, I, distance, and pressure; apply directivity as an area fraction; and decide correctly whether to add intensities or amplitudes.

**Forward:** Topic 3 compresses the twelve orders of magnitude into decibels — the scale every noise rule, datasheet, and hearing limit is written in.
