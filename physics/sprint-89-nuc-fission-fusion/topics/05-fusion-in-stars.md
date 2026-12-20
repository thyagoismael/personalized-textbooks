# Topic 5 — Fusion in Stars

The Sun shines because its core fuses hydrogen into helium, converting a small fraction of mass into energy at a rate of 3.83 × 10^{26} W. Yet the solar core temperature, about 15.7 million kelvin, corresponds to a thermal energy kT of only about 1.35 keV, while two protons must overcome a Coulomb repulsion whose barrier is hundreds of keV high. Fusion in stars works because quantum tunnelling lets a tiny fraction of collisions succeed, because gravity confines an enormous number of protons for billions of years, and because the slowest step of the chain is so slow that the Sun burns its fuel over roughly ten billion years rather than exploding. Understanding stellar fusion is understanding how patience substitutes for temperature.

## The proton–proton chain

In stars of roughly solar mass and below, the dominant energy source is the proton–proton chain. Its first and rate-limiting step is

$$ p + p → ^{2}H + e^{+} + ν_{e} $$

Two protons fuse to a deuteron, but a deuteron contains a neutron, so one proton must convert via the weak interaction, emitting a positron and an electron neutrino. This weak step is extraordinarily improbable: a given proton in the solar core waits on average about 10^{10} years before fusing. That slowness is the Sun's thermostat and its longevity guarantee. The positron annihilates with an electron, adding 1.022 MeV of gamma energy. Subsequent steps are fast:

$$ ^{2}H + p → ^{3}He + γ $$

$$ ^{3}He + ^{3}He → ^{4}He + 2p $$

Running the first two steps twice and the third once gives the net reaction:

$$ 4p → ^{4}He + 2e^{+} + 2ν_{e} + energy $$

The total energy release, including positron annihilation, is 26.7 MeV per helium nucleus formed; neutrinos carry away about 0.6 MeV, roughly 2 percent, escaping the Sun unimpeded. The remaining 26.1 MeV heats the core and eventually leaves as sunlight. Note that the net reaction is exactly the binding-energy argument of Topic 1 run at the light end: four protons (B/A = 0) become helium-4 (B/A ≈ 7.07 MeV), and the difference, less the cost of converting two protons to neutrons, is released.

## The Coulomb barrier and the Gamow window

Two protons approaching each other feel Coulomb repulsion U(r) = e^{2}/(4πε_{0}r). At a separation of a few femtometres, where the strong force can bind them, this barrier is of order 0.5 MeV — nearly four hundred times the core thermal energy kT ≈ 1.35 keV. Classically, fusion would never happen. Quantum mechanically, protons tunnel through the barrier with a probability that rises steeply with energy, while the Maxwell–Boltzmann distribution supplies exponentially fewer protons at high energy. The product of a rising tunnelling factor and a falling thermal tail peaks in a narrow band called the Gamow window, for solar protons around 6 keV — several times kT, far below the barrier top. Almost all solar fusion occurs in this window, by protons in the tail of the distribution tunnelling through a barrier they could never climb.

The same physics governs every fusion reaction: cross sections are written as a slowly varying nuclear factor times the tunnelling penetration factor exp(−2πη), where η is the Sommerfeld parameter, growing with the product of charges and falling with relative speed. Reactions between higher-charge nuclei face higher barriers and need higher temperatures. This is why stars burn hydrogen first, helium later at around 10^{8} K, and carbon later still, each stage requiring a hotter, denser core as gravitational contraction squeezes the ash of the previous stage.

## The CNO cycle and massive stars

Above roughly 1.3 solar masses, core temperatures exceed about 17 million kelvin and the carbon–nitrogen–oxygen cycle takes over. Carbon, nitrogen, and oxygen nuclei act as catalysts: protons are captured stepwise onto ^{12}C, beta decays rearrange protons to neutrons, and eventually an alpha particle is ejected, regenerating ^{12}C. The net reaction is identical — four protons to helium-4 plus positrons and neutrinos, 26.7 MeV — but the rate depends much more steeply on temperature, roughly as T^{17} against T^{4} for the proton–proton chain, because the catalyst nuclei carry higher charge and higher barriers. The steep dependence concentrates energy generation in a small core region, driving convection there, and makes massive stars luminous and short-lived: a star of 15 solar masses exhausts its hydrogen in roughly ten million years.

## Hydrostatic equilibrium and the solar thermostat

A star is a self-gravitating fusion reactor held up by pressure. Hydrostatic equilibrium balances gravity against the pressure gradient; energy generated in the core diffuses outward, taking of order 10^{5} years for photons to random-walk from core to surface, though neutrinos escape in seconds and report core conditions directly. The equilibrium is self-regulating: if fusion ran slightly too fast, the core would heat and expand, cooling and slowing the reactions; if too slow, contraction would heat it. This negative feedback, operating through gravity and the ideal-gas-like core, keeps the Sun stable over billions of years. It fails when the core becomes degenerate — pressure independent of temperature — as in the helium flash of low-mass stars, where heating does not cause expansion and fusion briefly runs away until degeneracy lifts.

Solar neutrinos confirmed this picture quantitatively. Detectors counting neutrinos from the proton–proton chain and its branches initially found only about a third of the predicted electron-neutrino flux, a discrepancy resolved when neutrino oscillation — flavour change en route — was established. The measured total flux now matches solar models, verifying that the core really is fusing hydrogen at the rate sunlight implies. The Sun converts about 6 × 10^{11} kg of hydrogen to helium per second, of which L/c^{2} ≈ 4.3 × 10^{9} kg per second leaves as energy.

## Later burning stages and the iron endpoint

Later stages burn helium (triple-alpha, near 10^{8} K), then carbon, neon, oxygen, and silicon in massive stars, building iron-peak nuclei where fusion stops paying. An iron core collapses, and the ensuing supernova builds heavier elements by neutron capture.

> **Misconception:** The Sun is hot enough to fuse hydrogen because its core is at 15 million degrees, and a terrestrial reactor merely needs to match that temperature. In fact the solar core is a remarkably poor fusion reactor by terrestrial standards: its power density is only about 276 W per cubic metre at the centre — less than a compost heap per unit volume — sustained by sheer size and gravitational confinement over billions of years. Earthbound fusion, lacking stellar mass and time, must run far hotter, around 150 million kelvin, and use the much faster deuterium–tritium reaction.

## Worked examples

**Example 1 — Solar reaction rate.** The Sun radiates 3.83 × 10^{26} W, with 26.1 MeV retained per helium nucleus formed. Find the number of net reactions per second and the hydrogen consumption rate. Energy per reaction: 26.1 × 10^{6} × 1.602 × 10^{-19} ≈ 4.18 × 10^{-12} J. Rate = 3.83 × 10^{26}/4.18 × 10^{-12} ≈ 9.2 × 10^{37} reactions per second. Each consumes 4 protons of mass 1.67 × 10^{-27} kg, so hydrogen use ≈ 9.2 × 10^{37} × 4 × 1.67 × 10^{-27} ≈ 6.1 × 10^{11} kg/s. Over 10^{10} years this is about 1.9 × 10^{29} kg, roughly a tenth of the solar mass — consistent with only the core being hot enough to burn.

**Example 2 — Thermal energy versus barrier.** Compute kT in keV at the solar core temperature 1.57 × 10^{7} K, and compare with a Coulomb barrier estimate at r = 3 fm. kT = 1.381 × 10^{-23} × 1.57 × 10^{7} = 2.17 × 10^{-16} J = 1350 eV ≈ 1.35 keV. Barrier: e^{2}/(4πε_{0}r) = 1.44 MeV·fm/3 fm ≈ 0.48 MeV. The barrier is about 350 times kT; fusion proceeds only by tunnelling from the Gamow window near 6 keV.

**Example 3 — Why massive stars die young.** A star's main-sequence lifetime scales roughly as mass divided by luminosity, with luminosity scaling near L ∝ M^{3.5}. Compare lifetimes for 1 and 10 solar masses, taking the Sun's as 10^{10} years. Lifetime ratio = (10/10^{3.5})/(1/1) = 10/3162 ≈ 0.00316. The massive star lives about 3 × 10^{7} years despite having ten times the fuel, because its CNO-driven luminosity is over three thousand times greater.

## Exercises

1. Verify the net proton–proton chain energy: masses are p = 1.007276 u, ^{4}He nucleus = 4.001506 u, electron = 0.000549 u, with 1 u = 931.5 MeV/c^{2}. Account for positron annihilation carefully and show the total is about 26.7 MeV.
2. The solar core power density peaks near 276 W/m^{3}. A human body produces about 100 W in 0.07 m^{3}. Compare power densities and explain how the Sun nevertheless reaches 3.83 × 10^{26} W.
3. Neutrinos carry about 2 percent of fusion energy directly out of the Sun. What power do they carry, and why do they arrive at Earth essentially unattenuated while photons from the core take about 10^{5} years to escape?
4. The CNO rate scales as T^{17} and the proton–proton rate as T^{4}. If core temperature rises 10 percent, by what factor does each rate increase? Connect this to stellar stability and structure.
5. Triple-alpha burning requires about 10^{8} K, far above hydrogen burning. Explain using charge products in the tunnelling factor why helium fusion needs a hotter core.
6. Estimate the Sun's mass loss rate from radiation alone, L/c^{2}, and the total mass radiated over 10^{10} years as a fraction of the solar mass (2.0 × 10^{30} kg).

### Solutions

1. Four protons: 4.029104 u. Products: helium nucleus 4.001506 u plus two positrons 0.001098 u, total 4.002604 u. Difference 0.026500 u × 931.5 ≈ 24.7 MeV. The two positrons annihilate with two ambient electrons, adding 2 × 1.022 ≈ 2.0 MeV, for about 26.7 MeV total, of which neutrinos remove roughly 0.6 MeV.
2. Human power density ≈ 100/0.07 ≈ 1400 W/m^{3}, about five times the solar core peak. The Sun wins by volume: its core contains of order 10^{25} m^{3} of fusing material confined by gravity for billions of years. Terrestrial reactors must instead achieve enormous power density in cubic metres.
3. Neutrino power ≈ 0.02 × 3.83 × 10^{26} ≈ 7.7 × 10^{24} W. Neutrinos interact only weakly, so their mean free path exceeds the solar radius; photons scatter constantly on electrons and ions, random-walking outward over about 10^{5} years and degrading from gamma rays to visible light.
4. Proton–proton: 1.1^{4} ≈ 1.46. CNO: 1.1^{17} ≈ 5.05. The steep CNO dependence concentrates burning centrally, drives core convection in massive stars, and makes their output extremely temperature-sensitive, though hydrostatic expansion still stabilises them.
5. The tunnelling exponent grows with the charge product Z_{1}Z_{2}: 1 for p–p, 4 for alpha–alpha, and effectively higher through the ^{8}Be step. A much higher temperature is needed to push enough collisions into a Gamow window where tunnelling succeeds.
6. L/c^{2} = 3.83 × 10^{26}/9 × 10^{16} ≈ 4.3 × 10^{9} kg/s. Over 10^{10} years (3.16 × 10^{17} s) this is about 1.35 × 10^{27} kg, roughly 0.07 percent of the solar mass. The Sun shines by converting a truly tiny fraction of itself.

## Essay prompts

1. The proton–proton chain's first step requires the weak interaction and takes billions of years per proton. Explain why this bottleneck is essential to the Sun's stability and lifetime, and what a star would be like if protons fused by the strong force alone.
2. Compare fusion in the Sun with fusion in a terrestrial reactor: reaction chosen, temperature, density, confinement, and power density. Why does each regime force its particular choices?
