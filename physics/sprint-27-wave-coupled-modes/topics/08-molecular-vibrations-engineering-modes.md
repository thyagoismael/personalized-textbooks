# 8. Molecular Vibrations and Engineering Modes: The Same Idea at Two Scales

Shine infrared light through a gas of carbon dioxide and certain frequencies vanish from the spectrum, absorbed. Those frequencies are the normal-mode frequencies of the CO₂ molecule: its atoms, bonded by spring-like forces, vibrating in patterns exactly analogous to masses on springs. Meanwhile, an engineer taps a machine housing, records the ringing spectrum, and reads off its modal frequencies to find why it hums at running speed. Same mathematics, scales differing by a factor of a billion. This closing topic introduces both, because recognising one structure in two domains is most of what physical intuition is.

## Molecules as coupled oscillators

A molecule of N atoms has 3N coordinates. Six of the modes (five for a linear molecule) are not vibrations at all: three translations of the whole molecule and three rotations, with zero restoring force in free space — the free-ended chain's zero mode from Topic 5, in 3D. The remaining **vibrational modes** number 3N − 6 (nonlinear) or 3N − 5 (linear). Water, H₂O, N = 3, bent: 3 vibrational modes. CO₂, N = 3, linear: 4 vibrational modes counting a doubly degenerate bend (two perpendicular bending patterns at the same frequency). Methane, CH₄, N = 5: 9 vibrational modes, several degenerate by symmetry.

Each vibrational mode has a shape — which atoms move, in which directions, in phase or antiphase — and a frequency set by bond stiffness and atomic masses, typically 10¹³ to 10¹⁴ Hz, infrared. **Stretching modes** change bond lengths; **bending modes** change bond angles and are usually lower in frequency, because bending a bond is easier than stretching it, just as a spring is easier to deflect sideways than to extend. For a diatomic molecule there is one vibrational mode, the stretch, with ω = √(k_bond/μ_r), where μ_r = m₁m₂/(m₁ + m₂) is the **reduced mass**. That formula is the two-oscillator antisymmetric mode in disguise: centre of mass still, atoms moving oppositely.

A mode absorbs infrared light only if its vibration changes the molecule's electric dipole moment — the **selection rule** for IR activity, analogous to Topic 6's modal force: the light's electric field must have a component along the mode's dipole pattern, or the mode is not driven. CO₂'s symmetric stretch (both oxygens out together, carbon still) keeps the molecule symmetric, dipole always zero: IR-inactive. Its antisymmetric stretch and bends create a dipole: IR-active, hence CO₂ absorbs infrared and acts as a greenhouse gas. Nitrogen and oxygen, diatomic with identical atoms, have no dipole change in their only mode: IR-inactive, which is why the bulk atmosphere is transparent to thermal infrared and trace gases matter. Mode symmetry, Topic 2, deciding climate-relevant spectroscopy: that is the reach of this sprint's ideas.

## Worked check 1: HCl vibration

Hydrogen chloride: bond stiffness k_bond ≈ 480 N/m. Masses: H ≈ 1.67×10⁻²⁷ kg, Cl ≈ 35 times heavier, so reduced mass μ_r ≈ (1 × 35/36) atomic units ≈ 0.97 × 1.66×10⁻²⁷ ≈ 1.61×10⁻²⁷ kg, dominated by the light hydrogen. ω = √(480 / 1.61×10⁻²⁷) = √(2.98×10²⁹) ≈ 5.46×10¹⁴ rad/s. f = ω/(2π) ≈ 8.7×10¹³ Hz. Wavelength λ = c/f = 3.0×10⁸ / 8.7×10¹³ ≈ 3.4×10⁻⁶ m, mid-infrared, matching the measured HCl absorption near 3.46 micrometres. Order-of-magnitude agreement from a spring model is the point: bonds really do behave like stiff springs for small vibrations, and spectroscopy measures k_bond and masses through mode frequencies. Replace H with deuterium (twice the mass) and the frequency falls by about √2 — isotope shifts in spectra are exactly this calculation.

## Engineering modes: structures and machines

A structure — bridge, building, turbine blade, circuit board — is a continuous elastic body, hence infinitely many modes in principle, but practice focuses on the lowest ones and any near excitation frequencies. **Modal analysis** is the engineering discipline of computing or measuring mode frequencies, shapes, and damping. Computed by finite-element software solving K A = ω² M A with millions of degrees of freedom (Topic 3's generalised eigenvalue problem); measured by **experimental modal analysis**: excite with an instrumented hammer or shaker, record accelerometers, extract peaks and shapes. Definitions: a **mode shape** in a structure is the deflection pattern; the **modal mass** and **modal stiffness** are the effective single-oscillator parameters for that mode; **modal damping ratio** ζ_j is measured per mode, often 0.1% to 2% for metal structures, higher with joints and coatings.

Design rules follow directly from earlier topics. Keep excitation frequencies (motor rotation, blade passing, vortex shedding, footfall harmonics) away from modal frequencies, ideally by 10–20% margin, because Q can be 50–500 and peaks are tall and narrow. If you cannot move the excitation, move the mode: add stiffness (raises ω), add mass (lowers ω), or add damping (lowers peak, widens it). Place sensors and actuators with shapes in mind: antinodes for sensing and control authority, nodes for isolation. Expect mode shapes to be the failure map: maximum stress occurs where curvature of the shape is greatest, not where displacement is greatest — a cantilever's root, not its tip.

## Worked check 2: a floor that bounces

An office floor has fundamental mode f₁ = 6.0 Hz, modal mass 4000 kg, damping ζ = 0.01 (Q = 50). A person walking at 2 steps per second applies force harmonics at 2, 4, 6, 8 Hz; the third harmonic lands on the mode. Harmonic force amplitude at 6 Hz, say F₀ = 70 N (a fraction of body weight). Resonant modal amplitude A ≈ (F₀/k_modal) × Q, with k_modal = m_modal ω₁² = 4000 × (37.7)² ≈ 5.7×10⁶ N/m. Static deflection 70/5.7×10⁶ = 1.2×10⁻⁵ m; times Q = 50 gives 6×10⁻⁴ m, 0.6 mm at 6 Hz. Acceleration amplitude ω²A = 1420 × 0.0006 ≈ 0.87 m/s², near 0.09 g — easily felt, enough to annoy and to blur microscope images. Fixes by the book: stiffen floor (raise f₁ above walking harmonics, expensive), add mass, add damping (tuned mass damper, Topic 6), or accept and relocate sensitive equipment to a node region near columns. Numbers first, then choose; that is the engineering use of modes.

MEMS devices — phone accelerometers, quartz and silicon resonators — are modes engineered at micrometre scale: a proof mass on flexures, one mode used for sensing, others pushed far away in frequency by geometry. A tuning fork's two tines are coupled oscillators whose antisymmetric mode is the working mode: forces at the stem cancel, so little energy leaks into the mount, Q is high, frequency stable. The fork is Topic 2 with a handle.

> **Misconception:** "Molecular vibrations and structural modes are only an analogy; real molecules need quantum mechanics, so the spring picture is wrong." The mode shapes and frequencies from the classical spring model are what quantum mechanics quantises: each mode becomes a quantum harmonic oscillator with energy levels (n + 1/2)ħω. Spectroscopy measures those level spacings, hence ω. The classical mode analysis is not replaced; it is the input. Likewise, structural modes are exact within linear elasticity. Analogy is the wrong word — it is the same linear algebra.

## Exercises

Calculation (solutions at the end):

1. How many vibrational modes for NH₃ (N = 4, nonlinear), C₂H₂ (N = 4, linear), benzene C₆H₆ (N = 12, nonlinear)?
2. Diatomic with k_bond = 1000 N/m, reduced mass 1.0×10⁻²⁶ kg. Find ω, f, λ.
3. CO stretch frequency f = 6.4×10¹³ Hz. Reduced mass of CO: C = 12, O = 16 units, μ_r = 12×16/28 = 6.86 units = 1.14×10⁻²⁶ kg. Estimate k_bond.
4. Replace H by D in HCl (mass doubles, μ_r roughly doubles). New frequency ratio and approximate f?
5. Structure mode f = 25 Hz, ζ = 0.005. Find Q, bandwidth Δf, ring-down time constant τ = 1/(ζω).
6. A motor runs at 1480 rpm. Its rotation frequency? A mounting frame mode at 24 Hz: margin in percent? Acceptable by the 10–20% rule?
7. Floor of Worked check 2 with damping raised to ζ = 0.05 by a damper. New Q, amplitude, acceleration.
8. Tuning fork f = 440 Hz, Q = 5000 in air. Bandwidth and ring-down τ = Q/(πf)?

Essay:

1. Explain why N₂ and O₂ are not greenhouse gases but CO₂ and H₂O are, using mode shapes and dipole selection rules, for a reader who knows Topic 2.
2. A turbine blade cracks at its root although tip displacement is largest. Explain with mode curvature and stress, and say what design changes raise the mode frequency or reduce root stress.
3. Compare a molecule, a guitar string, and a building as mode systems: degrees of freedom, mode count, typical frequencies, damping, and what "driving" each one means.

### Solutions

1. NH₃: 3×4 − 6 = 6. C₂H₂ linear: 3×4 − 5 = 7. Benzene: 3×12 − 6 = 30.
2. ω = √(1000/10⁻²⁶) = √(10²⁹) = 3.16×10¹⁴ rad/s. f = 5.0×10¹³ Hz. λ = 6.0×10⁻⁶ m.
3. ω = 2π × 6.4×10¹³ = 4.02×10¹⁴ rad/s. k = μ_r ω² = 1.14×10⁻²⁶ × 1.62×10²⁹ ≈ 1850 N/m. Stiff, consistent with a triple-bond-like CO.
4. f scales as 1/√μ_r: ratio 1/√2 = 0.71. f ≈ 6.2×10¹³ Hz.
5. Q = 1/(2ζ) = 100. Δf = f/Q = 0.25 Hz. τ = 1/(0.005 × 157) = 1.27 s.
6. 1480/60 = 24.7 Hz. Mode at 24 Hz is within 3% — unacceptable; expect strong resonant response. Stiffen, add mass, or isolate.
7. Q = 10. Amplitude 0.12 mm, acceleration ≈ 0.17 m/s². Five times better; likely acceptable.
8. Δf = 440/5000 = 0.088 Hz. τ = 5000/(π × 440) = 3.6 s. Hence the long, pure ring.

## Summary

Molecules vibrate in 3N − 6 (or 3N − 5) normal modes; symmetry and dipole selection rules decide infrared activity, with greenhouse consequences. Structures and machines are modal systems too: frequencies, shapes, and per-mode damping govern resonance risk, sensor placement, and fixes. You can now count molecular modes, estimate bond stiffness from spectra, and apply modal design rules with numbers. Forward: the wave-equation sprint develops Topic 7's continuum limit; later, quantum sprints quantise these same modes, and acoustics applies them to air in rooms and pipes.
