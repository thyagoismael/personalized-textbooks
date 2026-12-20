# Topic 5 — The Critical Point and Diverging Fluctuations

Seal carbon dioxide in a strong glass tube at its critical density and heat it toward 304.1 K. The meniscus between liquid and gas fades, and the fluid turns milky, scattering light so strongly it looks like fog. This is critical opalescence. Nothing is boiling and nothing is condensing in the ordinary sense. Density fluctuations — patches slightly denser or rarer than average — have grown to the size of the wavelength of light, hundreds of nanometres, involving billions of molecules moving together, and they scatter light the way fog droplets do. At the critical point, fluctuations stop being microscopic noise and become the main phenomenon. This topic makes that statement quantitative.

Away from T_c, fluctuations have a characteristic size, the **correlation length** ξ (Greek xi). It answers: over what distance does knowing the state here tell you about the state there? In a magnet above T_c, a spin pointing up makes neighbours within about ξ more likely to point up; beyond ξ, no influence. The correlation function, the average product of spins a distance r apart, decays roughly as exp(−r/ξ) (with a power-law prefactor we meet in Topic 6). Normally ξ is a few atomic spacings. As T approaches T_c, ξ grows without bound:

$$ξ = ξ_0 |t|^(−ν)$$

where t = (T − T_c)/T_c, ξ_0 is a microscopic length of order an atomic spacing, and ν (Greek nu) is a critical exponent, about 0.63 for 3D Ising-like systems, 1 for the 2D Ising model, 1/2 in mean-field theory. At T_c exactly, ξ is infinite: correlations decay as a pure power law, with no characteristic length at all. The system looks statistically similar at every scale — patches within patches within patches. That scale-free structure is the deep reason for universality (Topic 7) and the target of renormalisation (Topic 8).

Diverging ξ drags other quantities with it. The **susceptibility** χ, response of m to a small field, diverges because a field can align whole correlated patches at once; the bigger the patch, the bigger the response. Heat capacity diverges or jumps because energy fluctuations are large when patches reorganise. Compressibility of a fluid diverges at the liquid–gas critical point: near T_c, a tiny pressure change produces a large density change, which is the same statement as density fluctuations being huge — the fluctuation–response connection of statistical mechanics, where response functions measure equilibrium fluctuation sizes. Critical slowing down accompanies all of it: large patches take long to rearrange, so equilibration near T_c becomes slow, in simulations and in real experiments. A system at its critical point is sluggish, noisy, and exquisitely sensitive. For measurement that is a nuisance; for detecting the transition it is a gift, because diverging responses are unmissable signals.

## Numbers: how big is "diverging"?

"Diverges" can sound abstract. Put numbers in. Take ξ_0 = 0.3 nm, roughly one molecular spacing, and ν = 0.63. At |t| = 0.01 (1% from T_c, about 3 K for CO2), ξ = 0.3 × 0.01^(−0.63) nm = 0.3 × 18.2 = 5.5 nm. At |t| = 0.001, ξ = 0.3 × 77.6 = 23 nm. At |t| = 10⁻⁶ — temperature controlled to about 0.0003 K for CO2 — ξ = 0.3 × 6026 ≈ 1800 nm = 1.8 micrometres, several wavelengths of visible light. Opalescence appears well before that, once ξ reaches a sizable fraction of the wavelength. The lesson: divergence is a power law, not an explosion. Each factor of 10 closer to T_c multiplies ξ by 10^ν ≈ 4.3. You must control temperature extraordinarily well to make ξ truly macroscopic, which is why critical-point experiments are precision instruments, and why gravity, which stratifies a fluid sample by density over centimetres, is a serious systematic error near the critical point — NASA flew critical-fluid experiments in orbit to remove it.

Finite size cuts the divergence off. In a sample or simulation box of size L, ξ cannot exceed L; when the formula predicts ξ beyond L, measured quantities saturate and the transition rounds over a window |t| of order (ξ_0/L)^(1/ν). This finite-size rounding is not just a limitation; analysing how rounding depends on L is a standard way to extract exponents from simulations. It also explains why nanoparticles and thin films show shifted, smeared transitions: their L is small, so the critical region is wide. A 10 nm magnetic particle does not have the sharp T_c of bulk iron, and designing with bulk numbers would be an error.

The same divergence explains mean-field's failure from Topic 4. Mean-field assumes each spin sees the global average. When ξ spans thousands of spacings, a spin's actual neighbourhood is a patch that may be strongly ordered one way while the global m is near zero. The average is unrepresentative exactly where the transition happens. Conversely, far from T_c, ξ is microscopic, neighbourhoods self-average, and mean-field works. The correlation length is thus the diagnostic for which theory to trust: compare ξ with microscopic scales and with system size.

> **Misconception:** "At T_c the system becomes completely disordered, like a gas of independent spins." The opposite: at T_c correlations are maximal in range. Spins are correlated over all distances, just with no net direction. Disorder of direction coexists with order of correlation. A photograph of the 2D Ising model at T_c shows clusters of all sizes, nothing like independent coin flips.

> **Misconception:** "Diverging susceptibility means infinite magnetisation from a tiny field." Susceptibility is a derivative at zero field; as m grows toward saturation the response falls. A small field near T_c produces a large but finite m, scaling as h^(1/δ) at T_c (Topic 6). Divergence of a slope is not divergence of the quantity.

## Worked checks

**Check 1 — correlation length scale-up.** With ξ_0 = 0.3 nm, ν = 0.63: at |t| = 10⁻⁴, ξ = 0.3 × 10^(4 × 0.63) = 0.3 × 10^2.52 = 0.3 × 331 = 99 nm. A correlated patch of diameter ~100 nm contains of order (100/0.3)³ ≈ 3.7 × 10⁷ molecules. Check the method: |t|^(−ν) with |t| = 10⁻⁴ is 10^(4ν). Writing powers of ten this way avoids calculator errors and shows the exponent's role directly.

**Check 2 — finite-size window.** A simulation box has L = 100 lattice spacings, ξ_0 = 1 spacing. Rounding sets in when ξ ≈ L: |t|^(−0.63) = 100, so |t| = 100^(−1/0.63) = 10^(−2/0.63) = 10^(−3.17) = 6.7 × 10⁻⁴. Inside |t| below about 7 × 10⁻⁴ the simulation cannot show true divergence. Doubling L to 200 narrows the window by factor 2^(1/0.63) ≈ 3.0. Bigger boxes buy sharper transitions, at steep computational cost — the daily trade-off of critical-phenomena simulation.

**Check 3 — susceptibility amplification.** χ proportional to |t|^(−γ), γ = 1.237. Going from |t| = 0.01 to |t| = 0.0001 multiplies χ by (100)^1.237 = 10^2.474 = 298. Response grows roughly three-hundredfold for a hundredfold approach to T_c. Mean-field γ = 1 would predict only a hundredfold. The difference between exponents is not pedantry; it is a factor of three in a measurable response.

Practical corollaries: near-critical fluids are excellent solvents whose density, hence solvent power, is tunable with small pressure changes (supercritical CO2 extraction of caffeine uses exactly this); near-critical magnets make sensitive temperature and field sensors; and any process operating near a critical point must budget for slow equilibration and large fluctuations, or control loops will chase noise. Divergence is a design parameter, not only a curiosity.

## Calculation exercises

1. With ξ_0 = 0.3 nm and ν = 0.63, compute ξ at |t| = 0.1, 0.01, and 0.001. Confirm each decade multiplies ξ by about 4.3.
2. How close to T_c, in |t|, must a fluid with ξ_0 = 0.3 nm and ν = 0.63 be for ξ to reach 500 nm (visible-light scale)? For CO2 with T_c = 304.1 K, what temperature interval does that mean?
3. A thin film is 20 nm thick. Using ξ_0 = 0.3 nm, ν = 0.63, estimate the |t| below which finite thickness rounds the transition.
4. Susceptibility scales as |t|^(−1.237). By what factor does χ grow when |t| shrinks from 0.02 to 0.002? Compare with the mean-field prediction γ = 1.
5. Heat capacity scales as |t|^(−0.11). By what factor does it grow over the same interval as exercise 4? Why is α hard to measure?
6. Estimate the number of molecules in a correlated patch of diameter ξ = 23 nm, taking molecular spacing 0.3 nm. (Volume ratio is enough.)
7. In a 2D Ising system ν = 1 and ξ_0 = 1 spacing. At |t| = 0.001, what is ξ in spacings? Compare with the 3D value at the same |t| (ξ_0 = 1 spacing, ν = 0.63). Which system has longer-range correlations at equal |t|, and why is that plausible?
8. A sensor exploits diverging susceptibility near T_c = 300 K. Temperature control holds |t| = 0.001 on a good day and drifts to |t| = 0.003 on a bad day. By what factor does χ change between the two (γ = 1.237)?

## Essay prompts

1. Explain critical opalescence to a shopkeeper: why does a clear fluid turn milky near its critical point without boiling? What is scattering the light?
2. "Fluctuations are just noise; good engineering averages them out." Attack or defend near a critical point, using ξ, response divergence, and slowing down. When is averaging legitimate?
3. Why does a finite sample never show a truly sharp continuous transition or truly diverging ξ? What does that imply for nanoparticles, and how do simulators turn the limitation into a measurement tool?

## Solutions

1. ξ = 0.3 × |t|^(−0.63) nm. |t| = 0.1: 0.3 × 4.27 = 1.28 nm. 0.01: 0.3 × 18.2 = 5.5 nm. 0.001: 0.3 × 77.6 = 23 nm. Ratios: 5.5/1.28 = 4.3 and 23/5.5 = 4.2, matching 10^0.63 = 4.27.
2. Need |t|^(−0.63) = 500/0.3 = 1667. Take logs: −0.63 log10|t| = log10 1667 = 3.22, so log10|t| = −5.11, |t| = 7.7 × 10⁻⁶. Temperature interval: 7.7 × 10⁻⁶ × 304.1 K = 0.0023 K. Millikelvin control for ξ to reach a full wavelength; opalescence starts earlier, at smaller ξ.
3. Set ξ = 20 nm: |t|^(−0.63) = 20/0.3 = 66.7, log10|t| = −log10(66.7)/0.63 = −1.824/0.63 = −2.90, |t| ≈ 0.0013. Within about 0.13% of T_c the film thickness, not bulk physics, controls behaviour.
4. Factor = (0.02/0.002)^1.237 = 10^1.237 = 17.3. Mean-field: 10^1 = 10. Real response grows 73% more over this decade.
5. Factor = 10^0.11 = 1.29. Heat capacity grows only 29% over a decade in |t|, on top of a large smooth background from ordinary thermal motion. Extracting α means measuring a small singular part accurately — hence the difficulty.
6. (23/0.3)³ = (76.7)³ ≈ 4.5 × 10⁵ molecules. Nearly half a million molecules fluctuating together at |t| = 0.001.
7. 2D: ξ = 0.001^(−1) = 1000 spacings. 3D: 0.001^(−0.63) = 77.6 spacings. The 2D system correlates much farther at the same |t|; lower dimension means fewer neighbours holding order in check and stronger fluctuations, consistent with mean-field failing worse in 2D and entirely in 1D.
8. χ ratio = (0.003/0.001)^1.237 = 3^1.237 = 3.89. Sensitivity changes by about a factor of four with that temperature drift. Near-critical sensors are powerful and temperamental for the same reason.

## Summary

At a continuous transition the correlation length ξ = ξ_0 |t|^(−ν) diverges, so fluctuations span macroscopic patches, response functions such as susceptibility and compressibility diverge, equilibration slows, and fluids turn opalescent. Divergence is a power law: each decade closer to T_c multiplies ξ by 10^ν, about 4.3 in 3D. Finite size caps ξ at the sample size and rounds the transition over a window set by (ξ_0/L)^(1/ν). Large ξ is also why mean-field theory fails near T_c. You can now estimate ξ, patch sizes, finite-size windows, and response amplification. Forward: Topic 6 organises all these power laws into the critical exponents and the scaling relations connecting them.
