# Topic 1 — Sound as a Pressure Wave, Speed of Sound

Clap your hands in a room. Nothing travels from your hands to your ear except a disturbance: air near your palms is squeezed, that squeeze pushes the next layer, and so on. The air molecules themselves only jiggle back and forth around fixed positions, by micrometres for ordinary speech. What crosses the room at about 343 m/s is the pattern of compression and rarefaction. That is the whole subject of this sprint in one sentence: sound is a travelling pattern of pressure in a medium, and everything else — loudness, pipes, instruments, hearing damage — is bookkeeping on that pattern.

## What a sound wave is

**Sound** is a longitudinal mechanical wave: the displacement of the medium is parallel to the direction of propagation. A loudspeaker cone moves out, compressing the air in front of it; it moves in, rarefying it. The result is a pressure field

$$p(x,t) = p_0 + Δp(x,t)$$

where p₀ is the ambient pressure (about 101 kPa at sea level) and Δp is the **acoustic pressure**, the small fluctuation that is the sound. For a pure tone travelling in the +x direction,

$$Δp = Δp_max cos(kx − ωt),    s(x,t) = s_max sin(kx − ωt)$$

where s is the displacement of air parcels from equilibrium. Note the phase: pressure and displacement are 90° out of phase. Where displacement is maximum, neighbouring parcels are displaced by nearly the same amount, so the air is neither compressed nor stretched and Δp = 0. Where displacement passes through zero with the steepest slope, parcels pile up or spread out most, and |Δp| is maximum. This quarter-cycle offset surprises everyone once; remember it, because it explains nodes in pipes in Topic 4: a closed end forces s = 0 but gives maximum pressure swing.

The link between the two amplitudes is

$$Δp_max = ρ v ω s_max = ρ v (2πf) s_max$$

with ρ the density of air (about 1.20 kg/m³ at 20 °C) and v the speed of sound. The product ρv, about 412 Pa·s/m for air, is called the **specific acoustic impedance** of the medium. It will return in Topic 2.

> **Misconception:** "Sound is air blowing from the source to the ear." No. In a sound wave there is no net transport of air; a candle flame in front of a loudspeaker flickers back and forth but is not blown out by the sound, however loud. Wind is bulk flow; sound is a pressure pattern moving through nearly stationary air. Confusing the two leads to the false idea that sound needs a wind to travel, or that it cannot travel against one — it can, just slightly slower relative to the ground.

## The speed of sound

For any fluid, the speed of a small pressure disturbance is set by stiffness over inertia:

$$v = √(B/ρ)$$

where B is the **bulk modulus**, how much pressure rises per fractional compression. For a gas compressed rapidly (adiabatically, no time for heat to flow), B = γp₀, with γ = 1.40 for air. Using the ideal-gas law this becomes

$$v = √(γRT/M)$$

with R = 8.314 J/(mol·K), T the absolute temperature, and M the molar mass (0.029 kg/mol for air). Read the formula: speed depends on temperature and on the gas, but **not on pressure** for an ideal gas — doubling p₀ doubles B and ρ together. At 20 °C (293 K): v = √(1.40 × 8.314 × 293 / 0.029) = √117,600 ≈ 343 m/s. A useful linear approximation near room temperature:

$$v ≈ 331 + 0.6 × T_C   m/s$$

where T_C is temperature in Celsius. Each extra degree adds 0.6 m/s, about 0.18%.

In other media the stiffness wins by far. In water, B ≈ 2.2 GPa and ρ = 1000 kg/m³, giving v ≈ 1480 m/s. In steel, v ≈ 5000 m/s. That is why a train is heard through the rail before it is heard through the air, and why whales' calls cross oceans: the medium, not the loudness, sets the speed. In vacuum there is no medium, no B, no ρ — no sound at all. Explosions in space films are silent in reality.

## Frequency, wavelength, and the audible band

From the wave equation sprint you have v = fλ. Human hearing spans roughly 20 Hz to 20 kHz (young ears; the top falls with age, Topic 8). At 343 m/s that is λ from 17 m down to 17 mm — three orders of magnitude. Speech fundamentals sit near 100–250 Hz (λ ≈ 1.4–3.4 m), which is why low sounds bend around doorways and corners (diffraction is strong when λ is comparable to the obstacle) while high sounds cast sharp acoustic shadows. A wall blocks a whistle far better than a bass drum, not because the drum is louder but because its wavelength is the size of the room.

**Worked check 1 — thunder.** Lightning flashes; thunder arrives 6.0 s later. Distance = v t = 343 × 6.0 ≈ 2060 m, about 2.1 km. The rule "count seconds, divide by 3, get kilometres" is this calculation with v ≈ 333 m/s. Units: (m/s)(s) = m. Sanity: light takes 7 microseconds for the same trip, so treating the flash as instant is safe.

**Worked check 2 — hot day.** At 35 °C, v ≈ 331 + 0.6 × 35 = 352 m/s. A 440 Hz tuning fork then has λ = 352/440 = 0.80 m, versus 0.78 m at 20 °C. The fork's frequency is set by its steel, not the air; the wavelength absorbs the change. Instruments tuned by air columns (organ, flute) drift sharp on hot days for exactly this reason (Topic 4).

**Worked check 3 — displacement amplitude.** Conversation at 1 m has Δp_max ≈ 0.02 Pa (Topic 3 will call this about 60 dB). Then s_max = Δp_max/(ρv·2πf) with f = 500 Hz: s_max = 0.02/(412 × 3140) ≈ 1.5 × 10⁻⁸ m = 15 nanometres. Air parcels move less than the width of a virus, yet your eardrum detects it. Hearing is an absurdly sensitive pressure gauge; keep that scale in mind when Topic 3 uses logarithms because linear scales are hopeless.

## Exercises — calculation

1. A shout echoes off a cliff and returns after 2.4 s at 25 °C. How far is the cliff?
2. Compute v from √(γRT/M) at 0 °C and at 40 °C. Compare with the 331 + 0.6T_C rule.
3. A 100 Hz bass note and a 10 kHz cymbal component: wavelengths in air at 20 °C? Which diffracts around a 1 m doorway, and why?
4. In water (v = 1480 m/s), what is λ of a 440 Hz tone? A diver hears a boat engine: does its pitch change underwater? Explain in one line.
5. A pressure amplitude Δp_max = 0.20 Pa at f = 1000 Hz. Find s_max in air.
6. Helium: γ = 1.66, M = 0.004 kg/mol. Find v at 20 °C. Why does a helium voice sound squeaky even though the vocal cords vibrate at nearly the same rate? (Hint: Topic 4 resonance.)
7. Two microphones 0.50 m apart record a clap 1.2 ms apart. Estimate v and the temperature.
8. A jet flies at 250 m/s at altitude where v = 295 m/s. Its Mach number? How long after it passes overhead at 10 km altitude does its sound reach you, roughly (ignore geometry subtleties)?

## Solutions

1. v = 331 + 15 = 346 m/s. Round trip 2d = 346 × 2.4 = 830 m, so d ≈ 415 m.
2. 0 °C: √(1.40 × 8.314 × 273/0.029) = √109,600 ≈ 331 m/s. 40 °C: T = 313 K, v ≈ 355 m/s. Rule gives 331 and 355 m/s. Agreement within 0.1%.
3. λ(100 Hz) = 3.43 m; λ(10 kHz) = 3.4 cm. The bass wavelength exceeds the doorway, so it diffracts strongly; the cymbal wavelength is far smaller, so it travels in near-straight rays and is shadowed.
4. λ = 1480/440 = 3.36 m. Pitch (frequency) is set by the source and does not change crossing media; wavelength and speed change together.
5. s_max = 0.20/(412 × 2π × 1000) = 0.20/(2.59 × 10⁶) ≈ 7.7 × 10⁻⁸ m = 77 nm.
6. v = √(1.66 × 8.314 × 293/0.004) = √1,011,000 ≈ 1005 m/s, about 3× air. Vocal-cord frequency barely changes, but the vocal tract's resonances (formants) scale with v, shifting up ~3×; the timbre, not the pitch, is what squeaks.
7. v = 0.50/0.0012 = 417 m/s — too fast for air at any normal temperature (would need T_C ≈ 143 °C). Something is wrong: the microphones are probably not aligned with the propagation direction, so the path difference is less than 0.50 m. A good check catches bad geometry.
8. Mach = 250/295 = 0.85, subsonic. Sound from 10 km overhead: t = 10,000/295 ≈ 34 s. By then the jet is 8.5 km away horizontally; you hear where it was, not where it is.

## Exercises — essay

1. Explain to a shopkeeper why he hears the bass from a passing car stereo through his closed shop but not the lyrics, using wavelength and diffraction numbers.
2. "If I shout louder, my voice travels faster." Attack or defend with the formula v = √(γRT/M), and state what louder actually changes.
3. Why is there no sound in space, but there is sound in water and steel? What property must a medium have, and what happens to v as a gas is pumped out of a jar with a ringing bell inside?

## Summary

Sound is a longitudinal pressure wave; air parcels oscillate in place, 90° out of phase with pressure. Speed v = √(γRT/M) ≈ 331 + 0.6T_C m/s in air, independent of pressure and loudness, much faster in liquids and solids, zero in vacuum. Audible wavelengths span 17 m to 17 mm, which controls diffraction and shadowing.

**What you can now do:** estimate distances from echo/thunder timing, correct v for temperature, convert between f and λ in any medium, and estimate air-parcel displacement from pressure amplitude.

**Forward:** Topic 2 turns pressure amplitude into power and intensity — how much energy the wave actually carries. The impedance ρv defined here is the conversion factor.
