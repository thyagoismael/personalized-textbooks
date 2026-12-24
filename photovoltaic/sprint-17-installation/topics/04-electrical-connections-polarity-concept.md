# Topic 4 — Electrical Connections and Polarity: Concepts

Electrical connection in a PV system joins modules into strings, strings to protection and inverter or controller, inverter to switchboard and grid, and batteries where present. The concepts an informed owner or designer must grasp are polarity, connector discipline, protection devices and isolation, and the energised nature of DC strings in daylight. Making these connections is qualified electrical work under current standards; this topic explains what correct looks like and what is verified, without instructions for performing it.

**Polarity** is the identity of positive and negative conductors. Reversed polarity on a DC string connected to an inverter or controller can destroy input electronics instantly, or at best prevent operation; reversed battery polarity is a fire and explosion hazard. Polarity is designed (string layout, cable identification), maintained through installation (consistent colour/identification, labelling at both ends), and verified by measurement before connection (Topic 5). The verification is cheap; the failure is not. Series strings add voltage only when connected positive-to-negative module by module; one reversed module in a string subtracts its voltage and becomes a load, heating under current — a fault detectable in string voltage checks: a 10-module string expected at 495 V open-circuit measuring about 396 V suggests one module reversed or bypassed (495 − 2 × 49.5 = 396 V).

**Connectors** must be matched pairs of the same manufacturer and series, fully latched, with cables supported so connectors carry no mechanical load and sit out of water (PV-016, Topic 7). A connector that is merely pushed together without latching can separate under thermal movement, drawing a DC arc. Crimped terminations, where used by professionals, require the correct die and tool for the lug and cable; a poor crimp is a resistor that heats under load: at 13 A, a joint resistance of 0.05 ohm dissipates I²R = 169 × 0.05 = 8.45 W in a small volume — enough to degrade insulation and start a fire over time. Good joints measure in milliohms: 0.002 ohm dissipates 0.34 W. Joint quality is invisible after assembly, hence process discipline and thermal inspection under load at commissioning.

**Protection and isolation.** DC isolators allow strings to be disconnected for maintenance; they must be rated for DC voltage and current, because DC arcs do not self-extinguish at current zero as AC arcs do. Fuses or breakers protect cables and equipment where design requires, sized to conductor and fault levels. Surge protection devices guard against lightning-induced transients where risk assessment requires. AC protection — breaker, residual-current device where specified — protects the grid-side circuit and people. Each device has a rating, a location and a reason in the design; a protection device of wrong type or rating is decoration.

**Earthing and bonding** connect exposed metalwork to earth so faults trip protection instead of leaving frames live, and control touch voltages. Continuity is measured, not assumed (Topic 5). Battery circuits add high fault currents: a 48 V LFP bank can deliver kiloamperes into a short circuit, so battery fusing close to the bank, correct cable sizing and insulated tools are professional essentials, and battery work is never improvised.

**The energised-array principle** governs all DC work: modules generate whenever illuminated. Covering modules reduces but does not guarantee elimination of voltage; disconnecting strings still leaves module-side conductors live. Qualified installers treat DC conductors as live, use rated insulated tools and PPE as risk assessment requires, and sequence connections to minimise exposure. Owners must never open DC enclosures, unplug module connectors or work on string wiring. The system's isolators and labelling exist so that emergency services and future electricians can make the installation as safe as its design allows, with the residual live-array hazard clearly signed.

**Identification.** Every string, isolator, inverter, battery and switchboard circuit is labelled to match the documentation: string numbers correspond to the string map, polarity is marked, DC voltage warnings are posted where standards require. Labelling is not bureaucracy; it is how a future worker knows which conductor is which before touching anything (Topic 8).

Cable identification deserves emphasis because it prevents errors that measurement later must catch. Conductors are identified by colour, numbering or labels at both ends, matching the single-line diagram and string map. String positive and negative home runs are distinguishable without tracing by hand along the roof. Battery cables, AC circuits and earth conductors follow identification conventions of the applicable standards. Identification is applied during installation, when identity is known, not reconstructed at commissioning by testing. Future workers rely on it before applying their own verification; wrong identification is therefore a latent hazard, worse than missing identification because it invites confident error.

Protection coordination is the design concept behind device selection: each fuse, breaker and RCD is chosen so faults disconnect at the nearest device, cables are protected against overload and short circuit, and people are protected against shock, without nuisance tripping in normal operation. Inverter internal protection, battery management limits and external devices must cooperate rather than conflict. Coordination calculations belong to the qualified designer using manufacturer data and current standards. Owners verify only that protection devices exist as documented, are labelled, and are never replaced with higher ratings to stop tripping — a tripping device is reporting a fault or a design error, and uprating it silences the messenger while energising the fault.

Connection quality is verified by process and inspection because it cannot be fully verified afterwards. Correct tools, dies, torque, connector matching, latch confirmation and support are witnessed or recorded during installation; thermal imaging and electrical testing at commissioning sample the result. This is why installer competence and supervision matter more than any single test: tests catch some defects, process prevents most. Owners should expect connection discipline to be described in procedures and visible in records, not asserted as craftsmanship beyond inspection.

> **Misconception:** "DC from solar panels is like a big battery — low voltage, safe to handle." A residential string commonly operates at 300–600 V DC and can sustain lethal shock and persistent arcs. Voltage, not the word "solar", determines hazard. Treat every illuminated string as live, and leave connection work to qualified professionals.

## Worked examples

**Example 1 — Reversed module signature.** Eight modules, Voc 49.5 V each: expected string Voc = 396 V. Measured 297 V. Difference = 99 V = 2 × 49.5 V, consistent with one module reversed (or two modules bypassed/shorted, distinguished by further professional testing). The string is not connected to the inverter until resolved.

**Example 2 — Joint heating.** String current 13.25 A. Joint resistance 0.03 ohm: dissipation = 13.25² × 0.03 = 5.3 W, concentrated in a connector body. At 0.003 ohm: 0.53 W. Thermal imaging under load at commissioning finds the first joint as a hot spot tens of degrees above neighbours.

**Example 3 — Battery fault current.** 48 V bank, internal plus cable resistance to a short circuit 0.01 ohm (illustrative): fault current = 48 / 0.01 = 4,800 A until protection operates. Battery fusing and cable rating are sized for this reality, not for the 60 A normal operating current.

## Exercises

1. Ten-module string, Voc 49.8 V each. Expected Voc. Measured 398 V. Interpretation?
2. Joint resistance 0.02 ohm at 13.25 A: dissipation. At 0.002 ohm?
3. Why must a DC isolator be DC-rated when an AC switch of the same voltage rating is available? Explain arc behaviour.
4. Battery 48 V, fault loop resistance 0.02 ohm. Fault current? Normal current at 3 kW through 93% inverter? Ratio?
5. A connector pair is from different manufacturers but physically mates. Why is this rejected?
6. List the identification/labelling a completed system should carry and the purpose of each.

## Solutions

1. Expected 498 V. Measured 398 V is 100 V low, about 2 × 49.8 V: consistent with one reversed module (or equivalent fault). Do not connect; professional fault-finding.
2. 13.25² × 0.02 = 3.5 W. At 0.002 ohm: 0.35 W. Tenfold resistance, tenfold heating.
3. AC current crosses zero 100–120 times per second, helping arcs extinguish; DC arcs sustain and erode or weld contacts, and can ignite surroundings. DC-rated devices have contact geometry, spacing and arc control designed for DC interruption at rated voltage/current.
4. Fault current = 48/0.02 = 2,400 A. Normal current = 3,000/(48 × 0.93) = 67 A. Ratio about 36. Protection must interrupt fault current, not merely carry load current.
5. Contact geometry, materials, sealing and temperature ratings are tested as a matched system; mixed pairs can have poor contact pressure and sealing, overheating under load and admitting water. Standards and manufacturers require matched pairs.
6. String identification and polarity at terminations; DC isolator labelling and live-array warnings; inverter and battery identification; switchboard circuit labelling; shutdown procedure signage where required. Purpose: safe isolation, fault-finding and emergency response by people who did not install the system.

## Essay prompts

1. Polarity, connectors and joint resistance: explain failure modes with numbers, and how design, process discipline and verification each contribute to prevention.
2. The energised-array principle: why PV DC is hazardous in daylight, how protection and isolation devices respond, and what owners must never do.
