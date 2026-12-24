# Appendix — Engineering Notes for PV-015

## A.1 Specific yield as a sanity check

Specific yield, annual kWh per kWp, compresses PSH and PR into one comparable number: yield = PSH × PR × 365. At PSH 5.2 and PR 0.78, yield = 5.2 × 0.78 × 365 ≈ 1,480 kWh/kWp/year. Values roughly between 1,100 and 1,700 cover most fixed rooftop systems in sunny regions; a design claiming 2,000 kWh/kWp/year on a fixed roof implies PSH × PR = 5.48, demanding either exceptional resource or an unrealistic PR, and should be challenged. Conversely, a measured yield far below the design figure is the first symptom investigated at commissioning. Always ask which PSH period and which PR build-up produced a quoted yield; the single number hides both.

Specific yield also disciplines sales comparisons. Two quotations for the same roof quoting yields of 1,350 and 1,600 kWh/kWp/year differ by 19%; either resource data, shading assumptions or PR build-ups differ, and the owner should ask which. Yield should be stated with its PSH source, tilt, azimuth, shading factor and degradation treatment. A yield figure without those companions is marketing, not engineering, and commissioning verification later will expose the gap without explaining it.

Reviewers should recompute yield from stated inputs rather than accepting the headline. Agreement within a few percent confirms internal consistency; disagreement locates the hidden assumption. That simple audit, applied to every quotation, prevents most sizing disputes before contracts are signed and equipment ordered.

## A.2 Capacity factor

Capacity factor is average power divided by nameplate power. For the array above, average output is 1,480 kWh/year per kWp over 8,760 hours, i.e. 0.169 kW average per kWp, a capacity factor of 16.9%. Solar capacity factors of roughly 13–22% are normal for fixed systems; tracking raises them. The number matters when comparing technologies or when a newcomer expects a 5 kWp system to behave like a 5 kW generator running continuously — it delivers the energy of about 0.85 kW continuous. Sizing conversations go better when both parties state whether they mean peak power, average power, or daily energy.

Capacity factor clarifies grid interaction as well. A 5 kWp array with 17% capacity factor exports or self-consumes an average 0.85 kW, but its noon output may reach 4 kW and its night output is zero. Networks, inverters and batteries are sized for peaks and timing, while bills accumulate energy. Confusing average with peak undersizes equipment; confusing peak with average overstates energy. Every sizing conversation should label which quantity is being discussed, in kW or kWh, peak or average.

Reports should therefore carry units and averaging periods with every power figure. Peak kW, average kW and daily kWh answer different questions, and mixing them in one table without labels manufactures confusion that later looks like underperformance or overselling.

## A.3 Why modules are rounded up, and when not to

Rounding 5.6 modules up to 6 adds 7% energy at the marginal cost of one module, usually the cheapest energy in the system because mounting, inverter and labour are already paid. Rounding down saves that module and builds in a shortfall against the stated promise. Exceptions exist: a hard roof-area limit, an inverter current limit that one more module would breach in a single string, or a budget ceiling where the load promise is explicitly renegotiated. The rule is not "always round up" but "state the promise the rounded system actually keeps". A design document that shows required kWp, installed kWp and the resulting delivery makes the rounding decision auditable.

Rounding decisions interact with string design. Adding a module to a string raises cold Voc and may breach inverter limits; adding it as a separate string changes current and tracker allocation. The rounded design must be rechecked electrically, not merely counted. Similarly, rounding down to fit a string limit may be correct engineering where the alternative breaches voltage limits, provided the delivery promise is restated. Module count, string topology and promised energy are one decision recorded together.

Where rounding changes delivery materially, the owner approves the restated promise explicitly. Silence after a module-count change is not approval of a different energy outcome. The design basis revision records count, topology, delivery and price together so consent is informed.

## A.4 Temperature derating in numbers

Cell temperature on a still, sunny day commonly reaches ambient + 25–35 °C for roof-mounted modules with a small ventilation gap, less for ground-mount or well-ventilated structures. At a power coefficient of −0.38%/°C, cells at 60 °C lose 13.3% against rating; at 70 °C, 17.1%. This single factor explains most of the gap between nameplate arithmetic and measured noon power in hot climates, and it is why DC/AC ratios above 1.2 clip so little there. It also means module datasheets should be compared on temperature coefficient as well as efficiency: a module 0.4%/°C better than another gains about 1.4% energy at 35 °C above rating, every sunny day.

Temperature also affects voltage, hence string design and MPPT behaviour, not only power. Hot modules produce lower Vmp, which short strings and battery charging must accommodate; cold modules produce higher Voc, which equipment limits must withstand. The same coefficient family thus enters energy yield, inverter ratio and string length calculations. Designers who apply temperature correction in one place and forget it in another produce systems that underperform in summer or fail on the first cold bright morning.

Cell temperature estimation should state mounting and ventilation assumptions, because flush roof, tilted frame and ground mount produce different operating temperatures at the same ambient. Yield models that ignore mounting type import error exactly where hot-climate systems are most sensitive.

## A.5 Battery C-rate and usable power

C-rate is discharge power divided by nominal energy capacity: 2 kW from a 10 kWh bank is 0.2C, emptying it in about five hours at that rate. LFP banks commonly allow 0.5–1C continuous; lead-acid effective capacity falls noticeably above about 0.1–0.2C. Sizing must check both energy (kWh for the night) and power (kW and surge for the worst load) against C-rate and inverter limits. A bank adequate in kWh can still fail a pump start if its allowed discharge current is too low. Manufacturers state maximum continuous and peak discharge currents; the design compares worst-case battery current, load power divided by (voltage × inverter efficiency), against them with margin.

C-rate also governs charging. A bank charged too fast wastes energy as heat, stresses cells and may trip management limits; charged too slowly from an oversized array, it curtails solar energy that could have served loads. Charge current from the array, controller rating and battery acceptance must be matched across the state-of-charge range, because acceptance falls as the bank fills. Sizing checks maximum charge current at low state of charge and finishing behaviour near full, with manufacturer limits governing both.

Manufacturer charge and discharge limits, temperature derating and management-system settings are recorded at commissioning. Later behaviour is judged against those settings, and changes are made by qualified persons with records updated. Battery sizing is incomplete until operating limits are configured as designed.

## A.6 The cost structure of a small system

In a grid-connected rooftop system, modules are often only a third to a half of installed cost; inverter, mounting, cables, protection, labour, design and utility-connection process make up the rest. That structure is why marginal modules are cheap energy and why very small systems have high cost per kWp: fixed costs spread over fewer watts. In storage systems the battery dominates and recurs: over 20 years a bank may be replaced two or three times while modules persist. Lifetime cost comparisons must therefore separate one-time array costs from recurring storage costs, and state the replacement assumption. Generic teaching prices in this sprint are order-of-magnitude only; real designs use dated quotations.

Lifetime cost should include maintenance, insurance, monitoring, inverter replacement typically once in a system life, battery replacements where present, and eventual decommissioning or recycling costs. Omitting replacements flatters storage-heavy designs; omitting maintenance flatters all designs equally until failures arrive. A simple lifetime table with dated assumptions, even if approximate, prevents the commonest financial error: comparing purchase prices of systems with different recurring obligations. Sensitivity to energy price and discount rate should be shown where the decision is close.

Financial comparisons should state whether values are nominal or discounted, and over what horizon. A design winning on simple payback may lose on lifetime cost once replacements and discounting enter. Showing both views, with assumptions, lets owners choose knowingly rather than discover the difference later.

## A.7 Load growth and the expansion path

Household loads rarely stay fixed for 20 years: air conditioning, electric vehicles, home working and larger appliances all push consumption up, while efficient lighting and appliances push down. A design that exactly matches today's load will likely undershoot within a decade. Cheap hedges are reserved roof area, mounting layout that allows another row, conduit sized for more cable, and an inverter choice that either has headroom or is documented for replacement. Expensive hedges are a doubled battery bought today for a hypothetical load. The design basis should state assumed load growth, even if zero, so the owner knows which future the system was sized for.

Expansion hedges should be documented as physical provisions, not intentions. Reserved roof area appears on the layout drawing; conduit routes and switchboard capacity are sized or noted; inverter replacement or parallel operation path is stated; battery space and ventilation allow a second unit where relevant. If none of this was provided, the design basis says expansion requires redesign. Future owners and installers then plan from facts rather than discovering constraints after buying equipment.

Reserved expansion provisions should be protected during installation: layout must not consume reserved area for convenience, conduit routes must remain accessible, and documentation must show the provision. Expansion space quietly used for cable trays or storage is expansion space lost.

## A.8 Documenting assumptions

Every number in a sizing design rests on an assumption: load list, PSH source and period, each loss factor, degradation rate, DoD, autonomy target, unit costs and their date. Writing them down takes a paragraph and converts later arguments into measurements. Commissioning compares measured delivery with the design basis; a shortfall is then traced to the assumption that failed — resource, shading, soiling, load growth — rather than to the system in general. Undocumented designs cannot be verified, only believed. For a technology expected to operate unattended for decades, the design-basis paragraph is as much a part of the system as the modules.

Assumption records also protect designers. When measured performance differs from prediction, documented inputs show whether the design was wrong or the world changed: load grew, a tree grew, tariff rules changed, soiling exceeded the allowance. Without records, every shortfall looks like incompetence and every success like luck. Engineering accountability requires the paper trail that makes judgement possible, which is why the design-basis paragraph is a deliverable, not a courtesy.

Documented assumptions also make monitoring useful. Monthly production compared with design expectation, adjusted for season, reveals drift early. Without the baseline, monitoring graphs are entertainment; with it, they are verification continuing for the system's whole operating life.
