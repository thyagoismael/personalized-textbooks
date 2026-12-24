# Topic 4 — Short-Circuit Current

Short-circuit current I_sc is the current a cell delivers with its terminals held at zero voltage — the maximum current it can produce under given illumination, and the parameter most directly tied to optics and collection. Its density J_sc was built from quantum efficiency in Topic 2: J_sc = q∫EQE(λ)Φ(λ)dλ over the spectrum. For silicon under AM1.5G the photon budget allows about 43.5 mA/cm²; production cells deliver 40–42.5 mA/cm² depending on architecture; laboratory record cells approach 42.7 mA/cm². Every milliamp per square centimetre is worth, at typical voltage and fill factor, about 0.55–0.60 percentage points of efficiency: Δefficiency ≈ ΔJ_sc × V_oc × FF / 100 mW/cm², so 1 mA/cm² × 0.70 V × 0.83 ≈ 0.58 mW/cm². Current gains are therefore fought for in tenths of a milliamp.

I_sc scales almost linearly with irradiance. Halve the light and the generation rate halves, the collected current halves, while voltage falls only logarithmically (Topic 5). This linearity makes a cell a good irradiance sensor — reference cells exploit it — and makes current the right quantity for estimating plane-of-array irradiance from a module's operating point. It also means string current in an array is set by the least-illuminated cell in series, the root of mismatch losses in PV-005. Spectral changes break exact linearity with broadband irradiance: at fixed W/m², red-rich light gives silicon slightly more current per watt than blue-rich light, because responsivity rises with wavelength until the band edge. The deviation is a few percent between morning and noon spectra, as noted in PV-001.

Temperature raises I_sc slightly. The band gap shrinks about 0.28 meV/K, the absorption edge moves to longer wavelength, and a few more infrared photons are absorbed. The relative temperature coefficient of I_sc for crystalline silicon is about +0.04% per kelvin: a cell at 60 °C has I_sc about 1.4% higher than at 25 °C under the same irradiance. This small gain is overwhelmed by the voltage loss with temperature, so power still falls; but in diagnostics, an I_sc that fails to rise with temperature, or falls, signals measurement error or degradation. For other technologies coefficients differ in magnitude and occasionally sign, depending on gap shift and collection, and datasheets state the value (PV-004).

Cell area converts density to current, and format choices ripple through system design. A 182 mm square cell (331 cm²) at J_sc = 41 mA/cm² gives I_sc = 13.6 A. A 210 mm cell (441 cm²) gives 18.1 A. Half-cut cells split these currents in the module, reducing resistive loss, which scales as I²R: halving current quarters the loss in a given resistance. Module I_sc values around 13–14 A for 182 mm formats and 18 A for 210 mm formats set cable, connector, fuse and inverter input-current ratings downstream. Current is thus both a physics result and a system-design constraint, and the industry's move to larger wafers traded lower cost per watt against higher currents that every other component must carry.

Measuring I_sc correctly is less trivial than shorting the terminals. The short must be a true zero-voltage condition: lead and contact resistance drops voltage and moves the operating point up the I–V curve, under-reading current, an error growing with cell current. Four-wire (Kelvin) sensing separates current leads from voltage sensing. In production flash testers, a brief light pulse of known irradiance and spectrum illuminates the cell while electronics sweep the I–V curve in milliseconds, before the cell heats; reference cells calibrate the flash. Field measurement of module I_sc requires care with irradiance measurement in the same plane, temperature correction, and safety: a module shorted in full Sun carries its rated current continuously, and disconnecting a current-carrying DC connector under load can arc — measurement procedures in PV-004 treat this at awareness level, with qualified-person requirements for installed systems.

Losses that reduce J_sc below the photon budget form a checklist: front reflection (1–3%), grid shading (2–5%, reduced by finer fingers and multi-busbar or shingled designs), parasitic absorption in coatings and doped layers (notably free-carrier absorption in transparent conductors for heterojunction cells), incomplete infrared absorption (transmission through the wafer), and collection loss from recombination (Topic 3). A current-loss analysis assigns each missing milliamp to a mechanism using reflectance and EQE spectra; the sum must reconcile with measured J_sc. When it does not, the spectrum or area used in the calculation is usually wrong — cell area definitions (full square versus pseudo-square with cut corners) alone shift J_sc by about a percent.

Current also sets the scale of every resistive loss downstream. Doubling cell area doubles current at equal J_sc, quadrupling I²R loss in unchanged metallisation, which is why format growth forced half-cutting, multi-busbar wires and larger connectors rather than merely larger wafers. At module level, I_sc determines fuse ratings and inverter input-current limits; at string level it determines cable sizing. A cell technology with slightly lower J_sc but much higher voltage can therefore win at system level through lower resistive and balance-of-system costs, even at equal efficiency. Current density is a cell figure of merit, but current itself is a system cost driver, and the two must not be confused when comparing technologies.

Short-circuit current is also the safest first field measurement on a small isolated module and the most informative: compared with irradiance, it tests optics and collection together. A module whose I_sc matches expectation while power disappoints has a voltage or fill-factor problem; a module whose I_sc is low has soiling, shading, optical degradation or collection loss. That branching logic, applied with temperature and irradiance correction, structures fault diagnosis from cell to string. Current is where the photon budget becomes an electrical measurement, and every later topic in this course spends it, limits it, or protects against it.

> **Misconception:** Short-circuit current is a fault current that damages the cell, like shorting a battery. A solar cell is a current-limited source; I_sc is its normal maximum current, only slightly above its operating current, and cells operate near it by design.

## Worked examples

1. **Current from density.** J_sc = 40.5 mA/cm², area 331 cm²: I_sc = 0.0405 × 331 = 13.4 A.
2. **Irradiance scaling.** I_sc = 13.4 A at 1000 W/m². At 620 W/m², same spectrum and temperature: I_sc ≈ 13.4 × 0.620 = 8.3 A.
3. **Efficiency value of current.** J_sc rises 0.8 mA/cm² at V_oc = 0.69 V, FF = 0.82: ΔP = 0.8 × 0.69 × 0.82 = 0.45 mW/cm², i.e. +0.45 efficiency points at 100 mW/cm².

## Exercises

1. J_sc = 41.8 mA/cm² on a 210 mm × 210 mm cell. Find I_sc. The cell is half-cut; find each half's I_sc.
2. A module I_sc is 13.9 A at 1000 W/m², 25 °C. Estimate I_sc at 450 W/m² and 55 °C cell temperature (coefficient +0.04%/K).
3. Photon budget 43.5 mA/cm²; losses: reflection 1.0, grid shading 1.4, parasitic 0.5, infrared transmission 0.6, collection 0.4 mA/cm². Find predicted J_sc.
4. Resistive loss in a ribbon of resistance 5 mΩ carrying 13.6 A, then carrying half that current. Compare.
5. J_sc = 40 mA/cm², V_oc = 0.68 V, FF = 0.81. Find efficiency. Repeat with J_sc = 42 mA/cm².
6. A reference cell gives I_sc = 120 mA at 1000 W/m². In the field it gives 87 mA at cell temperature 40 °C. Estimate irradiance, correcting temperature at +0.04%/K relative to 25 °C.

## Solutions

1. Area = 441 cm². I_sc = 0.0418 × 441 = 18.4 A. Half-cut: 9.2 A each.
2. Irradiance scaling: 13.9 × 0.45 = 6.26 A. Temperature factor: 1 + 0.0004 × 30 = 1.012. I_sc ≈ 6.33 A.
3. Total loss = 3.9 mA/cm². J_sc = 43.5 − 3.9 = 39.6 mA/cm².
4. P = I²R = 13.6² × 0.005 = 0.92 W. At 6.8 A: 6.8² × 0.005 = 0.23 W, one quarter.
5. P_max density = 40 × 0.68 × 0.81 = 22.0 mW/cm², efficiency 22.0%. At 42 mA/cm²: 23.1 mW/cm², 23.1%.
6. Temperature factor 1 + 0.0004 × 15 = 1.006. Corrected current ratio = (87/1.006)/120 = 0.721. Irradiance ≈ 721 W/m².

## Essay prompts

1. Build a current-loss budget from the 43.5 mA/cm² photon limit to a production cell's J_sc, assigning mechanisms and typical magnitudes, and state how each is measured.
2. Why does I_sc scale linearly with irradiance while power does not? Include spectrum, temperature and the voltage behaviour previewed here.
