# Topic 7 — Heat Capacities Cp and Cv, and Gamma

Why does the same heat input raise one gas by 10 K and another by 17 K? Because molecules store energy in different numbers of ways: translation, rotation, vibration. Heat capacity counts the storage modes. This topic defines Cv and Cp properly, derives why they differ by exactly R for an ideal gas, and introduces their ratio γ, which already did heavy lifting in Topic 6.

Convention: Q into the system positive, W done by the system positive, ΔU = Q − W.

## Definitions

**Heat capacity** C of a sample is heat required per kelvin of temperature rise, C = Q/ΔT, in J/K — but only once the process is specified, because Q is path-dependent (Topic 4). The two standard specifications, per mole:

$$C_v = \frac{1}{n}\left(\frac{\partial U}{\partial T}\right)_V, \qquad C_p = \frac{1}{n}\left(\frac{\partial H}{\partial T}\right)_p$$

Cv is defined through U because at constant volume Q_V = ΔU. Cp is defined through enthalpy H = U + pV (Topic 8) because at constant pressure Q_p = ΔH. For an ideal gas these reduce to the working formulas already used: ΔU = nCvΔT for any process (U depends on T only), Q_p = nCpΔT at constant pressure. **Specific heat** is the same idea per kilogram instead of per mole, written c with units J/(kg·K); water's 4186 J/(kg·K) is the famous one. Molar values suit gases and theory; per-kilogram values suit engineering tables. Convert with molar mass and state which you are using.

## Why Cp − Cv = R, and what γ means

Topic 4 derived it: at constant pressure the heater pays for ΔU plus expansion work nRΔT, so per mole per kelvin Cp = Cv + R for an ideal gas. This is **Mayer's relation**. It is exact for ideal gases and a good approximation for real gases at low pressure. The ratio

$$\gamma = \frac{C_p}{C_v} = 1 + \frac{R}{C_v}$$

measures how much extra heat constant-pressure warming needs, relative to constant-volume. Large Cv (many storage modes) pushes γ toward 1; small Cv gives large γ. γ controls adiabatic temperature swings (Topic 6), sound speed, and shock behaviour. Measuring γ is historically how molecular structure was inferred: γ ≈ 1.67 revealed monatomic gases, γ ≈ 1.40 diatomic, lower values polyatomic. A single macroscopic measurement counting microscopic modes — that is statistical mechanics earning its keep, and it connects this sprint to thermo-kinetic-theory.

**Equipartition** supplies the mode counting: each quadratic energy term (½mv_x², ½Iω², ½kx²) contributes (1/2)R to Cv per mole, when the mode is thermally active. Monatomic: 3 translational terms, Cv = (3/2)R, γ = 5/3 ≈ 1.67. Diatomic at room temperature: 3 translation + 2 rotation, vibration frozen, Cv = (5/2)R, γ = 7/5 = 1.40. A nonlinear polyatomic molecule: 3 + 3 rotation, Cv = 3R before vibration, γ = 4/3 ≈ 1.33. Each vibrational mode, when active at high temperature, adds R to Cv (kinetic plus potential terms). Hence Cv grows with temperature as modes unfreeze, and γ falls. Air at 1000 K has Cv noticeably above (5/2)R; engine calculations that ignore this overestimate peak temperatures. Table values at 300 K: helium Cv 12.5, γ 1.67; nitrogen Cv 20.8, γ 1.40; carbon dioxide Cv about 28.5, γ about 1.29; steam Cv about 25.3, γ about 1.33, all J/(mol·K).

Solids follow the same counting: each atom vibrates in 3 directions with kinetic and potential terms, 6 quadratic terms, Cv ≈ 3R ≈ 24.9 J/(mol·K) per mole of atoms — the **Dulong–Petit law**. Copper: molar mass 63.5 g, specific heat 385 J/(kg·K), per mole 0.0635 × 385 ≈ 24.5 J/(mol·K). Close. Liquids are messier; water's molar heat capacity is about 75 J/(mol·K), roughly 9R, reflecting its hydrogen-bond network. That huge value is why water stores heat so well and why coastal climates are mild.

> **Misconception:** "γ is a fudge factor fitted to make adiabatic formulas work." No. γ = Cp/Cv is a measurable ratio of two measurable heat capacities, predicted by mode counting, and the same γ must then fit adiabatic expansion, sound speed, and shock jumps. When one number fits four experiments, it is physics, not a fudge. If your γ from a table disagrees with γ from a sound-speed measurement, something real — temperature dependence, humidity, dissociation — is going on.

## Worked checks

**Check 1.** A gas has Cv = 20.8 J/(mol·K). Then Cp = 29.1, γ = 1.40. Diatomic, like air. If instead Cv = 12.5, γ = 20.8/12.5 = 1.67, monatomic. Reading structure off Cv is a two-second calculation; do it whenever a table gives you heat capacities.

**Check 2.** Heating 1 kg of water by 10 K: Q = 4186 × 10 ≈ 41.9 kJ. Heating 1 kg of air at constant pressure by 10 K: cp for air ≈ 1005 J/(kg·K), Q ≈ 10.1 kJ. Per kilogram water stores about four times the heat. Per mole the contrast is starker: water 75 versus air 29 J/(mol·K). State your basis; mixing per-kg and per-mol values is a standard source of factor-of-30 errors.

**Check 3.** A rigid tank holds 10 mol of CO₂ (Cv ≈ 28.5 J/(mol·K)) warmed by 40 K. Q = ΔU = 10 × 28.5 × 40 = 11,400 J. Had you wrongly used the diatomic Cv 20.8, you would get 8320 J, 27 percent low. Gas identity matters through Cv; "gas is gas" is not an approximation, it is an error.

Temperature dependence deserves one more sentence: Cv values in tables carry a temperature, and using a 300 K value at 1500 K in combustion calculations can err by tens of percent. Professional work integrates Cv(T) from polynomial fits. This sprint uses constant Cv and says so; know the limitation you are accepting.

## Exercises — calculation

1. A gas has Cp = 29.1 J/(mol·K). Find Cv and γ, and identify the likely molecular type.
2. A gas has γ = 1.33. Find Cv and Cp in units of R and in J/(mol·K). What structure does this suggest?
3. Compute Cv predicted by equipartition for: (a) argon, (b) oxygen at 300 K, (c) methane CH₄ treating rotation only (nonlinear molecule), (d) a solid metal per mole of atoms. Give γ for (a)–(c).
4. One kilogram of copper (c = 385 J/(kg·K)) and 1 kg of water (4186) each absorb 10 kJ. Find ΔT for each.
5. Air cp = 1005 J/(kg·K), molar mass 0.029 kg/mol. Convert to molar Cp, then find molar Cv and γ. Compare with (7/2)R and 1.40.
6. A rigid vessel with 5 mol of steam (Cv ≈ 25.3 J/(mol·K)) is heated by 60 K. Find Q. Repeat at constant pressure (Cp = Cv + R) and find W.
7. At high temperature a diatomic gas gains one fully active vibrational mode. Find new Cv, Cp, γ. What happens to adiabatic cooling on expansion, qualitatively?
8. Lead has specific heat 128 J/(kg·K), molar mass 207 g/mol. Check Dulong–Petit: compute molar heat capacity and compare with 3R. Aluminium: 897 J/(kg·K), 27 g/mol. Same check.

## Exercises — essay

1. Explain how measuring γ in the 19th century revealed whether a gas was monatomic or diatomic, before atoms could be seen. What assumption does the inference rest on?
2. Why does Cv increase with temperature for real gases, in steps rather than smoothly at low temperature? Connect to vibration freezing and, if you can, to quantum energy levels.
3. A table lists "heat capacity of air: 1.005" with no units or subscript. List everything ambiguous about that entry and the errors each ambiguity can cause.

## Solutions to calculation exercises

1. Cv = Cp − R = 29.1 − 8.314 ≈ 20.8 J/(mol·K). γ = 29.1/20.8 = 1.40. Diatomic.
2. γ = 1 + R/Cv gives Cv = R/(γ − 1) = R/0.33 ≈ 3R ≈ 24.9 J/(mol·K). Cp = 4R ≈ 33.3 J/(mol·K). Nonlinear polyatomic with rotation active, vibration mostly frozen (like steam, roughly).
3. (a) Cv = (3/2)R = 12.5, γ = 1.67. (b) Cv = (5/2)R = 20.8, γ = 1.40. (c) Cv = 3R = 24.9, γ = 4/3 ≈ 1.33 (vibration will raise Cv above this in reality). (d) Cv ≈ 3R = 24.9 J/(mol·K).
4. Copper: ΔT = 10,000/385 ≈ 26 K. Water: ΔT = 10,000/4186 ≈ 2.4 K.
5. Molar Cp = 1005 × 0.029 ≈ 29.1 J/(mol·K), matching (7/2)R = 29.10. Cv = 29.1 − 8.314 ≈ 20.8, γ = 1.40. Air behaves as diatomic gas, as expected.
6. Constant volume: Q = 5 × 25.3 × 60 = 7590 J, W = 0. Constant pressure: Cp ≈ 33.6, Q = 5 × 33.6 × 60 ≈ 10,080 J. W = Q − ΔU = 10,080 − 7590 = 2490 J; check nRΔT = 5 × 8.314 × 60 = 2494 J. Agreement within rounding.
7. Vibration adds R: Cv = (7/2)R, Cp = (9/2)R, γ = 9/7 ≈ 1.29. Smaller γ means weaker temperature change for a given adiabatic volume change: more storage modes cushion the swing.
8. Lead: 0.207 × 128 ≈ 26.5 J/(mol·K), near 3R = 24.9 (about 6 percent high). Aluminium: 0.027 × 897 ≈ 24.2 J/(mol·K), close. Dulong–Petit holds well for these metals at room temperature; light stiff solids like diamond are the known exceptions, their vibration modes partly frozen.

## Summary

Cv and Cp are heat per mole per kelvin at constant volume and pressure, defined through U and H. For ideal gas Cp − Cv = R (Mayer) and γ = Cp/Cv = 1 + R/Cv: 1.67 monatomic, 1.40 diatomic, about 1.33 polyatomic. Equipartition counts modes: each active quadratic term adds (1/2)R to Cv; vibration unfreezes at high T, raising Cv and lowering γ. Solids give Cv ≈ 3R per mole of atoms. Always state per-mole or per-kilogram, and the temperature of table values.

**What you can now do:** derive Cp from Cv and γ from either; infer molecular structure from heat capacities; convert molar and specific heats; estimate solid heat capacities from Dulong–Petit.

**Forward:** Topic 8 defines enthalpy H, whose constant-pressure change is Q_p, and previews cycles. Thermo-second-law uses γ and heat capacities in engine efficiency.
