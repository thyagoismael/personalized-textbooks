# Topic 3 — Domains, Hysteresis, and the Memory of Magnets

A bar of soft iron fresh from the factory, never exposed to a magnet, shows no external field, even though it is well below its Curie temperature and exchange has aligned its atomic moments. The resolution is that alignment is local. The bar is divided into **domains**, microscopic regions each magnetized to saturation in some direction, with neighbouring domains pointing differently so their fields largely cancel outside the sample. Magnetizing the bar does not create alignment from nothing; it rearranges domains that were already fully magnetized. Almost everything practical about magnets — why some are permanent, why others make good transformer cores, why magnetizing wastes energy as heat — follows from how domains form, move, and get stuck.

## Why domains form

A uniformly magnetized sample pays a price: its field outside the sample stores energy, and the poles at its surface produce a demagnetizing field inside that opposes the magnetization. Splitting into domains with alternating directions lets flux close inside the material, sharply reducing the external field energy. The cost is the **domain walls**, the thin transition layers where magnetization rotates from one domain's direction to the next. Inside a wall, neighbouring moments are misaligned, which costs exchange energy, so exchange wants walls thick and gradual; magnetic anisotropy, the preference of magnetization for certain crystal directions, wants walls thin, because moments inside a wall point away from easy directions. The compromise sets wall thickness: for iron, with exchange stiffness about 10^-11 J/m and anisotropy constant about 5×10^4 J/m^3, the wall width is of order √(A/K) ≈ 14 nm, spanning dozens of atomic spacings. Domain sizes in bulk iron are typically micrometres to millimetres, set by the balance between wall energy and stray-field energy.

If a particle is made small enough, below roughly tens of nanometres for many materials, a wall no longer fits energetically and the particle is a single domain. Such particles are the basis of magnetic recording media and of ferrofluids, and their magnetization can flip as a unit when thermal energy overcomes the anisotropy barrier, a phenomenon called superparamagnetism that limits how small recording bits can be.

## Magnetization curves and hysteresis

Apply a growing field H to an initially unmagnetized ferromagnet. First, domain walls bow and move reversibly; then walls sweep through the sample as favourably oriented domains grow at the expense of others; finally the remaining magnetization rotates away from easy axes into the field direction. Magnetization approaches saturation M_s and B approaches μ_0(H + M_s). Now reduce H to zero. The magnetization does not retrace its path. Much of it remains: the **remanent magnetization**, corresponding to remanent flux density B_r. Apply H in reverse and a substantial field, the **coercive field** H_coerc, is needed to bring B back to zero, and a larger reverse field to saturate the sample the other way. Tracing B against H through a full cycle draws a closed loop, the **hysteresis loop**. The material remembers its history; B is not a function of H alone.

The area enclosed by the loop is energy dissipated as heat per unit volume per cycle:

$$ W = loop area = integral of H dB around one cycle $$

in joules per cubic metre. For a soft transformer steel with coercive field about 40 A/m cycled to B_r about 1.5 T, the loop area is roughly 4H_coercB_r ≈ 240 J/m^3 per cycle, and at 50 cycles per second that is about 12 kW of heat per cubic metre of core, before counting eddy-current losses. For a hard permanent-magnet material with H_coerc of 8×10^5 A/m and B_r of 1.2 T, the same estimate gives about 3.8×10^6 J/m^3, which is why cycling a permanent magnet is something engineers avoid and why its loop being fat is precisely its virtue: it resists demagnetization.

## What pins a domain wall

Hysteresis exists because domain walls get stuck. Defects, grain boundaries, inclusions, and internal stresses create energy wells that pin walls; extra field is needed to tear a wall free, and when the field is removed the wall does not slide back. The Barkhausen effect makes this audible: as a field slowly increases, magnetization changes in tiny jumps as walls break free one by one, detectable as crackling pulses in a pickup coil. Materials engineering is largely wall engineering. To make a soft magnet, purify and anneal so walls move freely and coercivity is tiny. To make a hard magnet, introduce fine precipitates or use a crystal structure with huge anisotropy so walls cannot move, or use single-domain particles that must rotate against anisotropy. The same physics, tuned in opposite directions, gives both the transformer core and the permanent magnet.

Anisotropy also explains why magnetization prefers certain directions. In iron the easy axes are the cube edges; in cobalt, a hexagonal crystal, the easy axis is the hexagonal axis. A single crystal of iron magnetized along a hard diagonal direction needs a much larger field to saturate than along an easy axis, even though M_s is the same. In polycrystalline material the grains point every way, and the measured curve averages over them unless processing aligns the grains, as in grain-oriented electrical steel, where alignment along the rolling direction cuts core losses substantially.

> **Misconception:** Magnetizing iron aligns its atomic moments, which were previously random. Below the Curie temperature the moments inside each domain are already aligned to saturation; an unmagnetized sample has domains pointing in cancelling directions. Magnetization moves domain walls and rotates domain magnetization, it does not create order from disorder. The companion error is that hysteresis is a kind of friction in the atomic moments themselves. The dissipation is real, but it arises from irreversible domain-wall motion past pinning sites; a perfectly pure, defect-free crystal would show a much narrower loop.

## Worked examples

**Example 1 — Hysteresis loss in a core.** A transformer core of volume 0.020 m^3 uses steel with loop area 240 J/m^3 per cycle at 50 Hz. Power loss = 240 × 50 × 0.020 = 240 W. That heat must be removed by oil or air cooling, and it is paid continuously whenever the transformer is energized, even at no load. Halving the coercive field by better steel would roughly halve this loss, which is why core material is chosen so carefully.

**Example 2 — Domain wall width.** For a material with exchange stiffness A = 1.0×10^-11 J/m and anisotropy K = 5×10^4 J/m^3, the wall-width scale is √(A/K) = √(2×10^-16) ≈ 1.4×10^-8 m = 14 nm. If a second material has K one hundred times larger with the same A, its walls are ten times thinner, about 1.4 nm, and its anisotropy barrier is far higher, suiting it to permanent magnets rather than soft cores.

**Example 3 — Reading a hysteresis loop.** A sample saturates at B = 1.6 T, has remanence B_r = 1.2 T, and coercive field H_coerc = 6×10^5 A/m. The ratio B_r/B_sat = 0.75 says three quarters of the saturation flux remains with no applied field. The maximum energy product, roughly B_rH_coerc/4 for a square loop, is about 1.2 × 6×10^5/4 = 1.8×10^5 J/m^3 = 180 kJ/m^3, a respectable permanent magnet, though well below the roughly 400 kJ/m^3 of the best neodymium-iron-boron grades.

## Exercises

1. A core material has loop area 180 J/m^3 per cycle. It is cycled at 60 Hz in a core of volume 0.005 m^3. Find the hysteresis power loss. What happens to the loss if the same core is run at 400 Hz, assuming the loop area stays constant, and why might that assumption fail?
2. Estimate the hysteresis loop area, using 4H_coercB_r, for (a) annealed iron with H_coerc = 80 A/m, B_r = 1.3 T; (b) a ferrite magnet with H_coerc = 2.5×10^5 A/m, B_r = 0.40 T. Comment on the uses of each.
3. A domain wall width scales as √(A/K). Material X has A = 2×10^-11 J/m, K = 2×10^5 J/m^3. Find the wall width. Material Y has the same A but K = 2×10^3 J/m^3; find its wall width and say which is more likely to make a soft magnet.
4. Explain why an unmagnetized iron bar shows almost no external field even though every domain is saturated, and why cutting a bar magnet in half gives two magnets rather than separate north and south poles.
5. A permanent magnet has B_r = 1.3 T and H_coerc = 1.0×10^6 A/m. Estimate its maximum energy product as B_rH_coerc/4, and the magnetic energy stored in the field of a magnet of volume 2 cm^3 at that operating point.
6. A single-domain particle has anisotropy barrier KV with K = 5×10^5 J/m^3. For the magnetization to be stable against thermal flipping, the barrier should exceed about 40k_BT at 300 K. Find the minimum particle volume and the corresponding cube edge length.

### Solutions

1. Power = 180 × 60 × 0.005 = 54 W. At 400 Hz with the same loop area, power = 180 × 400 × 0.005 = 360 W. In reality the loop widens with frequency because eddy currents and wall dynamics add loss, so the true figure would be higher; thin laminations or ferrites are used at high frequency for this reason.
2. (a) 4 × 80 × 1.3 ≈ 420 J/m^3, small loss per cycle, suitable for cores and electromagnets that must switch easily. (b) 4 × 2.5×10^5 × 0.40 = 4.0×10^5 J/m^3, a fat loop: hard to demagnetize, suitable as a permanent magnet despite modest B_r.
3. X: √(2×10^-11/2×10^5) = √(10^-16) = 10^-8 m = 10 nm. Y: √(2×10^-11/2×10^3) = √(10^-14) = 10^-7 m = 100 nm. Low anisotropy (Y) means walls are wide, move easily, and coercivity is low: Y is the soft-magnet candidate.
4. Domains point in many directions, so their external fields cancel and flux closes internally; the sample's net moment is near zero. Cutting a magnet does not isolate poles because the magnetization is a property of the material throughout its volume: each piece has domains aligned the same way, so each piece has its own north and south ends. Magnetic monopoles are not produced by subdivision.
5. Energy product ≈ 1.3 × 10^6/4 ≈ 3.25×10^5 J/m^3 = 325 kJ/m^3. For volume 2×10^-6 m^3, stored field energy is of order 3.25×10^5 × 2×10^-6 ≈ 0.65 J, roughly the energy to lift a 65 g mass by one metre, concentrated in a fingertip-sized magnet.
6. Minimum volume V = 40k_BT/K = 40 × 1.38×10^-23 × 300/5×10^5 ≈ 3.3×10^-25 m^3. Cube edge = V^(1/3) ≈ 6.9×10^-9 m, about 7 nm. Particles smaller than this flip thermally and cannot store a bit reliably at room temperature, the superparamagnetic limit.

## Essay prompts

1. Explain why domains form, balancing stray-field energy against domain-wall energy, and why sufficiently small particles become single-domain. What engineering consequences follow from the single-domain and superparamagnetic limits?
2. The hysteresis loop area is energy lost per cycle. Explain why the same fat loop that is a defect in a transformer core is the defining virtue of a permanent magnet, and how microstructure is engineered in opposite directions for the two applications.
