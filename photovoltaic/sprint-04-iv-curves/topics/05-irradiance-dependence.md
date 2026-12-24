# Topic 5 — Irradiance Dependence

Irradiance is the dominant variable in a module's operating life: it swings from zero to above 1000 W/m² daily, in seconds under broken cloud. The I–V curve responds in a characteristic pattern. Photocurrent I_L, and with it I_sc and I_mp, scale in direct proportion to irradiance. V_oc and V_mp move only logarithmically: per cell, ΔV_oc = nV_T ln(G_2/G_1), about 60 mV per decade at n = 1, 18 mV per halving. Fill factor is nearly constant through the mid-range, improving slightly as irradiance falls and series-resistance loss vanishes, then degrading at low irradiance where shunt and ideality losses grow. Power is therefore almost proportional to irradiance, with efficiency peaking somewhere in the 200–600 W/m² range for many modules and sagging at both extremes — at high irradiance from R_s and cell heating, at low from R_sh.

Numbers make the pattern concrete for a module with STC values V_oc = 49.7 V, I_sc = 13.9 A, P_mp = 570 W, 72 cells, n ≈ 1.05. At 500 W/m², same temperature: I_sc ≈ 6.95 A; ΔV_oc = −72 × 1.05 × 25.85 mV × ln 2 = −72 × 18.8 mV = −1.36 V, so V_oc ≈ 48.3 V. P_mp ≈ 570 × 0.5 × (48.3/49.7) × (FF correction near 1) ≈ 277 W, slightly less than half. At 200 W/m²: I_sc = 2.78 A, ΔV_oc = −72 × 27.1 mV × ln 5 = −3.14 V, V_oc ≈ 46.6 V, P_mp ≈ 570 × 0.2 × 0.937 ≈ 107 W before low-light FF loss. At 1200 W/m², possible under cloud-edge enhancement: I_sc = 16.7 A, V_oc rises about 0.36 V, P_mp approaches 690 W if temperature could be held — in practice the extra irradiance heats the cells and claws back several percent.

These scalings underpin translation of measurements to reference conditions. The standard correction (IEC 60891 procedures) adjusts measured current by irradiance ratio and temperature coefficient, and voltage by temperature coefficient, series-resistance term and logarithmic irradiance term. Field I–V tracing is meaningless without simultaneous irradiance measurement in the plane of the array and module temperature; a curve traced at 800 W/m² and 55 °C must be translated before comparison with datasheet STC values, and translation uncertainty grows as conditions depart from reference. Measurements below about 400 W/m² are generally avoided for acceptance testing because corrections and spectral mismatch dominate.

Spectrum couples to irradiance level. Low Sun means high air mass and red-rich beam; overcast means blue-rich diffuse. At equal broadband irradiance, silicon current differs by a few percent between these spectra (PV-001 Topic 3, PV-003 Topic 2). Reference cells with silicon spectral response absorb most of this error when measuring irradiance for silicon modules; broadband pyranometers do not, and the mismatch appears as apparent efficiency variation through the day. Yield models apply spectral corrections of order ±1–3% annually depending on climate and technology.

Dynamics matter at system level. Cloud-edge ramps can change irradiance by 500 W/m² in seconds; inverter trackers must follow the moving knee without oscillation, and grid codes limit ramp rates of exported power in some jurisdictions, requiring curtailment or storage. Module capacitance and cable inductance shape transient response but are second-order for energy. The energy accounting, however, is dominated by the steady scalings: annual yield is the integral of near-proportional power over the irradiance distribution, weighted by temperature correlation. Most annual energy arrives between 200 and 1000 W/m²; performance in that band, not at STC alone, decides yield. This is why low-light efficiency data and temperature coefficients belong in procurement alongside nameplate watts.

Bifacial modules add rear irradiance, typically 5–20% of front depending on albedo, height and geometry, scaling current by the same proportion with a bifaciality factor near 0.7–0.85 for the rear response. The irradiance-dependence rules apply to total effective irradiance; nameplate rating conventions for bifacial modules specify front irradiance and a stated rear contribution, and comparing bifacial and monofacial nameplates without that context misleads.

Irradiance distribution, not just total, determines which part of the curve family matters. A desert site delivers much energy near 800 to 1000 W/m², where series resistance and temperature tax output; a cloudy maritime site delivers much energy between 100 and 500 W/m², where shunt, ideality and spectral effects decide. Two modules equal at standard conditions can differ by several percent annually between those climates. Yield assessment therefore weights measured efficiency-versus-irradiance behaviour by the site distribution, and datasheets that publish relative efficiency at 200, 400, 600 and 800 W/m² enable that calculation. Nameplate-only comparison implicitly assumes all sites are the test laboratory.

Fast transients add a control dimension. Tracker algorithms perturb voltage and observe power; under rapidly changing irradiance the observation confounds tracker action with cloud movement, causing wrong-direction steps. Modern trackers use irradiance feed-forward, adaptive step sizes and periodic global sweeps. Grid codes may require ramp-rate limiting, curtailing the natural irradiance-driven output swings with storage or deliberate off-maximum operation. The cell physics of this topic — current proportional, voltage logarithmic — is the input every one of those control strategies must respect.

Bifacial and tracking systems reshape the irradiance distribution a module experiences, raising effective irradiance and shifting energy toward morning and afternoon. Their yield advantage is computed by integrating the same irradiance-dependent curve over a different distribution, with temperature correlation included. Comparing fixed, tracking and bifacial options on nameplate alone misses exactly the distribution effect that creates their value. Irradiance dependence is the bridge from module rating to site-specific energy.

> **Misconception:** Halving irradiance halves voltage and current alike, quartering power. Current halves, voltage falls by only about 18 mV per cell, and power slightly less than halves; the cell is a current source whose voltage is set logarithmically.

## Worked examples

1. **Half sun.** Module above at 500 W/m²: I_sc = 6.95 A, V_oc = 48.3 V, P_mp ≈ 277 W (computed in text).
2. **Voltage per decade.** 72 cells, n = 1.05: ΔV_oc per decade = 72 × 1.05 × 59.5 mV = 4.50 V. From 1000 to 100 W/m², V_oc falls about 4.5 V.
3. **Cloud edge.** Irradiance jumps 700 to 1150 W/m². Current ratio 1.64; a string at 9.7 A jumps to 15.9 A. Protection and inverter current limits must tolerate such excursions.

## Exercises

1. Module V_oc = 41.0 V (60 cells, n = 1.1), I_sc = 13.5 A at STC. Estimate V_oc and I_sc at 300 W/m², same temperature.
2. P_mp = 450 W at STC. Estimate P_mp at 600 W/m² including voltage correction for 60 cells, n = 1.05, V_oc(STC) = 41.0 V; ignore FF change.
3. At what irradiance does V_oc fall 2.0 V below STC for a 72-cell module, n = 1.05? (Per decade 4.50 V.)
4. Efficiency is 22.8% at 1000, 23.1% at 400 and 21.5% at 100 W/m². Explain the shape mechanistically.
5. A field curve at 750 W/m² shows I_sc = 10.2 A, module rated I_sc = 13.9 A at STC, cell temperature 50 °C (α_I = +0.04%/K). Translate I_sc to STC irradiance and judge.
6. Bifacial gain: rear irradiance 150 W/m², bifaciality 0.80, front 1000 W/m². Effective irradiance and approximate current gain.

## Solutions

1. I_sc = 13.5 × 0.3 = 4.05 A. ΔV_oc = 60 × 1.1 × 25.85 mV × ln(0.3) = 1.706 × (−1.204) = −2.05 V. V_oc ≈ 38.9 V.
2. ΔV_oc = 60 × 1.05 × 25.85 mV × ln 0.6 = 1.629 × (−0.511) = −0.83 V; voltage factor (41.0 − 0.83)/41.0 = 0.980. P_mp ≈ 450 × 0.6 × 0.980 = 265 W.
3. Decades = 2.0/4.50 = 0.444. G = 1000 × 10^(−0.444) = 1000 × 0.360 = 360 W/m².
4. Mid-range peak: falling irradiance removes I²R_s loss, raising FF; at low irradiance shunt leakage and ideality losses grow in relative terms; at full sun R_s and heating tax efficiency.
5. Temperature factor = 1 + 0.0004 × 25 = 1.010. I_sc(STC) ≈ 10.2/(0.75 × 1.010) = 13.5 A, about 3% below rating — within combined measurement uncertainty, not yet a fault verdict.
6. Effective G = 1000 + 0.80 × 150 = 1120 W/m². Current gain about 12%.

## Essay prompts

1. Derive the irradiance scalings of I_sc, V_oc, FF and efficiency, and explain the mid-range efficiency peak.
2. Field I–V translation to STC: what must be measured simultaneously, what corrections apply, and why low-irradiance acceptance tests are distrusted.
