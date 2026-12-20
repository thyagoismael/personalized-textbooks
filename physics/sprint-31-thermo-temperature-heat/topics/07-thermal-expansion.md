# 7. Thermal Expansion

Railway lines have gaps, bridges sit on rollers and expansion joints, a tight metal jar lid loosens under hot water, and a concrete pavement cracks if poured as one endless slab. Heating changes dimensions. The change is small per degree, which tempts people to ignore it, and relentless over metres and tens of degrees, which punishes those who did. Expansion is where temperature becomes mechanical force.

## Linear expansion

Most solids expand on heating. For a rod of length L, small temperature change ΔT gives

$$ΔL = α L ΔT$$

where **α**, the **coefficient of linear expansion**, has units 1/K. Typical values: steel about 12×10⁻⁶ /K, aluminium 23×10⁻⁶ /K, copper 17×10⁻⁶ /K, glass about 9×10⁻⁶ /K, concrete about 12×10⁻⁶ /K, invar alloy near 1×10⁻⁶ /K, used where dimensions must not drift. α itself varies slightly with temperature; the linear formula is an approximation excellent for ordinary ranges.

Read the formula as fractional change: ΔL/L = α ΔT. Steel warmed 40 K grows by 12×10⁻⁶×40 = 4.8×10⁻⁴, about 0.048%. On 10 m that is 4.8 mm. On a 100 m bridge, 48 mm. Small fraction, large absolute movement. Both views matter: strain for stress, millimetres for joints and clearances.

Area expands with coefficient about 2α and volume about 3α for isotropic solids, because each dimension scales. A hole in a plate expands as if filled with the plate material: diameter grows with same α. That is why heating a ring loosens it on a shaft, and why a heated lid expands away from a glass jar whose α is smaller.

## Worked example 1: rail and bridge

A 25 m steel rail warms from 15 °C to 55 °C in sun, ΔT = 40 K. ΔL = 12×10⁻⁶ × 25 × 40 = 0.012 m = 12 mm. Gaps between rail ends must absorb roughly this, or the rail must be continuously welded and anchored so expansion becomes compressive stress instead, with buckling risk managed by ballast and fasteners. Modern welded rail chooses stress over gaps for ride quality; the physics does not disappear, it is budgeted.

A 60 m concrete bridge deck, α ≈ 12×10⁻⁶, seasonal ΔT = 30 K: ΔL = 12×10⁻⁶×60×30 = 0.0216 m, about 22 mm. Expansion joints and bearings are sized for this plus safety margin. A joint clogged with debris stops being a joint and becomes a force transmitter into abutments. Maintenance is applied physics.

## Constrained expansion and thermal stress

If expansion is prevented, strain α ΔT becomes stress. For a fully constrained bar, **thermal stress** magnitude is

$$σ = E α ΔT$$

where E is Young's modulus. Steel E ≈ 200 GPa. For ΔT = 40 K: σ = 200×10⁹ × 12×10⁻⁶ × 40 = 96×10⁶ Pa = 96 MPa. That is a large stress, comparable to working stresses in structures, from temperature alone. Note length cancels: a short bolt and a long bar, both fully constrained through the same ΔT, develop the same stress. Force then depends on cross-sectional area.

Real constraints are partial: supports flex, joints slip, materials creep. But the estimate warns correctly. Pipes need expansion loops or bellows. Engine parts need clearances that change with temperature. A steel bolt in an aluminium housing, α differing by about 11×10⁻⁶ /K, changes clamping as temperature cycles; designers choose preload and materials accordingly. Glassware cracks under sudden hot water because surface expands before interior, gradient stress, not uniform ΔT. Borosilicate glass, low α, resists thermal shock for this reason.

## Bimetallic strip and thermostats

Bond aluminium or brass to steel or invar and heat: the high-α side wants to grow more, so the strip bends toward the low-α side. Curvature converts tiny differential strain into visible deflection, moving pointers, opening contacts, or tripping thermal cut-outs. Topic 1 met this as a thermometer; here is its mechanism. The same differential expansion, unwanted, warps bimetal-like assemblies: a sun-heated roof sheet on shaded framing, a circuit board with components of mismatched α cycling daily until solder fatigues. Thermal cycling is a fatigue load even with no external force.

## Liquids, gases, and water's anomaly

Liquids generally expand more than solids: volume coefficient for water near room temperature about 2×10⁻⁴ /K, ethanol about 1.1×10⁻³ /K. A fuel tank filled brim-full on a cool morning can overflow as fuel warms; expansion space is deliberate. Mercury and alcohol thermometers exploit liquid expansion against glass.

Gases at constant pressure expand far more: from P V = n R T, fractional volume change per kelvin is 1/T, about 1/300 per K near room temperature, roughly thirty times steel's α. That is why gas thermometers are sensitive and why sealed gas pressure rises strongly with temperature, Topic 6.

Water breaks the pattern between 0 °C and 4 °C: it contracts on warming to maximum density at about 4 °C, then expands. Lakes cool, surface water sinks until the whole reaches 4 °C, then colder surface water stays on top and freezes, insulating below. Freezing itself expands about 9%, bursting pipes and splitting rock. Any model saying "heating always expands" fails on the most important liquid on Earth; state the range.

## Worked example 2: pendulum clock and measurement

A steel pendulum rod 1.00 m, α = 12×10⁻⁶, warms 10 K: ΔL = 0.12 mm. Period T = 2π√(L/g) scales as √L, so fractional period change is half fractional length change: (1/2)(12×10⁻⁶×10) = 6×10⁻⁵. Per day, 86,400 s × 6×10⁻⁵ ≈ 5.2 s slow. Precision clocks used invar or compensated pendulums for exactly this. Similarly, a steel ruler used at 35 °C instead of calibration 20 °C reads lengths with fractional error αΔT = 12×10⁻⁶×15 = 1.8×10⁻⁴, 0.18 mm per metre. Irrelevant for carpentry, decisive for machining. Know your tolerance, then decide whether expansion matters.

> **Misconception:** "Expansion happens because atoms themselves swell when heated, and a hole shrinks as material expands into it." Atoms do not appreciably swell; average separation increases as vibration amplitude grows in an asymmetric potential. And a hole expands with the surrounding material, as a photographic enlargement scales every feature, including empty ones. Heating a ring makes its inner diameter larger.

## Exercises

1. A 10 m aluminium beam, α = 23×10⁻⁶ /K, warms 30 K. ΔL? Compare steel beam same size.
2. A 50 m steel bridge, α = 12×10⁻⁶, goes from 5 °C to 45 °C. Movement at the joint?
3. Fully constrained steel bar, E = 200 GPa, α = 12×10⁻⁶, ΔT = 50 K. Thermal stress? Force if area is 2.0 cm²?
4. A copper pipe 8.0 m, α = 17×10⁻⁶, warms 60 K. ΔL? Why do long pipe runs need loops?
5. A glass jar lid is steel, α = 12×10⁻⁶; glass α = 9×10⁻⁶. Lid diameter 80 mm, warming 40 K. Extra diametral clearance gained?
6. Ethanol volume coefficient 1.1×10⁻³ /K. A 50 litre tank filled at 15 °C warms to 35 °C. Volume increase, neglecting tank expansion?
7. Water density is maximum at 4 °C. Explain lake freezing order and why fish survive under ice.
8. An invar rod α = 1.0×10⁻⁶ /K and steel rod α = 12×10⁻⁶ /K, both 1.0 m, warm 20 K. Difference in ΔL? Where is invar worth its cost?

## Solutions

1. Aluminium: 23×10⁻⁶×10×30 = 6.9 mm. Steel: 12×10⁻⁶×10×30 = 3.6 mm. Aluminium moves about twice as much.
2. ΔT = 40 K. ΔL = 12×10⁻⁶×50×40 = 24 mm.
3. σ = 200×10⁹×12×10⁻⁶×50 = 120 MPa. Area 2.0 cm² = 2.0×10⁻⁴ m². Force = σA = 120×10⁶×2.0×10⁻⁴ = 24,000 N, about 2.4 tonnes-force. Temperature alone can load a structure heavily.
4. ΔL = 17×10⁻⁶×8.0×60 ≈ 8.2 mm. Loops flex to absorb movement; straight constrained pipe would stress joints and supports.
5. Differential α = 3×10⁻⁶ /K. Extra clearance = 3×10⁻⁶×80 mm×40 = 0.0096 mm, about 10 micrometres. Small, but seals and friction are sensitive; hot water also softens residue. Physics plus chemistry opens the jar.
6. ΔV = β V ΔT = 1.1×10⁻³×50×20 = 1.1 litres. Expansion headspace is not wasted space.
7. Surface water cooling toward 4 °C becomes denser and sinks, mixing the lake. Below 4 °C surface water becomes less dense, stays on top, reaches 0 °C and freezes. Ice floats and insulates; deeper water remains near 4 °C, liquid, where fish survive.
8. Invar: 1.0×10⁻⁶×1.0×20 = 20 micrometres. Steel: 240 micrometres. Difference 220 micrometres. Invar pays in precision instruments, clock pendulums, and dimensional standards where drift is the error budget.

## Essay prompts

1. A bridge joint clogs with sand and the deck later cracks. Trace the causal chain with numbers for a 60 m deck.
2. Why does a hole expand on heating? Explain with the photographic-enlargement argument and one workshop use.
3. Thermal expansion is sometimes the mechanism, sometimes the enemy. Give two of each and say how design exploits or defeats it.

## Summary

Linear expansion ΔL = α L ΔT, area about 2α, volume about 3α for isotropic solids; holes expand too. Constrained expansion gives stress σ = E α ΔT, independent of length. Bimetal strips turn differential expansion into motion. Liquids and gases expand more, and water between 0 °C and 4 °C is the famous exception.

What you can now do: size expansion gaps, estimate thermal stress and force, and judge when expansion is negligible versus decisive.

Forward link: Topic 8 follows energy in motion: conduction, convection, and radiation (thermo-temperature-heat).
