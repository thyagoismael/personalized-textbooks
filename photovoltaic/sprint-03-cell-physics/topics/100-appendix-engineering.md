# Appendix: How each topic is used in engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Absorption and band gap in product design

Band gap choice propagates into every downstream specification. Silicon's 1107 nm cutoff defines the spectral response that reference cells must match during factory flash testing; a mismatched reference spectrum misrates modules by percent-level amounts. Glass and encapsulant transmission in the ultraviolet decide how much blue light reaches the cell and how fast polymers degrade, so encapsulant formulations trade UV transmission (more current) against UV blocking (longer life). In building-integrated products, semi-transparent modules deliberately transmit part of the spectrum for daylighting, accepting current loss by design. Absorption depth sets wafer thickness targets: each 10 μm shaved from wafer thickness saves silicon cost but demands better light trapping to hold infrared current.

Ultraviolet content of the spectrum drives encapsulant and backsheet ageing, so glass and encapsulant UV cutoffs are reliability specifications. Indoor photovoltaics inverts the problem: LED spectra contain no infrared, favouring wide-gap cells whose absorption matches visible light exactly.

Light-management films and textured glass redirect photons into cells at favourable angles, recovering part of reflection and gap losses. Optical gains are verified by EQE and J_sc changes, not by appearance.

Encapsulant and glass selection therefore balances transmission today against degradation over decades. A percent gained optically and lost to yellowing within years is a poor trade that accelerated testing is meant to expose.

That is why optical specifications appear in module procurement alongside electrical ones, with transmission and degradation limits stated separately.

## A.2 Quantum efficiency in factories and failure analysis

EQE measurement is a production-line diagnostic: a falling blue response after a process change points at emitter or passivation, a falling infrared response at bulk lifetime or rear structure, before efficiency alone would reveal which. In the field, comparing a degraded module's EQE with its original separates encapsulant yellowing (blue loss) from cell degradation (broadband or infrared loss). Spectral responsivity data feed yield models that correct for spectrum variation between sites and seasons, worth a percent or two of predicted energy — significant at utility scale. Tandem development is steered by subcell EQE, since current matching is visible there directly.

Quantum-efficiency data also calibrate reference cells for factory testing, ensuring the simulator spectrum rates each technology fairly. Spectral mismatch correction factors are computed from EQE curves of test and reference devices. Without them, cross-technology comparisons drift by percent-level amounts.

Subcell EQE in tandem development reveals current-matching balance directly; the limiting subcell caps tandem current. Process changes are judged by which EQE plateau moves.

Reference-cell calibration for each technology prevents systematic misrating when simulator spectra differ from AM1.5G. Spectral mismatch factors are computed, documented and audited in certified laboratories.

EQE curves archived with cell lots allow later field behaviour to be traced to production characteristics rather than debated from memory.

## A.3 Recombination control in manufacturing

Lifetime measurement by photoconductance decay gates wafer acceptance: ingots are mapped, and low-lifetime regions are downgraded or rejected before expensive processing. Hydrogen passivation, gettering and firing profiles are tuned against lifetime and implied V_oc measurements on test structures. Electroluminescence imaging at module end-of-line finds cracks and shunts — recombination and resistance defects made visible. The industry's efficiency roadmap is largely a recombination roadmap: passivated contacts, selective emitters and back-contact architectures each remove a J_0 term, and their adoption order follows cost per millivolt gained.

Gettering, hydrogenation and passivation process steps are tuned on lifetime test structures before production commitment. Ingot quality mapping assigns wafers to product tiers by measured lifetime. Recombination engineering is thus both research frontier and daily factory control.

Hydrogen passivation and gettering steps are monitored by lifetime mapping across production lots. Drift in median lifetime precedes efficiency drift and triggers process correction early.

Process control charts on lifetime and implied voltage detect drift before finished-cell efficiency moves. Early detection saves wafers, chemicals and line time across gigawatt-scale production.

Lifetime data therefore accompany wafer shipments as quality evidence, not merely as research results.

## A.4 Short-circuit current in system ratings

Module I_sc sets the current ratings of everything downstream: string fuses, combiner boxes, cable sizes, inverter maximum input current per tracker. The move to 210 mm wafers raised module currents toward 18 A and forced redesign of connectors and inverter inputs; half-cut and third-cut cells exist partly to manage I²R losses from these currents. Reference cells for plant monitoring are calibrated I_sc devices. Protection design uses I_sc with a safety factor (commonly 1.25) for conductor ampacity, because irradiance can exceed 1000 W/m² under cloud-edge enhancement and current follows it linearly.

Connector, cable and inverter current ratings have repeatedly lagged cell format growth, forcing redesign cycles. System designers check module I_sc against every downstream rating, including fuse and combiner limits, rather than assuming compatibility from wattage alone.

Fuse, connector and inverter current ratings form a chain set by I_sc under maximum irradiance, including cloud-edge enhancement. Every link is checked; the weakest rating bounds the design.

Downstream ratings are checked as a chain from cell current to inverter input. A single undersized connector or fuse rating bounds an otherwise sound design and creates a heating risk.

Rating chains are verified at design review, link by link, from module current to inverter input.

## A.5 Open-circuit voltage in string design

String length is set by cold-temperature V_oc against inverter maximum voltage: a string whose V_oc at 25 °C is 900 V can exceed 1000 V on a cold bright morning, destroying equipment or voiding warranties. Designers compute worst-case V_oc at the site's record low temperature with the module's voltage coefficient. V_oc measurement is also the first field diagnostic: a string missing one module's worth of voltage has a bypassed or disconnected module; uniformly low V_oc at known irradiance and temperature indicates degradation. The logarithmic light dependence must be corrected before any such conclusion.

Cold-climate string design is V_oc engineering: record low temperatures with bright dawn irradiance set maximum voltage. Inverter overvoltage failures on cold mornings are design errors, not weather accidents, and are preventable by coefficient arithmetic at design stage.

Module voltage classes follow cell V_oc and count; higher-voltage cells reduce series count or raise string voltage. System design inherits cell-level recombination progress as electrical architecture options.

String-length calculations convert cell voltage progress into system savings: fewer modules per string for equal voltage, or longer strings and less copper. Passivation pays beyond the cell datasheet.

Voltage progress at cell level repeatedly rewrites module and string architecture; system design must track it.

## A.6 Fill factor in quality and diagnostics

Fill factor separates resistive from recombination losses in production binning and warranty claims. A module whose FF falls while V_oc and I_sc hold has developed series resistance — corroded interconnects, cracked cells, failed solder joints — visible in thermography as hot spots. Inverter maximum-power tracking efficiency is specified against the knee shape FF describes. In research, pseudo-fill-factor from Suns–V_oc versus measured FF quantifies exactly how much metallisation improvement remains available, guiding finger and busbar design.

Fill-factor trending in fleet monitoring separates resistive degradation from soiling and recombination losses. A falling FF with stable endpoints directs maintenance to interconnects and connectors. The parameter is a diagnostic, not merely a rating.

Pseudo-fill-factor from Suns-V_oc separates metallisation loss from recombination loss in development. The gap between pseudo and measured FF prices the remaining resistance work in efficiency points.

Development targets are set in fill-factor points with assigned mechanisms: resistance, ideality, or voltage ceiling. Unassigned targets produce effort without direction; assigned targets produce process changes that can be verified.

Fill-factor budgets assign every tenth of a point to a mechanism before process work begins.

## A.7 Loss budgets in research and procurement

Loss analysis directs research funding: when spectral losses dominate, tandems; when recombination dominates, passivation; when resistance dominates, metallisation. Procurement uses the same budget in reverse, asking vendors to substantiate efficiency claims mechanism by mechanism. Insurance and warranty engineering use degradation loss budgets to price 25-year performance guarantees. At system level, loss budgets (temperature, soiling, inverter, wiring, mismatch) convert nameplate into expected yield and are the auditable core of any serious proposal; a proposal without a loss budget is a claim without evidence.

Loss budgets structure research roadmaps and vendor claims alike. A claimed efficiency gain should identify which budget line it reduces and by how much. Claims without a budget line are marketing; claims with one can be tested.

Degradation budgets in warranty negotiations assign rates to mechanisms — optical, resistive, recombination — with test evidence for each. Undifferentiated degradation claims cannot be priced or insured rationally.

Warranty pricing uses mechanism-specific degradation rates with test evidence. Fleet data then validates or revises those rates, feeding the next generation of product and contract design.

Mechanism-specific degradation rates make warranty reserves calculable instead of speculative.

## A.8 Limits and technologies in strategy

Detailed-balance limits tell investors which claims are physics and which are marketing. Tandem commercialisation timelines, perovskite stability programmes and silicon roadmap extensions are all bets placed relative to known limits and degradation behaviour. Technology selection for a plant mixes efficiency with temperature coefficient, degradation rate, supply-chain risk and recycling obligations — cadmium telluride's closed-loop recycling and silicon's silver consumption are engineering constraints, not footnotes. Indoor and low-light products invert the usual criteria, favouring wide-gap materials whose voltage holds up under dim artificial spectra. Knowing the limit structure keeps each application matched to its physics.

Technology strategy weighs supply chains: silver, tellurium, indium and polysilicon availability constrain scaling as surely as efficiency. Recycling and material substitution research follows the same loss-and-limit logic applied to atoms instead of photons.

Material abundance and recycling — silver, tellurium, indium, silicon — constrain technology scaling alongside efficiency. Circular-economy design increasingly enters procurement criteria for large fleets.

Recycling and material-recovery processes are designed alongside cell architecture, because bonded laminates and scarce elements determine end-of-life cost. Circularity is becoming a specification, not an afterthought.

Material strategy and efficiency strategy are planned together, because scaling fails on whichever runs out first.

