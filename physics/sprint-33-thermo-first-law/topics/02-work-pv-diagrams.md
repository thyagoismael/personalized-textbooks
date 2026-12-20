# Topic 2 — Work in Gas Processes and p–V Diagrams

A bicycle pump gets hard to push as the tyre fills. You are doing work on the air, squeezing it into less volume against rising pressure. Run the process backwards — let compressed air push a piston out — and the air does work on you. This topic turns that push into a formula and a picture: the p–V diagram, where work is an area you can see.

Recall the sprint sign convention: W is work done *by* the gas, positive in expansion, negative in compression. Q is positive into the gas. ΔU = Q − W.

## Work from a moving piston

Consider gas in a cylinder of cross-sectional area A, closed by a piston that can slide. Gas pressure p pushes the piston with force F = pA. If the piston moves out a small distance dx, the gas does work dW = F dx = pA dx. But A dx is exactly the increase in volume dV. So

$$dW = p \, dV, \qquad W = \int_{V_1}^{V_2} p \, dV$$

This is **boundary work**: work done at a moving boundary. It assumes the pressure is well defined during the motion, which requires the process to be **quasistatic** — slow enough that the gas stays near equilibrium, with one pressure throughout. A piston slammed out faster than sound crosses the cylinder creates pressure waves; p in the formula is then the pressure at the piston face, not a single gas pressure, and the simple integral needs care. Engines run fast, but the quasistatic integral still gives a good first estimate, and it is exact for the slow, controlled processes of this sprint.

Signs follow automatically. Expansion: dV positive, W positive, gas pays out energy. Compression: dV negative, W negative, meaning work is done on the gas and energy flows in. No volume change, no boundary work, whatever the pressure. That last sentence decides several later topics.

## The p–V diagram: work as area

Plot p vertically, V horizontally. A quasistatic process is a curve from initial to final state. The integral ∫p dV is the area under that curve, down to the V axis, taken positive left-to-right (expansion) and negative right-to-left (compression). Three consequences matter.

First, work depends on the path, visibly: two curves between the same endpoints enclose different areas, so W differs. This is the picture behind Topic 1's claim that W is not a state function.

Second, for a **cycle** — a closed loop returning to the start — the net work is the area enclosed by the loop. Clockwise loop: expansion happens along the upper, high-pressure branch, compression along the lower branch, so the gas does more work expanding than is spent compressing it: W_net positive, equal to the enclosed area. Counterclockwise: W_net negative, net work is done on the gas. Every engine and refrigerator in Topic 8 and the next sprint is one of these two loop directions. If you can read a p–V loop, you can read any engine's work output off the page.

Third, constant-pressure (isobaric) work is a rectangle: W = p(V₂ − V₁) = pΔV. Constant-volume (isochoric) work is zero: the curve is vertical, no width, no area.

> **Misconception:** "If the volume increases, the gas must have done work." No. Let gas burst into an evacuated second chamber — **free expansion**. Volume doubles, but nothing was pushed; the vacuum exerts no force, the boundary against vacuum does no work, W = 0. The integral ∫p dV fails here because during the rush there is no single gas pressure and the process is not quasistatic. Work requires pushing against something. Volume change alone is not work.

## Worked checks

**Check 1.** Gas expands at constant p = 2.0×10⁵ Pa from V = 0.010 m³ to 0.030 m³. W = pΔV = 2.0×10⁵ × 0.020 = 4000 J. Magnitude check via piston: if A = 0.020 m², force is pA = 4000 N, piston travels ΔV/A = 1.0 m, work = 4000 N × 1.0 m = 4000 J. Same. A 4 kJ output is roughly lifting 400 kg by 1 m; gas at 2 atm expanding by 20 litres is genuinely strong. That is why pressure vessels are treated with respect.

**Check 2.** Pressure rises linearly from 1.0×10⁵ Pa to 3.0×10⁵ Pa while V goes from 0.010 to 0.020 m³. Area under a straight line is a trapezoid: average pressure 2.0×10⁵ Pa times ΔV = 0.010 m³ gives W = 2000 J. For any straight segment on the diagram, average the endpoint pressures. For a curve, integrate or estimate the area by counting squares; engineers do exactly this with indicator diagrams from real engines.

**Check 3.** A rectangular cycle: p between 1.0×10⁵ and 3.0×10⁵ Pa, V between 0.010 and 0.030 m³, traversed clockwise. Enclosed area = (2.0×10⁵ Pa)(0.020 m³) = 4000 J = W_net per cycle. At 50 cycles per second that is 200 kW — the scale of a car engine, from a diagram the size of a postage stamp. The area rule is not a classroom trick; it is how engine power is estimated.

A practical warning about units: pressures in kPa and volumes in litres give work directly in joules, since 1 kPa × 1 L = 1000 Pa × 0.001 m³ = 1 J. Engine people use this constantly. Also always convert gauge pressure to absolute pressure before using pV = nRT or W = ∫p dV: a tyre gauge reading 200 kPa means about 301 kPa absolute. Forgetting the atmosphere is a 50 percent error at tyre pressures.

## Exercises — calculation

1. Gas expands at constant p = 1.5×10⁵ Pa from 0.020 m³ to 0.050 m³. Find W.
2. Gas is compressed at constant p = 2.5×10⁵ Pa from 0.040 m³ to 0.015 m³. Find W, with sign, and state who does work on whom.
3. On a p–V diagram a process is a straight line from (0.010 m³, 1.0×10⁵ Pa) to (0.040 m³, 4.0×10⁵ Pa). Find W.
4. A rectangular cycle has p from 1.0×10⁵ to 2.0×10⁵ Pa and V from 0.025 to 0.050 m³. Find W_net clockwise, and counterclockwise.
5. A piston of area 0.010 m² holds gas at 3.0×10⁵ Pa. The gas pushes the piston out 0.40 m at constant pressure. Find force, ΔV, and W two ways.
6. Gas in a 0.020 m³ tank at 5.0×10⁵ Pa is released into an evacuated 0.020 m³ tank. Find W. What is the final pressure if temperature is unchanged?
7. Two paths from A (0.010 m³, 3.0×10⁵ Pa) to B (0.030 m³, 1.0×10⁵ Pa): path I expands first at 3.0×10⁵ Pa then drops pressure at constant V; path II drops pressure first, then expands at 1.0×10⁵ Pa. Find W on each path.
8. Estimate W from data: V (litres) 10, 15, 20, 25 with p (kPa) 300, 240, 200, 170 during expansion. Use trapezoids between points. Give the answer in joules.

## Exercises — essay

1. Explain why the enclosed area of a p–V loop, not the area under the top branch, is the net work. Where does the difference go physically during the compression branch?
2. A rapid compression in a diesel cylinder is not quasistatic. What exactly goes wrong with W = ∫p dV, and why is the formula still useful for estimating engine work?
3. Free expansion doubles the volume with W = 0, while slow expansion against a piston between the same volumes does positive work. Both start and end at the same states (for an ideal gas). What differs, and what does that teach about W as a state function?

## Solutions to calculation exercises

1. W = 1.5×10⁵ × 0.030 = 4500 J.
2. W = 2.5×10⁵ × (0.015 − 0.040) = −6250 J. Negative: surroundings do 6250 J of work on the gas.
3. Average p = 2.5×10⁵ Pa, ΔV = 0.030 m³, W = 7500 J.
4. Area = (1.0×10⁵)(0.025) = 2500 J clockwise; −2500 J counterclockwise.
5. F = pA = 3000 N. ΔV = A × 0.40 = 0.0040 m³. W = F × 0.40 = 1200 J; also pΔV = 3.0×10⁵ × 0.0040 = 1200 J.
6. W = 0: expansion against vacuum pushes nothing. Same T, double V, so p halves to 2.5×10⁵ Pa.
7. Path I: W = 3.0×10⁵ × 0.020 + 0 = 6000 J. Path II: W = 0 + 1.0×10⁵ × 0.020 = 2000 J. Same endpoints, work differs by a factor of three: W is path-dependent.
8. Segments: average p 270, 220, 185 kPa over 5 L each: W = (270 + 220 + 185) × 5 = 3375 J, using 1 kPa·L = 1 J.

## Summary

Boundary work is W = ∫p dV, the signed area under the process curve on a p–V diagram. Expansion positive, compression negative, constant volume or free expansion zero. Net work of a cycle is the enclosed area, positive clockwise. Quasistatic motion is assumed so that p is defined; use absolute pressure, and remember kPa × litres = joules.

**What you can now do:** compute work for constant-pressure, linear, rectangular-cycle, and tabulated processes; read sign and magnitude off a p–V diagram; explain why free expansion does no work.

**Forward:** Topic 3 combines W with Q and ΔU into the first law. The p–V area returns in Topic 8 for cycles and in thermo-second-law for engine efficiency.
