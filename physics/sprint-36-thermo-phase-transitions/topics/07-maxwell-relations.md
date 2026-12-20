# Topic 7 — Maxwell Relations: Free Information from Mixed Derivatives

Some quantities are easy to measure: pressure, volume, temperature, heat capacity, thermal expansion. Others are hard: how entropy changes when you squeeze a liquid at constant temperature, or how internal energy depends on volume. Thermodynamics contains a set of exact relations that trade hard derivatives for easy ones, obtained by a piece of pure mathematics — mixed second derivatives of a smooth function are equal regardless of order. These are the **Maxwell relations**. They look like formalism, but they are measurement-saving machinery: every thermodynamic table and equation of state in engineering rests on them. This topic introduces the four relations, the sign discipline that makes them usable, and the standard applications: entropy change with volume, internal energy's volume dependence, and the heat-capacity difference Cp − Cv.

The setup uses the four potentials and their natural variables. Internal energy U(S, V): dU = T dS − p dV, so T = (∂U/∂S)_V and −p = (∂U/∂V)_S. Enthalpy H(S, p): dH = T dS + V dp. Helmholtz F(T, V): dF = −S dT − p dV. Gibbs G(T, p): dG = −S dT + V dp. (Composition fixed throughout; μ terms return when needed.) Each differential has the form d(potential) = A dx + B dy, with A and B first derivatives. Equality of mixed second derivatives, ∂²/(∂x∂y) = ∂²/(∂y∂x), then gives ∂A/∂y = ∂B/∂x with variables held appropriately. That is the entire derivation. The art is bookkeeping signs and held variables, which is why the thermodynamic square (a mnemonic diagram) exists; here we derive each relation once, carefully, and then use them.

From F(T, V), dF = −S dT − p dV: S = −(∂F/∂T)_V, p = −(∂F/∂V)_T. Mixed derivatives: ∂/∂V of (∂F/∂T) equals ∂/∂T of (∂F/∂V), so −(∂S/∂V)_T = −(∂p/∂T)_V, giving

(∂S/∂V)_T = (∂p/∂T)_V.

Entropy's volume dependence at fixed T equals pressure's temperature dependence at fixed V — measurable with a pressure gauge and thermometer. For ideal gas, (∂p/∂T)_V = nR/V, so (∂S/∂V)_T = nR/V, integrating to ΔS = nR ln(V₂/V₁): the isothermal entropy change used since the second-law sprint, now derived rather than asserted.

From G(T, p), dG = −S dT + V dp: −(∂S/∂p)_T = (∂V/∂T)_p, so

(∂S/∂p)_T = −(∂V/∂T)_p.

Compressing a material isothermally changes its entropy by minus its thermal expansion response. For ideal gas, (∂V/∂T)_p = nR/p, so (∂S/∂p)_T = −nR/p, integrating to ΔS = −nR ln(p₂/p₁), the familiar pressure dependence. For a liquid with small expansion coefficient, isothermal compression barely changes entropy — which is why pumping liquid in a power plant is nearly isentropic and cheap, while compressing gas is neither.

The other two relations, from U and H, are (∂T/∂V)_S = −(∂p/∂S)_V and (∂T/∂p)_S = (∂V/∂S)_p. They govern adiabatic (isentropic) temperature changes: how much a gas cools on reversible adiabatic expansion, or a solid warms under adiabatic compression (the thermoelastic effect, used in stress measurement by infrared camera). They are used less at this level but complete the set; all four are the same theorem in four coordinate systems.

Applications compound quickly. Internal energy's volume dependence: from dU = T dS − p dV, divide by dV at constant T: (∂U/∂V)_T = T(∂S/∂V)_T − p = T(∂p/∂T)_V − p, using the first Maxwell relation. This is the **thermodynamic equation of state**. For ideal gas, T × nR/V − p = p − p = 0: U depends on T only, proved from the equation of state plus second law, not assumed. For a van der Waals gas, it gives (∂U/∂V)_T = a n²/V², the attraction term: expanding against molecular attraction raises U. Joule's free-expansion experiments measured exactly this derivative and found it near zero for dilute gases.

Similarly Cp − Cv: general result Cp − Cv = −T(∂p/∂T)_V²/(∂p/∂V)_T, which for ideal gas reduces to nR. The derivation uses Maxwell relations and chain rules; the message is that heat capacities, expansion, and compressibility are not independent material properties. Measure an equation of state p(V, T) and one heat capacity, and thermodynamics fills in the rest. That is how steam tables are built from limited data, and why a claimed material violating these relations is certainly wrong, no experiment needed.

Sign discipline deserves a paragraph because it is where students bleed points. Write the differential first. Identify A, B and their signs from the potential, not from memory. Cross-differentiate keeping the sign attached to each coefficient. Check the result against ideal gas, where you know the answer. That four-step habit — differential, coefficients, cross-derivative, ideal-gas check — makes Maxwell relations reliable instead of memorised roulette.

> **Misconception:** "Maxwell relations are mathematical trivia with no physical content." They encode that entropy is a state function with consistent derivatives — physical content from the second law — and they convert unmeasurable entropy derivatives into measurable p–V–T derivatives. Without them, entropy changes for real substances could not be tabulated from laboratory data. Trivia does not build steam tables.

> **Misconception:** "Any two partial derivatives can be equated by symmetry." Only mixed second derivatives of the same potential, with held variables matching that potential's natural variables. (∂S/∂V)_T = (∂p/∂T)_V holds; swapping held variables carelessly, such as writing (∂S/∂V)_p, gives a different quantity with no such simple partner. The subscript is part of the symbol, not decoration.

## Worked checks

**Check 1 — entropy of isothermal expansion, derived.** Ideal gas, 1 mol, 300 K, V doubles. (∂S/∂V)_T = (∂p/∂T)_V = R/V. Integrate V to 2V: ΔS = R ln 2 = 5.76 J/K. Matches every earlier use. The Maxwell route shows this is not a special ideal-gas trick but a consequence of p = RT/V plus the second law.

**Check 2 — liquid entropy under pressure.** Water at 25 °C: volume expansion coefficient α = (1/V)(∂V/∂T)_p ≈ 2.6 × 10⁻⁴ /K. For 1 mol, V = 18 × 10⁻⁶ m³, so (∂V/∂T)_p = 4.7 × 10⁻⁹ m³/K, and (∂S/∂p)_T = −4.7 × 10⁻⁹ J/(K·Pa) per mole (units: m³/K = J/(Pa·K), consistent). Compressing by 100 atm ≈ 1.0 × 10⁷ Pa changes S by about −0.047 J/(mol·K), negligible beside typical molar entropies near 70 J/(mol·K). Liquid pumping is nearly isentropic, quantified.

**Check 3 — U of van der Waals gas.** p = nRT/(V − nb) − a n²/V². (∂p/∂T)_V = nR/(V − nb). Then (∂U/∂V)_T = T nR/(V − nb) − p = a n²/V². Positive: isothermal expansion raises U because molecules separate against attraction, so extra heat must be absorbed beyond work done. In free expansion (ΔU = 0), temperature must fall to compensate — Joule cooling, real for dense gases, absent for ideal gas where a = 0. Limiting case checks out.

**Check 4 — Cp − Cv for ideal gas.** (∂p/∂T)_V = nR/V; (∂p/∂V)_T = −nRT/V². Cp − Cv = −T(nR/V)²/(−nRT/V²) = nR. For 1 mol, 8.314 J/K, matching Mayer's relation from the first-law sprint. For a liquid, (∂p/∂V)_T is huge in magnitude (nearly incompressible), so Cp − Cv is small: water's Cp exceeds Cv by only about 1%. Solids and liquids barely distinguish the two heat capacities; gases do.

## Calculation exercises

1. Derive (∂S/∂p)_T = −(∂V/∂T)_p from dG = −S dT + V dp, showing each step. Then verify it for 1 mol of ideal gas at 300 K and 1 atm by computing both sides numerically.
2. Using (∂S/∂V)_T = (∂p/∂T)_V, find ΔS for 2 mol of ideal gas expanding isothermally from 5 L to 20 L. Compare with nR ln(V₂/V₁).
3. A gas obeys p = nRT/V with n = 1 mol. Compute (∂U/∂V)_T from T(∂p/∂T)_V − p and state the conclusion in words. Then repeat for p = nRT/(V − nb) (no attraction term) and interpret.
4. Water's α at 25 °C is 2.6 × 10⁻⁴ /K. For 1 kg of water (V = 1.0 × 10⁻³ m³), estimate ΔS on isothermal compression by 50 atm using (∂S/∂p)_T = −(∂V/∂T)_p. Compare with ΔS for heating 1 kg of water by 1 K (about 14 J/K).
5. Using Cp − Cv = −T(∂p/∂T)_V²/(∂p/∂V)_T, show the result is positive for any stable substance. Which sign must (∂p/∂V)_T have for mechanical stability, and why?
6. From dH = T dS + V dp, derive the Maxwell relation (∂T/∂p)_S = (∂V/∂S)_p. State in words what (∂T/∂p)_S describes and give one application.
7. A material has (∂p/∂T)_V = 2.0 × 10⁵ Pa/K at constant volume (typical liquid in a rigid container). Estimate (∂S/∂V)_T in J/(K·m³), and the entropy change if it expands isothermally by 1.0 × 10⁻⁶ m³ (1 cm³). Comment on heating a sealed liquid-filled vessel.
8. Show that for an ideal gas the two entropy derivatives are consistent: starting from S(T, V) with (∂S/∂V)_T = nR/V, and S(T, p) with (∂S/∂p)_T = −nR/p, verify both give ΔS = nR ln 2 for isothermal doubling of volume (halving of pressure).

## Essay prompts

1. Explain why Maxwell relations are physical, not merely mathematical: what law guarantees the potentials exist as state functions, and what measurement problem do the relations solve?
2. A colleague claims a new liquid with large thermal expansion but zero entropy change on isothermal compression. Refute or qualify using a Maxwell relation, stating conditions.
3. Trace how, given only p(V, T) data and Cv(T) for a gas, thermodynamics in principle determines S, U, F, and G up to constants. Which relations do the work?

## Solutions

1. G(T, p): (∂G/∂T)_p = −S, (∂G/∂p)_T = V. Mixed derivatives equal: ∂/∂p(−S) at constant T equals ∂/∂T(V) at constant p, so (∂S/∂p)_T = −(∂V/∂T)_p. Ideal gas 1 mol, 300 K, 1 atm: V = 0.0246 m³. Left: −R/p = −8.314/101,325 = −8.21 × 10⁻⁵ J/(K·Pa). Right: −(∂V/∂T)_p = −R/p, same value. Verified.
2. (∂S/∂V)_T = nR/V = 2R/V. Integrate 5 L to 20 L: ΔS = 2R ln 4 = 23.0 J/K. Same as nR ln(V₂/V₁) = 2 × 8.314 × 1.386 = 23.0 J/K.
3. Ideal gas: T(nR/V) − p = p − p = 0; U depends on T only. With excluded volume only: (∂p/∂T)_V = nR/(V − nb), so (∂U/∂V)_T = TnR/(V − nb) − nRT/(V − nb) = 0. Finite molecular size alone does not make U volume-dependent; attraction does. A clean separation of the two van der Waals corrections.
4. (∂V/∂T)_p = αV = 2.6 × 10⁻⁴ × 1.0 × 10⁻³ = 2.6 × 10⁻⁷ m³/K. ΔS ≈ −2.6 × 10⁻⁷ × 50 × 101,325 = −1.32 J/K. Small beside 14 J/K for 1 K heating. Isothermal compression of liquid barely touches entropy.
5. Numerator: −T times a square is negative (T > 0). For Cp − Cv > 0, denominator (∂p/∂V)_T must be negative: pressure falls as volume rises at fixed T. Otherwise a small expansion would raise pressure and drive runaway expansion — mechanical instability. Stability and Cp > Cv are the same requirement in different dress.
6. H(S, p): (∂H/∂S)_p = T, (∂H/∂p)_S = V. Cross-differentiate: (∂T/∂p)_S = (∂V/∂S)_p. (∂T/∂p)_S is temperature change on reversible adiabatic compression — Joule–Thomson-type and thermoelastic effects; used in gas liquefaction analysis and stress thermography.
7. (∂S/∂V)_T = 2.0 × 10⁵ J/(K·m³). ΔS = 2.0 × 10⁵ × 1.0 × 10⁻⁶ = 0.20 J/K for 1 cm³ expansion. The large (∂p/∂T)_V is the warning: heating liquid in a rigid sealed vessel raises pressure by about 2 atm per kelvin for typical liquids, which bursts containers. Expansion space or relief valves are not optional.
8. Volume route: ΔS = ∫(nR/V)dV from V to 2V = nR ln 2. Pressure route: p halves, ΔS = ∫(−nR/p)dp from p to p/2 = −nR ln(1/2) = nR ln 2. Identical, as state-function consistency requires.

## Summary

Maxwell relations come from equality of mixed second derivatives of the potentials U, H, F, G. The working pair is (∂S/∂V)_T = (∂p/∂T)_V and (∂S/∂p)_T = −(∂V/∂T)_p, trading entropy derivatives for measurable p–V–T derivatives. Consequences include the thermodynamic equation of state (∂U/∂V)_T = T(∂p/∂T)_V − p, proof that ideal-gas U depends only on T, and Cp − Cv from equation-of-state data. Sign discipline — differential, coefficients, cross-derivative, ideal-gas check — makes them safe to use. You can now derive all four relations and apply them to entropy, internal energy, and heat-capacity questions. Forward: Topic 8 assembles potentials into equilibrium and stability criteria (node thermo-phase-transitions); real-substance tables in engineering are built on exactly this machinery.
