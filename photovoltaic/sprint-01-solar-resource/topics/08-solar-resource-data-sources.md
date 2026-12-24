# Topic 8 — Solar Resource Data Sources and Uncertainty

Design begins from data, and solar data come in four families with different strengths. **Ground measurements** from pyranometers and pyrheliometers are the reference standard: a well-maintained station measures GHI to within about ±2–3% annually, and DNI to similar accuracy, but stations are sparse, records have gaps, and a station 50 km away may sit in a different cloud regime, especially near coasts and mountains. **Satellite-derived data** estimate irradiance from geostationary imagery, using cloud indices calibrated against ground stations; they cover every site on Earth with hourly records spanning 15–25 years, at spatial resolutions of a few kilometres, with annual GHI uncertainty typically ±4–7% at a specific site. **Reanalysis and weather-model data** assimilate observations into atmospheric models and are useful where satellite records are short, generally with larger bias. **Atlas and map products** — national solar atlases, including Brazilian atlases published by research institutes — distil satellite or modelled data into monthly and annual mean maps, ideal for first screening and teaching, too coarse alone for final design.

What a designer actually needs is rarely a single annual mean. The standard product is a **typical meteorological year** (TMY): twelve months selected from different years of a long record so that their distributions of irradiance, temperature and wind represent the long-term climate, concatenated into one hourly year of 8760 values. Simulation software runs the system hour by hour through the TMY to produce monthly and annual yield, capturing the correlation between irradiance and temperature — hot bright hours tax the modules, cool bright hours reward them. TMY data answer "what does a typical year yield?" They deliberately do not answer "what is the worst week?", because typical months exclude extremes; off-grid autonomy design needs the full multi-year series or worst-sequence statistics, not a TMY. Using a TMY to size batteries for autonomy is a category error that produces systems failing in the first unusual rainy spell.

Uncertainty must be carried through the estimate, not appended as decoration. The main terms for annual yield at a specific site are: resource data uncertainty (±4–7% satellite, ±2–3% long ground record), transposition from horizontal to plane-of-array (±1–3% depending on model and tilt), soiling (1–5%, site- and maintenance-dependent), temperature and electrical model error (±1–2%), and interannual variability (±3–6% year to year, which is not an error but a spread of outcomes). Combined in quadrature, a careful pre-construction annual yield estimate carries a standard uncertainty of roughly ±5–8%; a back-of-envelope estimate from an atlas map may carry ±10–15%. Quoting yield to four significant figures from such inputs is false precision. The honest format is a central value with a range: "about 7300 kWh per year, plausibly 6800–7800", with P50/P90 language (Topic 7) where finance requires it.

Bias deserves separate attention because it does not average away. Satellite products can be biased at a site by persistent local effects: coastal fog belts, mountain cloud, urban aerosols, or bright surfaces confusing cloud detection. A short ground campaign — even a few months with a calibrated reference cell or pyranometer, correlated against the satellite record for the same period (measure-correlate-predict) — can detect and correct bias for large projects. For small rooftop systems the economics rarely justify a campaign; the defence is to use a reputable satellite product, compare two independent sources, and investigate discrepancies above about 5% rather than averaging blindly. Two sources agreeing within 3% raise confidence; two sources differing by 10% signal that one is wrong for that site, and the difference must be understood, not split.

Resolution in time matters as much as accuracy in total. Monthly mean daily insolation suffices for first sizing of grid-connected systems. Hourly data are needed when self-consumption, battery cycling, export limits or time-of-use tariffs make the hour of production valuable or worthless. Minute-scale variability matters for grid stability and for inverter clipping estimates at high DC/AC ratios. A common failure is to size a battery from monthly means: the battery lives and dies by sequences of days, and monthly means contain no sequence information. The data product must match the question: annual mean for revenue screening, TMY hourly for yield and self-consumption, multi-year daily or hourly series for autonomy and storage, sub-hourly for power-quality questions.

Brazilian context, in generic terms: the country spans equatorial to subtropical latitudes, with annual GHI roughly from 1400 kWh/m² in cloudier southern and coastal areas to over 2200 kWh/m² in the semi-arid interior, and a national solar atlas plus international satellite databases provide monthly means for any coordinate. Rainy-season cloudiness, not winter geometry, is often the binding constraint at low latitude: the worst month may be a wet summer month rather than the June solstice. Designers must therefore read the monthly profile rather than assume a northern-hemisphere seasonal shape. Latitude still sets tilt and sun path; climate sets which month is worst.

Finally, data provenance belongs in every report: source, version, coordinates, period of record, plane of the values, and whether temperature and wind accompany irradiance. A yield figure without provenance cannot be audited, reproduced or updated when better data arrive. The resource is the foundation of the whole design; every later sprint — cell physics, strings, sizing, economics — multiplies or divides by numbers that originate here.

Data records also have histories that matter. Satellite sensors change, retrieval algorithms are revised, and a record spliced from two algorithm versions can contain a step that looks like climate. Reputable providers document version changes and homogenise records; users should prefer a single consistent version over a longer spliced one. Ground stations drift when sensors degrade or are replaced without overlap calibration. Even coordinates matter: a data point extracted for a town centre may sit kilometres from a site across a ridge or coastline, in a different cloud regime. The professional habit is to record source, version, coordinates, period and plane with every resource figure, exactly as laboratory results record instrument and calibration, so that later discrepancies can be traced to data rather than argued from memory.

> **Misconception:** A satellite value read from a map is the site's exact resource, and more decimal places mean more truth. Satellite annual GHI at a point carries several percent uncertainty and possible local bias; honest estimates state a range and check two independent sources.

## Worked examples

1. **Combining uncertainties.** Resource ±5%, transposition ±2%, soiling ±2%, model ±1.5%, independent. Combined = √(25 + 4 + 4 + 2.25) = √35.25 ≈ 5.9%.
2. **Source discrepancy.** Source A gives annual GHI 1850 kWh/m², source B gives 1720. Difference relative to mean 1785: 130/1785 = 7.3% — above the 5% investigation threshold; do not simply average.
3. **Mean daily from annual.** Annual GHI 1980 kWh/m² gives 1980/365 = 5.42 kWh/m² per day, i.e. 5.42 PSH horizontal annual mean.

## Exercises

1. Combine independent uncertainties ±6%, ±3% and ±2% in quadrature.
2. Two sources give 1600 and 1690 kWh/m² annually. Find percentage difference relative to their mean and state whether it passes a 5% check.
3. Annual yield estimate 12,000 kWh with standard uncertainty 6%. Give an approximate ±1σ range.
4. A TMY is proposed for sizing a battery for five days of autonomy. Explain in two sentences why this is wrong and what data are needed.
5. Monthly PSH (horizontal): best month 6.1, worst month 3.9, annual mean 5.0. Find worst/annual ratio and the array oversizing factor it implies off-grid at fixed PR.
6. Ground station 40 km away has 12 years of data; satellite record at the site has 18 years. State one advantage and one risk of each.

## Solutions

1. √(36 + 9 + 4) = √49 = 7%.
2. Mean = 1645; difference 90; 90/1645 = 5.5%. It fails a 5% check and needs investigation.
3. 6% of 12,000 = 720. Range about 11,280–12,720 kWh.
4. A TMY is built from typical months and excludes extreme sequences, so it cannot show the multi-day low-insolation spells that drain a battery. Autonomy design needs the full multi-year daily/hourly series and worst-sequence statistics.
5. Ratio = 3.9/5.0 = 0.78. Oversizing factor = 1/0.78 = 1.28, i.e. about 28% more array than annual-mean sizing, before battery losses.
6. Ground: direct measurement, low bias, but 40 km away may have different cloud regime and record gaps. Satellite: at the exact site with long homogeneous record, but model-derived with several percent uncertainty and possible local bias.

## Essay prompts

1. Compare ground, satellite, reanalysis and atlas data for (a) screening a region, (b) designing a rooftop system, (c) financing a large plant. What changes with scale?
2. Build an uncertainty budget for annual yield at a site known only from an atlas map, and show how the quoted result should be formatted to avoid false precision.
