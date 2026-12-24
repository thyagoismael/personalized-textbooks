# Topic 5 — Shading Losses and Bypass Diodes

Partial shading is mismatch with a sharp edge. A shadow covering one cell of a 72-cell module reduces that cell's photocurrent in proportion to shaded area and irradiance loss; the series string, however, tries to push full current through it. The shaded cell, unable to generate that current, is driven into reverse bias: it stops being a generator and becomes a load, dissipating power from the rest of the string. Without protection, reverse voltage across the shaded cell can reach tens of volts — limited by the string voltage and the cell's reverse breakdown — and dissipation concentrates in the shaded cell or its weakest point, creating a hot spot (Topic 6). The bypass diode exists to prevent exactly this: connected across each substring (typically 20–24 cells), it offers current an alternative path when substring voltage reverses, clamping reverse voltage across the substring to about one diode drop and sacrificing the substring's contribution instead of the string's.

The energy accounting follows. Consider a 20-module string, each module three substrings, one substring fully shaded. With bypass action, string voltage loses that substring's roughly 14 V (V_mp per substring) plus diode drop, about 1.7% of string voltage, while current continues near full. Power loss is a few percent. Without bypass, string current would collapse toward the shaded cell's capability or the cell would dissipate destructively. The I–V curve shows a step: at high current the bypassed substring contributes negative diode-drop voltage; at lower current, below the shaded substring's capability, it contributes positively again. The P–V curve consequently has two peaks, and the tracker must choose the global one — usually the high-current, lower-voltage peak when shading is deep, the high-voltage peak when shading is light. Modern inverters sweep periodically to find it.

Shading pattern matters as much as shaded area. A shadow covering one cell in each of three substrings — a horizontal band across a portrait module, for example — can bypass all three substrings and silence the whole module, while the same area concentrated in one substring costs only that substring. Landscape orientation rotates substrings relative to typical shadows (parapets, row shading from below), so orientation choice is shading engineering. Half-cut modules split substrings into parallel halves, so a shadow on one half still leaves the other generating, softening losses further. Cell-level bypass in research modules and module-level electronics push granularity finer at cost.

Bypass diodes themselves are components with ratings and failure modes. A diode must carry full string current (13–18 A) when bypassing, dissipating about 0.5–0.7 V × current, roughly 7–12 W in the junction box — thermal design of the box matters, and diode overheating is a known failure cause. Diodes fail short (substring permanently lost, module voltage down by one third) or open (substring unprotected, hot-spot risk). Schottky diodes give lower forward drop; some modules use active MOSFET bypass for still lower loss. Diode count per module, usually three, balances protection granularity against cost and failure points. Field diagnosis: module V_oc missing one substring step indicates shorted diode or substring fault; thermography shows hot junction boxes under shading.

Quantifying annual shading loss integrates geometry (PV-001 Topic 6) with this electrical behaviour: shaded hours weighted by irradiance, substring granularity, tracker peak choice. A chimney shading one substring for two morning hours in winter may cost 1–3% annually; a tree shading half a string every afternoon can cost 15% or more and justify removal, relocation or module-level electronics. The disproportion between shaded area and lost energy is the central lesson: electrically, shade is quantised by substrings and amplified by series connection, and design either avoids it, aligns it with substring boundaries, or pays for electronics to decouple it.

Diode technology is evolving with module currents. Larger formats push bypass current toward 18 A and junction-box dissipation above 10 W during sustained bypass, driving improved diode packages, heat spreading and active bypass switches using MOSFETs with millivolt drops. Active bypass reduces both energy loss and heating but adds electronics that must survive decades in a sealed box. Reliability data will decide adoption. Meanwhile, diode rating relative to module I_sc is a procurement check: a diode rated marginally above normal current has no headroom for cloud-edge enhancement or hot junction-box derating.

Shading simulation quality decides whether these mechanisms are predicted or discovered. Hourly 3D models with substring electrical behaviour estimate annual shading loss within a percent or two when geometry is accurate; annual-average shade factors hide timing and substring effects. Design reviews should ask which substrings shade, in which months, at what irradiance, and what the tracker does about dual peaks. Those questions convert shading from a generic derate into an engineered quantity.

Shading design also interacts with vegetation and neighbouring development over decades. A shade-free commissioning survey is a snapshot; trees grow, buildings rise, and leases change. Solar-access rights, vegetation covenants and layout margin protect the electrical design against predictable change. Bypass diodes mitigate the consequences, but avoiding chronic shade remains cheaper than engineering around it.

Diode and junction-box quality thus belong in module procurement criteria alongside cell efficiency. A module that shades gracefully for 25 years outperforms a nominally stronger module whose bypass protection fails in year five.

Annual shading loss is therefore reported with its pattern and timing, not as a bare percentage. The same percentage from winter mornings and summer afternoons has different causes, remedies and revenue consequences.

> **Misconception:** Bypass diodes recover the shaded substring's power. They sacrifice the substring to save the string, clamping reverse voltage and preventing hot spots; the shaded substring's energy is still lost.

## Worked examples

1. **One substring bypassed.** String 20 modules × 42.5 V = 850 V at 13.4 A. One substring (14.2 V) bypassed, diode drop 0.6 V: voltage = 850 − 14.2 − 0.6 = 835 V. Power = 835 × 13.4 = 11.19 kW versus 11.39 kW, loss 1.8%.
2. **Diode heating.** Bypass current 13.4 A, forward drop 0.55 V: dissipation = 7.4 W in the junction box.
3. **Whole module bypassed.** Shadow band hits all three substrings of one module in a 20-module string: voltage loss = 42.5 + 3 × 0.6 ≈ 44.3 V of 850 V, about 5.2% power loss while shaded.

## Exercises

1. String 16 modules, V_mp = 41.8 V each, I_mp = 13.05 A. One substring (one third of a module) bypassed, diode drop 0.6 V. Find string voltage, power and loss %.
2. Bypass diode carries 17.5 A at 0.7 V drop. Dissipation? Why does junction-box thermal design matter?
3. Module V_oc measured 33.1 V against rated 49.7 V. Interpret.
4. Shadow covers 5% of array area but touches one substring in each of 10 modules of a 20-module string (one substring per module). Estimate power loss while shaded, substring V_mp = 14.2 V, string V_mp = 850 V.
5. Light shading reduces one substring's current capability to 11 A; string I_mp unshaded 13.4 A. Describe the two P–V peaks qualitatively and which the tracker should choose; estimate both peak powers for a 20-module string (V_mp 850 V, substring 14.2 V).
6. Portrait versus landscape: a parapet shadow rises from the module's lower edge. Which orientation loses less, and why?

## Solutions

1. Unshaded: V = 669 V, P = 8.73 kW. Bypassed substring voltage = 41.8/3 = 13.9 V. New V = 669 − 13.9 − 0.6 = 654.5 V. P = 654.5 × 13.05 = 8.54 kW. Loss ≈ 2.2%.
2. P = 12.3 W concentrated in a small sealed box; overheating degrades or destroys the diode, removing protection. Heat spreading and diode rating are design requirements.
3. 33.1 V ≈ two thirds of 49.7 V: one substring bypassed permanently — shorted bypass diode or substring fault.
4. Voltage loss = 10 × (14.2 + 0.6) = 148 V of 850 V, about 17% power loss from 5% shaded area — substring quantisation.
5. High-voltage peak: current limited near 11 A, voltage near 850 V, P ≈ 9.35 kW. High-current peak: substring bypassed, current 13.4 A, voltage 850 − 14.8 = 835 V, P ≈ 11.19 kW. Tracker should choose the high-current peak; a local hill-climb from V_oc may settle on the wrong one without global sweep.
6. Landscape, if substrings run horizontally: the rising shadow covers cells of one substring first, bypassing only it, whereas portrait substrings each lose cells simultaneously, potentially bypassing all three. (Exact answer depends on internal layout; principle is aligning substring boundaries with shadow edge.)

## Essay prompts

1. Explain bypass-diode action from reverse bias to substring sacrifice, including I–V steps, dual P–V peaks and tracker requirements.
2. Shading loss is quantised by substrings: develop with pattern examples and design responses — layout, orientation, electronics, obstruction removal.
