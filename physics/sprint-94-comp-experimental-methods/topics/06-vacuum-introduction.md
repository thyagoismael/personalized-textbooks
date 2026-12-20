# Topic 6 — Vacuum: An Introduction

Many experiments must first remove the air. Electron and ion beams scatter off gas molecules; thin films grow contaminated if residual gas arrives faster than the intended material; surfaces studied at atomic scale are buried under adsorbed layers within seconds at atmospheric pressure; thermal insulation and cryogenics rely on vacuum to suppress gas conduction. Vacuum technology is the engineering of low pressure: how gas behaves as density falls, how pumps remove it, how chambers leak and outgas, and how pressure is measured when ordinary gauges fail. The subject rewards order-of-magnitude thinking, because pressures span more than fifteen orders of magnitude.

## Pressure regimes and mean free path

Atmospheric pressure is about 1.01 × 10⁵ Pa, or 760 torr, where one torr is 133.3 Pa. Rough vacuum spans roughly 10⁵ down to 100 Pa; medium vacuum to about 0.1 Pa; high vacuum from about 10⁻¹ to 10⁻⁵ Pa; ultrahigh vacuum below about 10⁻⁵ Pa, reaching 10⁻¹⁰ Pa and lower in the best systems. The physically decisive quantity is the **mean free path**, the average distance a molecule travels between collisions. At atmospheric pressure it is about 68 nm for air at room temperature. Mean free path scales inversely with pressure: at 1 Pa it is roughly 6.8 mm; at 10⁻⁴ Pa, roughly 68 m, far larger than any chamber. There molecules travel in straight lines from wall to wall, colliding with surfaces rather than each other. This **molecular flow** regime changes everything: pumping, conductance, and contamination all become surface phenomena.

$$ λ ∝ 1 / P $$

The rate at which gas molecules strike a surface also scales with pressure. At 10⁻⁴ Pa, roughly a monolayer of gas — one molecule per surface site — arrives in about one second if every molecule sticks. At 10⁻⁸ Pa the same monolayer takes about 10⁴ seconds, a few hours. That arithmetic is why surface science demands ultrahigh vacuum: the experiment must finish before the surface is covered by the residual gas. It also explains why vacuum quality is specified by partial pressures of reactive gases, not only total pressure; a chamber at 10⁻⁷ Pa of inert gas may be cleaner in practice than one at 10⁻⁸ Pa dominated by water vapour or hydrocarbons.

## Pumps: removing gas by stages

No single pump spans atmosphere to ultrahigh vacuum, so pumps work in stages. A **roughing pump** — rotary vane, scroll, or diaphragm — exhausts to atmosphere and reaches roughly 0.1 to 10 Pa depending on type. A **turbomolecular pump**, a turbine spinning at tens of thousands of revolutions per minute, compresses gas by imparting momentum from fast blades and reaches 10⁻⁷ Pa or below, but only if its exhaust is held at rough vacuum by a backing pump; it cannot start against atmosphere. **Ion pumps** bury gas by ionising it and implanting it into electrodes, reaching ultrahigh vacuum with no moving parts and no vibration, but with limited speed for inert gases and no ability to handle large gas loads. **Cryopumps** condense gas onto very cold surfaces, linking this topic to the next. Diffusion pumps, once standard, use vapour jets and are now largely displaced where hydrocarbon contamination matters.

Pumping speed S, in litres per second or cubic metres per second, is volume flow removed at the pump inlet. The throughput Q, pressure times volume flow, is conserved along the line in steady state: Q = P × S. A chamber with gas load Q from leaks and outgassing settles at pressure P = Q/S. Doubling pump size halves pressure only if the connecting tube does not throttle the flow. **Conductance** of a tube in molecular flow scales as diameter cubed divided by length: a long thin tube strangles pumping no matter how large the pump. Short, wide connections, with the pump close to the chamber, are the first rule of vacuum design, and the most commonly violated by tidy layouts.

## Leaks, outgassing, and materials

Real chambers are limited less by pumps than by gas sources. A **leak** admits outside air through a flaw; a virtual leak traps gas in a pocket — a blind threaded hole, a trapped volume under a bolt — that seeps out slowly and mimics a leak for days. **Outgassing** is desorption of water and other species from internal surfaces, dominant in unbaked systems: stainless steel exposed to air carries water layers that desorb for hours to days. **Baking** the chamber, heating it under vacuum to 150–250 °C for many hours, drives off water and is the standard route to ultrahigh vacuum. Materials choice follows: stainless steel, glass, ceramics, and certain elastomers for seals at moderate vacuum; metal gaskets, typically copper knife-edge seals, for ultrahigh vacuum, since elastomers permeate gas and outgas. Plastics, adhesives, and trapped volumes inside the chamber are contamination sources to be minimised and, where unavoidable, accounted for.

Pump-down behaviour diagnoses the limiting process. Pressure falling steadily with time suggests outgassing decreasing as surfaces clean. Pressure stuck at a plateau suggests a leak or a pump limit. A rate-of-rise test — isolating the chamber from the pump and watching pressure climb — measures total gas load directly: Q = V × dP/dt for chamber volume V. Helium leak detection exploits helium's small atom and a mass spectrometer tuned to it: spraying helium outside a suspect joint produces a prompt signal if a leak path exists. These are the vacuum equivalents of the shorted-input test in Topic 3: isolate, measure the floor, then hunt the source.

## Measuring pressure

Gauges, like sensors generally, each cover a range and lie outside it. A capacitance manometer measures force on a diaphragm and reads true pressure independent of gas species, from atmosphere down to about 10⁻² Pa with suitable heads. A Pirani gauge infers pressure from heat loss from a heated filament, working roughly from atmosphere to 10⁻¹ Pa, with gas-dependent calibration. Hot-cathode and cold-cathode **ion gauges** ionise residual gas and measure ion current proportional to pressure, covering high and ultrahigh vacuum, but with sensitivity depending on gas species and with the gauge itself pumping and outgassing slightly. A residual gas analyser, a small mass spectrometer, reports partial pressures by species and turns vacuum diagnosis from guesswork into chemistry. Cross-checking gauges in overlap regions, and remembering that an ion gauge reading is nitrogen-equivalent pressure, prevent a class of confident errors.

Safety deserves explicit statement. A vacuum chamber is a pressure vessel loaded from outside: at full vacuum the atmosphere presses with about 10⁵ Pa, roughly 10 tonnes-force per square metre. Glass vessels must be shielded against implosion, viewports rated and inspected, and chambers vented in a controlled way rather than by loosening a flange under load. Pumps exhaust what they remove, including any hazardous process gases, and need appropriate exhaust handling. Vacuum work is routine, but the stored energy of the atmosphere is not trivial.

> **Misconception:** Vacuum is emptiness achieved by a sufficiently powerful pump, and a lower gauge reading always means a cleaner experiment. In high vacuum the chamber walls are the dominant gas source; pump size beyond the conductance limit buys nothing; and total pressure conceals composition. The meaningful questions are what gas remains, at what partial pressure, arriving at the sample how fast, compared with the process under study.

## Worked examples

**Example 1 — Mean free path.** Air at atmospheric pressure, 1.01 × 10⁵ Pa, has mean free path about 68 nm. At 1.0 × 10⁻³ Pa, the pressure ratio is about 10⁸, so mean free path is about 68 nm × 10⁸ = 6.8 m. In a chamber 0.50 m across, molecules cross ballistically many times between intermolecular collisions; wall interactions dominate.

**Example 2 — Pump-down equilibrium.** A chamber has outgassing load Q = 1.0 × 10⁻⁶ Pa·m³ per second and is pumped at S = 0.050 m³ per second (50 litres per second) at the chamber. Equilibrium pressure P = Q/S = 2.0 × 10⁻⁵ Pa. If a narrow tube reduces effective speed at the chamber to 0.0050 m³ per second, pressure rises tenfold to 2.0 × 10⁻⁴ Pa with the same pump. Conductance, not pump headline speed, sets performance.

**Example 3 — Rate of rise.** A 20 litre chamber, volume 0.020 m³, is isolated and pressure rises by 1.0 × 10⁻⁴ Pa in 100 s. Gas load Q = V ΔP/Δt = 0.020 × 1.0 × 10⁻⁴/100 = 2.0 × 10⁻⁸ Pa·m³ per second. With pumping speed 0.10 m³ per second this load alone would hold pressure near 2.0 × 10⁻⁷ Pa. Comparing this with the operating pressure tells whether leaks and outgassing, or the pump, are limiting.

## Exercises

1. Convert 10⁻⁶ torr to pascals, and 1.0 Pa to torr.
2. Estimate mean free path of air at 0.10 Pa, scaling from 68 nm at 1.01 × 10⁵ Pa. Is flow in a 10 cm tube molecular or viscous at this pressure? Justify briefly.
3. A chamber gas load is 5.0 × 10⁻⁷ Pa·m³ per second. What pumping speed at the chamber is needed to hold 1.0 × 10⁻⁶ Pa?
4. A monolayer forms in about 1 s at 10⁻⁴ Pa if all molecules stick. Estimate monolayer time at 10⁻⁹ Pa, and state why real times differ.
5. A 50 litre chamber isolated from its pump rises from 2.0 × 10⁻⁷ Pa to 6.0 × 10⁻⁷ Pa in 200 s. Find the gas load.
6. Why must a turbomolecular pump be backed by a roughing pump, and why can it not simply exhaust to atmosphere?

### Solutions

1. One torr is 133.3 Pa, so 10⁻⁶ torr ≈ 1.33 × 10⁻⁴ Pa. Conversely 1.0 Pa ≈ 1.0/133.3 ≈ 7.5 × 10⁻³ torr.
2. Pressure ratio from atmosphere is about 10⁶, so mean free path ≈ 68 nm × 10⁶ = 68 mm. This is comparable to the 10 cm tube diameter, so flow is transitional, approaching molecular; molecules collide with walls about as often as with each other.
3. S = Q/P = 5.0 × 10⁻⁷/1.0 × 10⁻⁶ = 0.50 m³ per second, or 500 litres per second at the chamber — a large pump and, crucially, a wide connection.
4. Arrival rate scales with pressure, so time scales inversely: 10⁵ times longer, about 10⁵ s, roughly 28 hours. Real times differ because sticking probability is below one for many species and surfaces saturate or react selectively.
5. Q = V ΔP/Δt = 0.050 × 4.0 × 10⁻⁷/200 = 1.0 × 10⁻¹⁰ Pa·m³ per second.
6. A turbomolecular pump compresses gas by momentum transfer from fast blades, achieving a large pressure ratio but only from a low inlet pressure, and its exhaust pressure must stay low enough, typically below about 10–100 Pa, for compression to hold and the rotor to avoid overload. A backing pump maintains that exhaust vacuum and carries the gas the final stage to atmosphere.

## Essay prompts

1. Explain why high-vacuum performance is usually limited by surfaces and conductance rather than pump size. Discuss outgassing, baking, materials, virtual leaks, and tube geometry with quantitative estimates.
2. A chamber reaches only 10⁻⁴ Pa where 10⁻⁶ Pa was expected. Describe a diagnostic sequence — gauges, rate-of-rise, isolation, leak detection — that distinguishes leak, outgassing, conductance limit, and gauge error.
