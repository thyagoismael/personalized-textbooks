# Appendix — Transitions in Engineering: Lasers, Spectroscopy, Solar Cells, Qubits

Curiosity reading. The evaluation does not depend on this appendix. One subsection per topic, with concrete systems and numbers. Read it for where transition physics earns money, sets measurement limits, or decides which designs are possible at all.

## A.1 Amplitudes and matrix elements in device design

Every optical device begins with a matrix element. LED and laser-diode design chooses semiconductor alloys — gallium arsenide, indium gallium nitride — whose band-edge states overlap strongly, giving large dipole matrix elements and radiative rates near 10⁹ /s. Indirect-bandgap silicon has a near-zero matrix element for band-edge emission because momentum conservation requires a phonon to assist; its radiative lifetime stretches toward milliseconds, which is why silicon is a superb solar-cell and electronics material and a poor light emitter. The same overlap logic governs molecular design for OLEDs, where oscillator strength, essentially |d|² scaled by frequency, is computed before synthesis. A factor of three in matrix element is a factor of nine in rate, and often the difference between a product and a curiosity.

Quantum-dot and defect emitters push this further: a single nitrogen-vacancy centre in diamond emits through a transition whose matrix element is fixed by the defect's symmetry, and its spin sublevels are addressed by microwaves while read out optically. The device is a matrix-element sandwich — optical rates for readout, magnetic rates for control — and its performance figures are quoted entirely in the language of Topics 1 and 3.

## A.2 Resonance width and frequency metrology

The sinc-squared peak's narrowing with time is the foundation of precision spectroscopy. Interrogating caesium atoms for about one second in a fountain clock defines the second through the 9,192,631,770 Hz hyperfine transition with fractional uncertainty near 10⁻¹⁶. Optical clocks interrogate forbidden transitions near 5×10¹⁴ Hz for similar times and reach fractional uncertainties near 10⁻¹⁸, sensitive to height differences of centimetres through gravitational redshift. The engineering trade is explicit in Topic 2's formulas: longer interrogation narrows the peak, but atoms fall, decohere, or drift during that time, so clock design is largely the art of buying coherent time — laser cooling, trapping, and shielding — at acceptable cost.

Frequency combs turn the same narrowing into a ruler: a mode-locked laser emits millions of equally spaced lines whose spacing is a radio frequency, bridging optical and microwave domains so optical clock frequencies can be counted electronically. Without that bridge, optical clocks would be precise but unreadable.

## A.3 Rabi control in MRI, NMR, and quantum gates

Magnetic resonance is Rabi physics with radio waves. A 3 T MRI scanner drives proton spins at 128 MHz with π/2 pulses near a millisecond; pulse sequences choreograph rotations and free precession to encode position into phase, building images voxel by voxel. Chemistry's NMR spectrometers at 600 MHz and above resolve molecular structure through tiny frequency shifts between nuclear environments. Superconducting and trapped-ion qubits use the same pulse-area control at microwave or optical frequencies, with gate times from 20 ns (superconducting) to tens of microseconds (ions), each platform trading speed against coherence. In all three fields, calibration means measuring Ω and Δ precisely; an uncalibrated pulse is a wrong rotation, and a wrong rotation is a wrong answer.

Pulse shaping closes the loop between the two regimes: shaped radio-frequency and microwave pulses implement rotations that are robust against detuning spread across a sample, so an MRI image or a qubit gate tolerates the inhomogeneous broadening of Topic 7 instead of being destroyed by it.

## A.4 Fermi's golden rule in semiconductors and detectors

Golden-rule rates set the speed limits of optoelectronics. Absorption coefficients in direct-gap semiconductors reach 10⁵ /cm because the joint density of states and matrix element are both large; a micrometre of material absorbs most incident light. Photodetectors convert that absorption into current with bandwidths past 100 GHz in communications receivers. Scattering rates from the same rule — electron-phonon, impurity, intervalley — determine mobility and hence transistor speed; Monte Carlo device simulators are, at core, golden-rule rate tables sampled millions of times. Neutron detectors, radiation dosimeters, and particle-physics cross-sections are the rule applied to nuclear final states. Wherever a rate is needed and a continuum exists, this formula is the first estimate and often the final one.

The rule also prices rarity. Neutrino detectors need kilotons of target because weak-interaction cross-sections near 10⁻⁴⁴ cm² make the golden-rule rate tiny despite enormous fluxes; gravitational-wave detectors similarly integrate minuscule coupling over long times and large masses. When a rate is hopeless, the formula tells you exactly which factor — flux, target count, coupling, or density of states — must grow, and by how much.

## A.5 Einstein coefficients in lighting and displays

Lighting engineering is A-coefficient management. Phosphor-converted white LEDs pair a blue die (fast, allowed, nanosecond lifetime) with a yellow phosphor whose forbidden-ish transitions give microsecond decay — long enough to saturate at high drive, one limit on LED brightness. Fluorescent lamps rely on mercury's 254 nm line, an allowed transition with A near 10⁸ /s, converted by phosphors to visible light. Laser displays and LiDAR choose transitions with large stimulated-emission cross-sections, which Einstein's relations tie to A and linewidth: narrow line, large cross-section, low threshold. Display brightness, lamp efficacy, and LiDAR range all trace back to these coefficients and the populations a power supply can sustain.

Micro-LED displays for augmented-reality glasses fight the same coefficients at small size: as emitters shrink toward micrometres, surface recombination adds a non-radiative rate that competes with A, and efficiency falls unless surfaces are passivated. Rate bookkeeping, again, is the design tool.

## A.6 Selection rules in materials and clocks

Forbiddenness is a resource. Rare-earth ions in crystals emit through parity-forbidden f–f transitions: narrow lines, millisecond lifetimes, weak absorption — ideal for fibre amplifiers, where erbium's metastable level stores pump energy, and for phosphors, where narrow emission gives saturated colour. Atomic clocks choose doubly forbidden transitions, such as aluminium ion's clock line with natural width near 8 mHz, trading signal strength for stability. In astronomy, forbidden lines of oxygen and nitrogen diagnose nebular density precisely because collisions quench them at known rates. Materials selection often means choosing which selection rules to live with: allowed for brightness, forbidden for storage and precision.

Nuclear clocks under development use a thorium-229 transition near 8 eV whose forbiddenness gives an exceptionally narrow line and insensitivity to external fields, promising stability beyond atomic clocks if the transition can be driven and read reliably. Forbiddenness, once a spectroscopic nuisance, is now a metrological frontier.

## A.7 Linewidth in communications and sensing

Dense wavelength-division multiplexing packs optical channels 50 GHz apart near 1550 nm, demanding laser linewidths far below channel spacing; distributed-feedback lasers achieve megahertz widths, external-cavity lasers kilohertz. Gas sensing exploits the opposite: tune a narrow laser across a pressure-broadened absorption line near atmospheric pressure, width gigahertz, and measure concentration from line area, immune to broadening details. Doppler broadening sets the resolution of lidar wind measurements and the temperature readout of stellar spectra. In each case the line shape of Topic 7 is either the specification to beat or the signal to read, and confusing homogeneous with inhomogeneous broadening leads to wrong saturation predictions and wrong instruments.

Astronomical spectrographs exploit the converse: stellar absorption lines broadened by rotation and turbulence encode spin and convection, and exoplanet atmospheres are read through transit spectra where line areas give abundances. The profile is data, provided the instrument function is known.

## A.8 Rate equations in power, energy, and quantum hardware

Solar-cell efficiency limits are rate-equation limits. The Shockley–Queisser bound near 33 percent for single-junction cells follows from detailed balance between absorption and radiative emission — Einstein's argument applied to a semiconductor. Real silicon cells past 26 percent approach it by suppressing non-radiative rates through passivation; perovskite cells rose past 25 percent in a decade by the same rate management. Fibre amplifiers carrying intercontinental traffic run four-level rate equations with gain near 30 dB and noise figures near the 3 dB quantum limit set by spontaneous emission. Quantum computers budget errors through T₁ and T₂ rates, with surface-code thresholds near 0.1–1 percent error per gate translating directly into required lifetimes and Rabi frequencies. From power grids to qubits, populations and rates remain the working language of transition engineering.

A worked device estimate, end to end, shows the method. Take a hypothetical fibre amplifier and price it with sprint formulas alone. Erbium ions in silica have a metastable upper level with lifetime near 10 ms, so stored energy decays slowly and pumping at 980 nm with a few hundred milliwatts maintains inversion over metres of fibre. The 1550 nm signal sees stimulated-emission cross-section near 5×10⁻²⁵ m²; with inversion density near 10²⁴ per cubic metre, small-signal gain coefficient g₀ = σΔN is near 0.5 per metre, so ten metres give about 22 dB before saturation — the right neighbourhood for real devices, which reach 30 dB with optimized doping and length. Saturation power sits near a milliwatt in the fibre core, so output clamps at tens of milliwatts per pump watt. Spontaneous emission into the signal bandwidth sets noise figure near 4 dB in practice against the 3 dB detailed-balance floor. Every number in that paragraph came from a matrix element, a lifetime, a cross-section, or a rate equation in this sprint. That is the standard to hold yourself to: unfamiliar device, four estimated quantities, defensible answer.

The same exercise for a solar cell, a clock, or a qubit differs only in which factor is scarce — density of states, coherence time, or coupling. Naming the scarce factor correctly is most of engineering judgement in this domain.

## A closing note on scales

One set of formulas spans lifetimes from femtoseconds to years, frequencies from hertz to exahertz, and devices from lamps to quantum computers. The variables that change are matrix element, density of states, detuning, and coherence time. Learning to estimate those four quantities for an unfamiliar system — and to say which regime, coherent or rate-like, the system lives in — is the transferable skill this sprint was built to install. Everything else is arithmetic.
