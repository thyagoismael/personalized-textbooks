# Appendix: How each topic is used in engineering

Curiosity reading, not evaluated. One subsection per topic.

## A.1 Irradiance and insolation in plant monitoring

Every operating plant compares measured energy against measured insolation in the plane of the array. A pyranometer or reference cell on site gives daily H; the ratio of exported energy to rated power times H is the performance ratio, trended daily to detect soiling, faults and degradation. A plant whose PR falls from 0.82 to 0.76 over a dry month, then recovers after rain, is showing soiling, not failure. Contracts for large plants guarantee PR or specific yield with irradiance measured by calibrated instruments, because insolation is the one input neither party controls. The distinction between W/m² and kWh/m² is thus written into payment formulas.

Reference-cell and pyranometer calibration chains trace to world radiometric standards, and sensor soiling is itself monitored, because a dirty irradiance sensor mimics plant degradation. Performance-ratio guarantees specify sensor type, cleaning schedule and data filtering for exactly this reason. Energy accounting is only as honest as its irradiance measurement.

Data loggers record irradiance at one-minute or finer resolution in serious plants, allowing ramp analysis and exact energy accounting against metered export. Averaging intervals must match between resource and production data or performance ratio calculations bias systematically.

Contract language therefore defines the irradiance sensor, its cleaning, data completeness thresholds and filtering of invalid intervals. Without those definitions, performance-ratio guarantees are unenforceable, because each party can choose data handling that favours its case.

## A.2 Earth–Sun geometry in design software

Simulation tools compute declination, hour angle and sun position for every hour of a weather file, using the same spherical geometry as Topic 2 with small corrections for refraction and the equation of time. The extraterrestrial total H_0 and clearness index K_t are used inside satellite retrieval algorithms and in quality control of ground data: a measured GHI exceeding the extraterrestrial value for that hour is flagged as instrument error, since geometry sets an absolute ceiling. Seasonal geometry also sets maintenance windows and the expected shape of monthly production against which anomalies are judged.

Sun-position algorithms are also embedded in satellite retrieval, tracker controllers and shading software, all sharing the same spherical astronomy. Errors there are rare; convention errors by users — azimuth origin, time zone, magnetic north — remain common and expensive. Software validation includes known sun-position test cases.

Tracker backtracking, row-spacing design and bifacial rear-shading models all consume sun-position calculations hourly. A one-degree geometry error is negligible; a wrong azimuth convention is catastrophic and still occurs in hand calculations.

Design software validation suites include solstice and equinox sun positions at several latitudes. Users should still verify one hand calculation per project, since input errors in latitude sign or time zone survive software correctness.

## A.3 Air mass and spectrum in module testing

Module ratings are measured under solar simulators filtered to the AM1.5G spectrum, and spectral mismatch corrections are applied when the simulator spectrum differs from the reference or when a reference cell of different technology calibrates the test. Outdoor rating campaigns bin measurements by air mass and correct to AM1.5. For multi-junction concentrator cells, spectrum is a first-order design variable: subcell current matching is specified at a reference spectrum, and sites are compared partly by how often the direct spectrum stays near it. Spectral data also explain small seasonal yield deviations that pure irradiance models miss.

Concentrator photovoltaics lives entirely in this topic: only direct beam within a fraction of a degree can be focused, so DNI and spectrum decide site viability. High air mass, aerosols and humidity that merely tax flat-plate systems can disqualify concentrator sites outright.

Spectral correction factors in yield models, typically within a few percent annually, come from air-mass and water-vapour modelling. Ignoring them is acceptable for screening and visible in bankable estimates.

Altitude compounds the effect: high sites see stronger, bluer beam and lower air mass at equal geometry. Resource maps that ignore elevation misrank mountain and plateau sites against coastal ones.

## A.4 Sun path in layout and access planning

Sun-path diagrams remain the working tool for checking solar access in dense urban design, for placing arrays between roof obstructions, and for verifying that a proposed building does not shade an existing array. Drone surveys produce obstruction profiles automatically, but the acceptance test is still altitude against azimuth over the solstice and equinox paths. The solar window concept appears in building codes and solar-access easements, which protect a defined wedge of sky rather than a vague right to light. Tracker control algorithms are sun-path computation executed in real time, with backtracking added to avoid row shading at low altitude.

Urban planning uses sun-path analysis for daylighting, overshadowing disputes and solar-access protection. A proposed tower's shadow study is Topic 4 geometry with legal consequences. Rooftop array placement between vents and parapets is the same analysis at smaller scale.

Shadow studies for planning consent use the same altitude-azimuth profiles, with obstruction surveys by total station or drone. The output is hours of shading by month, directly comparable with design solar-window criteria.

Access planning for maintenance also uses shadow analysis in reverse: crane, scaffold and cleaning equipment must not chronically shade operating arrays during service windows.

## A.5 Tilt and azimuth in real roofs

Roof geometry usually dictates orientation, and the broad optimum is what makes rooftop photovoltaics viable on imperfect roofs. Installers routinely accept east or west planes at 10–20% annual penalty rather than building tilted frames that add wind load, cost and visual impact. East–west low-tilt systems dominate flat commercial roofs because packing density beats per-module optimum: more modules at slightly worse orientation produce more total energy from the same roof. Bifacial modules add the albedo term as a genuine yield lever, and ground-cover choices under utility arrays are now partly optical engineering.

Building-integrated photovoltaics accepts facade orientations with large cosine losses in exchange for replacing cladding material. The engineering comparison is then cost per square metre of facade, not peak efficiency. Vertical facades also produce relatively more in winter and mornings or evenings, sometimes matching load better than roof arrays.

East-west rooftop arrays trade peak output for flatter daily profiles and denser packing, often raising total roof energy despite lower per-module yield. Orientation decisions belong to roof-level optimisation, not module-level maxima.

Facade arrays further interact with building energy: modules shade the wall behind them, reducing cooling load while generating. Whole-building accounting can favour orientations that pure electrical yield would reject.

## A.6 Shading analysis in due diligence

Before financing, independent engineers model shading in 3D from surveyed geometry and require the loss figure in the yield report. Near-shading losses of 1–3% are normal; a design showing 8% invites redesign. Vegetation management plans specify tree heights for the life of the plant, because a hedge growing 30 cm per year becomes a shading structure within a decade. Module-level electronics are justified project by project from the shading model: where modelled shade loss exceeds a few percent on valuable roof area, optimisers or microinverters recover part of it and provide per-module monitoring that makes future shading visible.

Vegetation management contracts specify maximum hedge and tree heights near arrays for the plant lifetime, with trimming cycles priced into operations. Neighbouring development rights and solar-access easements are negotiated before construction, when they are cheap, rather than litigated after shading appears.

Cleaning and vegetation budgets are set from modelled shading and soiling losses, reviewed against measured performance. Spending follows quantified loss; unquantified shade is either ignored or over-treated.

Insurance and lender reviews examine shading assumptions explicitly, because optimistic shade treatment inflates yield in ways later operation cannot correct. Survey evidence accompanies the model.

## A.7 Peak sun hours in sizing and sales

PSH arithmetic is the language of first sizing everywhere: array kilowatts times PSH times performance ratio. Its danger is commercial, not mathematical — optimistic PSH or PR values inflate promised savings. Consumer-protection practice in several markets requires yield estimates to state resource source, orientation, shading and loss assumptions, precisely so PSH claims can be audited. Off-grid designers use worst-month PSH with autonomy calculations; grid designers use annual specific yield. Both are Topic 7 arithmetic with different months chosen, and confusing them is the classic sizing error.

Consumer proposals that quote savings from peak sun hours should show resource source, plane, performance ratio and tariff assumptions separately. Regulators and consumer bodies increasingly require standardised yield disclosure. The arithmetic is simple; the honesty is in the assumptions.

Tariff structure changes the value of peak sun hours by time of day: afternoon-weighted production may earn more under time-of-use prices. Yield in kilowatt-hours and revenue in currency are separate calculations sharing the same resource input.

Storage sizing consumes the same peak-sun-hour arithmetic in reverse: surplus energy above load, by month, determines charge opportunity. Annual averages hide seasonal surplus and deficit that storage cannot transfer.

## A.8 Resource data in project finance

Lenders size debt on P90 yield, so resource uncertainty converts directly into money: each additional percent of uncertainty reduces the energy that can be pledged to repay loans. That is why large projects fund ground measurement campaigns and measure-correlate-predict analysis to shrink satellite bias before financial close, and why data provenance appears in due-diligence reports. Long satellite records also underpin climate-risk assessment: whether a region's resource is trending, and how drought or smoke seasons correlate with demand. The cheapest kilowatt-hour is the one correctly predicted.

Resource uncertainty also affects storage and grid planning: correlated cloudy periods across a region determine firm capacity value of solar fleets. Long satellite records feed those correlation studies. A single site's P90 and a fleet's aggregate variability are different statistics from the same data.

Measure-correlate-predict campaigns for large projects shrink resource uncertainty before financing, directly improving debt terms. The cost of a year of ground measurement is recovered in financing margin when uncertainty falls by a few percent.

Climate trend analysis of long records informs whether historical resource remains a fair predictor for a 25-year asset. Lenders increasingly ask for that assessment alongside P50 and P90 figures.

