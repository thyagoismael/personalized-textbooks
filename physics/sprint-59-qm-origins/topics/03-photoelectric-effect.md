# Topic 3 — The Photoelectric Effect and Einstein's Photon

Shine ultraviolet light on a clean zinc plate connected to an electroscope. The charge leaks away. Shine bright red light instead, far brighter, and nothing happens. Brightness does not compensate for colour. That threshold behaviour, measured precisely by Lenard and others, is impossible for a classical wave and natural if light arrives in quanta.

## The experimental facts

In the **photoelectric effect**, light striking a metal surface ejects electrons, called **photoelectrons**. A typical apparatus places the metal in vacuum, collects ejected electrons on an electrode, and measures current. A retarding voltage can be applied to stop even the fastest electrons. That voltage is the **stopping potential** V0, defined by e V0 = K_max, the maximum kinetic energy of emitted electrons.

Four facts summarise the experiments. First, there is a **threshold frequency** f0, equivalently a maximum wavelength λ0, below which no electrons are emitted, however intense the light or however long you wait. Second, above threshold, K_max grows linearly with frequency, not with intensity. Third, increasing intensity above threshold increases the number of electrons per second, the current, but not K_max. Fourth, emission begins essentially immediately, even at very low intensity, with no measurable delay while energy accumulates.

Classical wave theory predicts the opposite pattern. Wave energy scales with intensity, so brighter light should give faster electrons. Any frequency should work given enough intensity or time, because energy arrives continuously over the surface and an electron could accumulate it. At low intensity there should be a delay: estimate it. Light of intensity 10^-6 W/m^2 falling on an atom-sized area, about 10^-19 m^2, delivers 10^-25 W to that atom. Accumulating 3 eV, about 5 × 10^-19 J, would take 5 × 10^6 seconds, nearly two months. Experiments show emission within nanoseconds or less. The classical picture fails quantitatively, not just qualitatively.

## Einstein's equation

Einstein proposed in 1905 that light consists of quanta, later called **photons**, each with energy E = h f, travelling at c, absorbed whole by a single electron. Energy conservation for the most favourable electron, one that escapes without extra losses, gives:

$$ K_max = h f − φ $$

The **work function** φ is the minimum energy needed to remove an electron from the metal surface. It is a material property, typically 2 to 5 eV: sodium about 2.28 eV, zinc about 4.3 eV, platinum about 5.6 eV. Threshold follows from K_max = 0: h f0 = φ, λ0 = h c/φ. For sodium, λ0 = 1240/2.28 = 544 nm, green. For zinc, 1240/4.3 = 288 nm, ultraviolet. That is why zinc needs ultraviolet and sodium responds to visible light.

Most electrons lose energy in collisions before escaping, so emitted energies range from near zero up to K_max. The equation predicts the maximum, which is what stopping potential measures. A graph of K_max, or e V0, against f is a straight line with slope h and intercept −φ. Millikan measured this line carefully from 1912 to 1916, initially hoping to disprove Einstein, and instead confirmed the slope to high precision. The same h from black-body radiation appears in a completely different experiment. That convergence is the evidence.

Intensity now has a clean meaning: more photons per second at the same f. Each photon can eject at most one electron in the ordinary regime. Current scales with photon flux. Energy per electron does not. The threshold is per-photon bookkeeping. A million red photons hitting different electrons cannot pool their energy into one electron, at ordinary intensities. At extreme laser intensities, multi-photon absorption does occur and is a real, measured nonlinear effect. It requires intensities far beyond lamps and sunlight. Stating the regime is part of stating the law.

## Photons are not tiny billiard balls

Einstein's photon is not a classical particle with a trajectory between source and metal. Interference and diffraction, from the optics sprints, still occur, and single photons build up interference patterns one detection at a time. The demonstrated result is narrower and stronger: energy is delivered in quanta h f, absorbed in single events. How to picture propagation between emission and absorption is the subject of full quantum mechanics. This sprint establishes the bookkeeping that any later picture must obey.

Solar cells are the photoelectric effect's industrial cousin, with a crucial difference. In a semiconductor, a photon with energy above the **band gap** E_g creates an electron-hole pair inside the material rather than ejecting an electron into vacuum. Silicon has E_g = 1.12 eV, threshold wavelength 1240/1.12 = 1107 nm. Photons below that energy pass through or become heat. Photons far above it waste the excess as heat, because one photon still makes one pair. That trade-off caps single-junction solar efficiency near 33 percent, the Shockley–Queisser limit, under standard assumptions. Demonstrated silicon cells reach about 27 percent in the laboratory. Claims far above the limit for a single junction, without concentration or multiple junctions, contradict measured physics and should be treated as marketing until independently verified.

> **Misconception:** "Brighter light must eject faster electrons, because it carries more energy." Total energy is not energy per photon. Doubling intensity at fixed frequency doubles photon number. Each electron still receives one quantum h f. Current doubles; K_max and stopping potential stay fixed. If your apparatus shows otherwise at lamp intensities, check for heating of the cathode, which can cause thermionic emission, a different effect.

## Measurement details that matter

Work functions depend on surface condition. Oxide layers, contamination, and crystal face change φ by tenths of an electron-volt. Photoelectric measurements therefore need clean surfaces in vacuum, and tabulated φ values carry uncertainty. Contact potentials between cathode and collector shift measured stopping voltages and must be corrected in precision work. None of this rescues classical theory: threshold, linearity, and slope h survive every correction.

The effect also runs in reverse. Electrons striking a metal lose energy and emit photons, up to E = e V for accelerating voltage V. That is X-ray tube physics: a 50 kV tube produces photons up to 50 keV, with a sharp short-wavelength cutoff λ_min = 1240/50,000 nm = 0.0248 nm. Same constant, same bookkeeping, opposite direction. Radiography dose and shielding calculations start here.

## Worked examples

**Example 1 — sodium under blue light.** λ = 400 nm, φ = 2.28 eV. Photon energy: 1240/400 = 3.10 eV. K_max = 3.10 − 2.28 = 0.82 eV. Stopping potential: 0.82 V. Fastest electron speed: v = sqrt(2 K/m_e) = sqrt(2 × 0.82 × 1.602 × 10^-19 / 9.11 × 10^-31) = sqrt(2.88 × 10^11) = 5.37 × 10^5 m/s. Check: far below c, so non-relativistic formula is fine.

**Example 2 — finding h from data.** Stopping potentials are 0.50 V at f = 6.0 × 10^14 Hz and 1.33 V at f = 8.0 × 10^14 Hz. Slope: Δ(e V0)/Δf = e × 0.83 V / 2.0 × 10^14 Hz. So h = 1.602 × 10^-19 × 0.83 / 2.0 × 10^14 = 6.65 × 10^-34 J s, close to 6.626 × 10^-34. Work function: φ = h f − e V0 at first point: h f in eV is (6.65 × 10^-34 × 6.0 × 10^14)/1.602 × 10^-19 = 2.49 eV. Minus 0.50 gives φ ≈ 1.99 eV. Two measurements, both constants recovered.

**Example 3 — photon flux and current.** A 1.0 mW beam at 500 nm hits a cathode; 1.0 percent of photons eject a collected electron. Photon energy 2.48 eV = 3.97 × 10^-19 J. Photon rate: 0.0010/3.97 × 10^-19 = 2.52 × 10^15 per second. Electron rate: 2.52 × 10^13 per second. Current: 2.52 × 10^13 × 1.602 × 10^-19 = 4.0 × 10^-6 A, 4.0 microamperes. The ratio of electrons to photons is the **quantum efficiency**, here 0.01. Real photodetectors specify it by wavelength; it is never above 1 in ordinary single-photon operation.

## Calculation exercises

1. Zinc, φ = 4.3 eV. Find threshold wavelength and frequency. Does 350 nm light eject electrons?
2. Light of λ = 300 nm strikes a metal with φ = 2.50 eV. Find K_max, stopping potential, and maximum electron speed.
3. Stopping potential is 1.20 V for λ = 350 nm. Find φ and threshold wavelength.
4. Intensity doubles at fixed frequency above threshold. State what happens to current, K_max, and stopping potential, with reasons.
5. A cathode, φ = 2.0 eV, is lit at f = 7.5 × 10^14 Hz. Find K_max. Then find f needed for K_max = 2.0 eV.
6. An X-ray tube runs at 80 kV. Find maximum photon energy and minimum wavelength.
7. Silicon, E_g = 1.12 eV. Which of 900 nm, 1100 nm, and 1300 nm photons can create electron-hole pairs? Compute each energy.
8. A photodiode receives 2.0 mW at 850 nm with quantum efficiency 0.80. Find photocurrent. Compare with the same power at 550 nm and the same efficiency.

## Essay prompts

1. List the four photoelectric facts and show, for each, what classical wave theory predicted and what Einstein's photon predicted.
2. Millikan confirmed Einstein's equation while trying to refute it. What does that episode show about how a constant like h becomes trustworthy?
3. A startup claims a single-junction solar panel at 55 percent efficiency under ordinary sunlight. Use band-gap bookkeeping to state what evidence you would demand and what physics the claim must overcome.

## Solutions

1. λ0 = 1240/4.3 = 288 nm. f0 = c/λ0 = 3.00 × 10^8 / 2.88 × 10^-7 = 1.04 × 10^15 Hz. 350 nm photons have 3.54 eV, below φ, so no emission.
2. Photon: 1240/300 = 4.13 eV. K_max = 4.13 − 2.50 = 1.63 eV. V0 = 1.63 V. Speed: sqrt(2 × 1.63 × 1.602 × 10^-19 / 9.11 × 10^-31) = 7.57 × 10^5 m/s.
3. Photon: 1240/350 = 3.54 eV. φ = 3.54 − 1.20 = 2.34 eV. λ0 = 1240/2.34 = 530 nm.
4. Current doubles, because photon flux doubles. K_max and V0 unchanged, because h f and φ are unchanged.
5. h f = 6.626 × 10^-34 × 7.5 × 10^14 = 4.97 × 10^-19 J = 3.10 eV. K_max = 3.10 − 2.0 = 1.10 eV. For K_max = 2.0 eV, need h f = 4.0 eV, f = 4.0 × 1.602 × 10^-19 / 6.626 × 10^-34 = 9.67 × 10^14 Hz.
6. E_max = 80 keV. λ_min = 1240/80,000 = 0.0155 nm = 15.5 pm.
7. 900 nm: 1.38 eV, yes. 1100 nm: 1.13 eV, barely yes. 1300 nm: 0.954 eV, no. Excess above 1.12 eV becomes heat.
8. At 850 nm, photon energy 1.46 eV = 2.34 × 10^-19 J. Photon rate: 0.0020/2.34 × 10^-19 = 8.55 × 10^15/s. Current: 0.80 × 8.55 × 10^15 × 1.602 × 10^-19 = 1.10 × 10^-3 A. At 550 nm, photons carry more energy, so fewer per watt: rate 5.54 × 10^15/s, current 0.71 mA. Same power, longer wavelength, more photons, more current at equal efficiency.

## Summary

The photoelectric effect shows a threshold frequency, K_max linear in f, current set by intensity, and immediate emission. Einstein's equation K_max = h f − φ explains all four with photons of energy h f absorbed whole. The slope of stopping potential against frequency measures h. Semiconductors replace work function with band gap; the bookkeeping is identical and sets solar-cell limits.

**What you can now do:** compute thresholds, stopping potentials, electron speeds, photon fluxes, and photocurrents, and separate photon number from photon energy without confusion.

Forward link: Topic 4 gives the photon momentum, p = h/λ, and tests it in Compton scattering, where light collides with electrons like a particle.
