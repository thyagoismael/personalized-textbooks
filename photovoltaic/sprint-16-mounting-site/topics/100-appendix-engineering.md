# Appendix — Engineering Notes for PV-016

## A.1 Pressure coefficients and roof zones

Wind suction is not uniform over a roof. Flow separation at eaves, ridges, hips and corners creates zones of high suction, with coefficients that can reach −2.0 or beyond in small corner areas, while interior zones may see −0.7. Standards map these zones by roof geometry and building dimensions. Practical consequences: keep arrays back from edges where layout allows, expect fixing density or strength to increase near edges, and never extrapolate an interior fixing calculation to a corner module. The array also changes the flow: a tilted row creates its own separation and reattachment pattern, which is why manufacturer wind-tunnel-based design tables for specific mounting systems are valuable and why generic coefficients in this sprint are for magnitude awareness, not final design.

Zone maps also explain why identical arrays on different roof areas need different fixing density. Corner modules may need additional clamps or feet, shorter rail spans or higher-rated modules, while interior modules pass with standard spacing. Layout can exploit this by keeping modules out of the worst zones where area allows, trading a small capacity loss for structural margin. The layout drawing, wind-zone assessment and fixing schedule should agree with each other; disagreement among documents is a design defect to resolve before installation.

Fixing schedules should be checked against the layout drawing zone by zone before installation. If corner modules need stronger or denser fixings, materials and labour are planned rather than improvised on the roof. The hold-point inspection then verifies the schedule was followed where it matters most.

## A.2 Galvanic corrosion and material pairing

When two dissimilar metals touch in the presence of an electrolyte — rain, condensation, salt spray — the less noble metal corrodes preferentially. Aluminium rails with plain carbon-steel fasteners in coastal air are the classic PV example; stainless steel fasteners with aluminium are generally acceptable, and isolating pads separate incompatible pairs. Cut edges of galvanised steel, drilled holes and scratched coatings are initiation points. Design life of 25 years in a corrosive atmosphere requires specifying the whole material system — rail, clamp, bolt, washer, isolator — for the exposure category, not selecting each part by price. Inspection looks for white aluminium corrosion products, rust staining and loosened fixings, especially near the coast.

Corrosion inspection points are predictable: cut edges, drilled holes, clamp interfaces, feet near gutters where water lingers, and any place dissimilar metals meet. Photographs at installation establish the baseline; periodic professional inspection compares against it. Coastal and industrial atmospheres shorten inspection intervals. Owners contribute by reporting rust staining, white corrosion deposits or loosened components visible from the ground, without touching fixings. Early treatment of coating damage is cheap; section loss in structural members is not.

Material specifications should name exposure environment explicitly: inland, coastal, industrial or agricultural. A mounting system adequate inland may corrode rapidly in salt air. Procurement that records environment and specified materials prevents substitution with cheaper hardware unsuited to the site.

## A.3 Thermal expansion of rails

Aluminium expands about 23 × 10^(-6) per °C. A 10 m rail experiencing a 50 °C temperature swing changes length by 10 × 23 × 10^(-6) × 50 = 0.0115 m, about 12 mm. Long rail runs need expansion joints or slotted fixings as the manufacturer specifies; rigidly fixing a long rail at both ends converts thermal movement into bending, loosened clamps or cracked tiles. Module glass and frames expand less, which is why clamp positions and gaps between modules are specified rather than improvised. The same arithmetic applies to cable slack: routes need enough slack for movement without tension on connectors, but not loose loops that flap in wind and abrade.

Expansion joints also affect electrical bonding continuity: rail sections joined for thermal movement must maintain bonding where the design requires it, using listed jumpers or bonding splices. Cable slack must accommodate movement without tension or abrasion. These details illustrate a general principle: mechanical, electrical and thermal design interact at every joint. Manufacturer instructions for the specific mounting system integrate them; improvising joints from generic hardware breaks the integration and the warranty that depends on it.

Thermal movement should be visible in design drawings as joint locations and slotted fixings, not left to installer judgement. Long rails without planned movement will find their own relief through loosened clamps, bent rails or cracked covering, each more expensive than a joint.

## A.4 Soil and foundations for ground mounts

Ground-mount footings resist pull-out and overturning, and their capacity depends on soil: dense clay, loose sand, rock and saturated soil behave entirely differently. Options include driven steel posts, screw piles, concrete footings and ballast blocks. Screw piles install quickly with torque as an installation quality indicator and remove cleanly; concrete suits weak soils but needs excavation, curing time and eventual removal effort. A geotechnical indication — even simple test pits or pull tests on trial posts — prevents designing footings for soil that is not there. Frost heave, erosion, flooding and burrowing animals are site-specific checks. Foundation design is professional work; the survey records soil observations, slope, drainage and access for machinery.

Ground-mount sites also need access for foundation machinery, delivery vehicles and future maintenance, plus erosion control where runoff concentrates under drip lines. Vegetation management, fencing, security and neighbouring land use are operating commitments recorded at design. A ground array is a small industrial site in a landscape; planning it as only modules and posts invites drainage, access and neighbour problems that cost more to retrofit than to design. Survey records soil, slope, water and access together.

Foundation choice should record soil observations and verification method. Trial pits, pull tests or geotechnical advice, proportionate to system size, turn footing design from assumption into evidence. Records also guide future expansion or removal, when soil knowledge is needed again.

## A.5 Snow, hail and impact

In cold climates snow load adds downward pressure and sliding snow can damage gutters, lower rows and people below eaves; tilt, module load rating and snow guards enter design. Hail resistance is a module rating: standard modules are tested with ice balls of stated diameter and speed, and larger hail breaks glass regardless of mounting. In most of Brazil snow is not a design case and hail is occasional, but the method generalises: identify the location's environmental loads from the applicable standard — wind, rain, hail, seismic where relevant — and check module and structure ratings against them. Insurance terms sometimes specify hail or wind requirements; the design record should state the ratings relied upon.

Impact ratings interact with insurance and location. Hail-prone regions, falling branches, sports balls near ground arrays and vandalism exposure all argue for module ratings, setbacks, fencing or protective placement chosen deliberately. After a hail event, professional inspection looks for cracked glass and backsheets even where production seems normal, because microcracks and moisture ingress degrade modules over following years. Event-driven inspection belongs in the maintenance plan alongside scheduled inspection.

After severe hail, production monitoring may show step losses from cracked cells, but absence of immediate loss does not prove absence of damage. Professional inspection, and where warranted electroluminescence or insulation testing by specialists, protects warranty claims that depend on timely reporting.

## A.6 Vegetation, soiling and site management

Ground arrays create a managed landscape: grass under modules grows unevenly, shading lower edges if uncut; weeds climb structures; dry vegetation is a fire path to cables and junction boxes. Gravel beds, mowing regimes, grazing agreements and fire breaks are operating decisions made at design time, with access for machinery in row spacing. Rooftop equivalents are leaf accumulation under flush arrays, bird nesting and fouling, and blocked gutters. Soiling losses assumed in sizing (PV-015) presume a cleaning and vegetation regime; if nobody will ever clean or mow, the loss budget must say so. Site management is part of mounting design, not an afterthought for the owner to discover.

Cleaning regimes should be evidence-based. Soiling loss can be estimated by comparing production before and after rain or professional cleaning, corrected for irradiance. If measured soiling costs less than cleaning visits, rain is the cleaning regime and the loss budget should say so. If dust, pollen, bird fouling or industrial deposits cost several percent, scheduled professional cleaning or design changes — steeper tilt, perimeter mesh, vegetation control — earn their cost. Guessing either way wastes money or energy.

Vegetation and cleaning responsibilities should be assigned by name and season in the maintenance plan. Unassigned tasks are undone tasks, and soiling or shading losses then appear as mysterious underperformance. The design basis states who does what, how often, and what loss was assumed if they do not.

## A.7 Aesthetics, neighbours and permissions

Visible arrays affect neighbours through glare at low sun angles, appearance, and sometimes disputed shading or boundary issues. Anti-reflective module glass reduces glare greatly compared with plain glass, and layout choices — setbacks, alignment with roof edges, uniform module orientation — make installations look deliberate rather than accidental. Condominium rules, heritage overlays and municipal requirements may constrain placement, height or visibility; discovering them at survey stage is cheap, discovering them after installation is not. None of this changes the physics, but projects fail on permissions as surely as on wind load. The site record lists constraints and approvals needed, with responsibility assigned.

Glare assessment is occasionally required near roads, airports or sensitive neighbours. Module glass anti-reflective coatings, tilt and azimuth determine reflection geometry; low sun angles produce the strongest effects. Layout adjustments usually resolve concerns, but they must be identified at survey stage when moving rows is free. Permissions and neighbour relations are project risks with schedules attached; early engagement is cheaper than redesign after objection or removal after complaint.

Neighbour and permission constraints should be resolved before equipment purchase, because layout changes after purchase strand materials. Survey records constraints, approvals required and responsible parties with dates. A project delayed by permission is inconvenient; a project built in breach is a liability.

## A.8 Design life and inspection intervals

Mounting systems are expected to last the array's life, 25 years or more, with inspection rather than replacement. A sensible regime: visual inspection from the ground after severe storms; periodic professional inspection of fixings, corrosion, cable support and roof condition at intervals the manufacturer and standards suggest, commonly every few years; torque checks where specified; drainage and vegetation management seasonally. Inspection findings feed maintenance before small defects — a loosened clamp, abraded cable, blocked drain — become failures. The design documents should state inspection responsibilities and intervals at handover, because an uninspected 25-year structure is an assumption, not a plan.

Inspection records close the loop between design life and reality. Dated findings, photographs, torque or corrosion observations, drainage and vegetation actions, and rectification evidence accumulate into a maintenance history that supports warranty claims, insurance and resale. An array with twenty years of inspection records is a known asset; an array with none is an unknown structure carrying electrical hazards. The mounting design should state inspection access and intervals so history can accumulate safely.

Inspection access designed into the layout — paths, anchor points, row spacing — determines whether inspections happen safely or are deferred. Mounting design that cannot be inspected will not be inspected, and its design life becomes an assumption rather than a managed outcome.
