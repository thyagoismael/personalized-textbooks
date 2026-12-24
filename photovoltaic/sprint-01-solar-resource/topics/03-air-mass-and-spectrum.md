# Topic 3 — Air Mass and the Solar Spectrum

Sunlight reaching a panel has been filtered by the atmosphere, and the filtering depends on how much air the rays traverse. The **air mass**, AM, is the ratio of the actual path length through the atmosphere to the vertical path when the Sun is overhead. For zenith angles up to about 70°, AM ≈ 1/cos θ_z is adequate. Overhead Sun gives AM1; θ_z = 48.2° gives cos θ_z = 0.666 and AM1.5; θ_z = 60° gives AM2; θ_z = 75° gives AM ≈ 3.86, where the simple formula begins to overestimate because of Earth's curvature and refraction. AM0 denotes the extraterrestrial spectrum, used for space applications. AM1.5, corresponding to a Sun about 42° above the horizon, is the reference spectrum for terrestrial module ratings: standard test conditions specify 1000 W/m² with the AM1.5G spectrum, where G means global, beam plus diffuse.

The atmosphere removes energy by absorption and scattering. Ozone absorbs strongly in the ultraviolet below about 320 nm. Water vapour and carbon dioxide absorb in infrared bands, notably near 940, 1100, 1400 and 1900 nm. Rayleigh scattering by air molecules scales as 1/λ⁴, scattering short wavelengths far more than long ones; this is why the sky is blue, why the direct beam reddens as air mass grows, and why diffuse light is relatively rich in blue. Aerosols — dust, smoke, salt, pollution — add further scattering and absorption, described by aerosol optical depth. The combined effect is that clear-sky beam irradiance falls from about 1361 W/m² outside the atmosphere to roughly 900–1000 W/m² at AM1, about 850 W/m² at AM1.5 and perhaps 600 W/m² at AM3, with exact values depending on water vapour, aerosols and altitude. High-altitude sites, with less air above them, receive a stronger and bluer beam; this is one reason high plateaus and deserts dominate lists of the best solar resource.

The spectrum matters because a photovoltaic cell is not a bolometer: it converts only photons with energy above its band gap, and converts each such photon to at most roughly the band-gap energy of electrical work. Silicon, with a band gap of 1.12 eV, absorbs photons with wavelength shorter than about 1107 nm (from λ = hc/E, with hc ≈ 1240 eV·nm, so λ = 1240/1.12 ≈ 1107 nm). Photons longer than that pass through or become heat. Photons much shorter than that, say 400 nm (3.10 eV), still produce only one electron–hole pair; the excess 1.98 eV is lost as heat within picoseconds. The AM1.5G spectrum peaks in power per unit wavelength near 500 nm, and roughly half its power lies at wavelengths below 700 nm. Of the 1000 W/m² in AM1.5G, about 19% lies beyond silicon's 1107 nm cutoff and is unusable by a silicon cell, while thermalisation of short-wavelength photons wastes much of the rest. These two losses set the single-junction efficiency limit treated in PV-003.

Spectral variation through the day and year therefore changes module output at fixed irradiance. In the early morning and late afternoon, high air mass removes blue light from the beam, leaving a red-rich spectrum that silicon uses somewhat less efficiently per watt; the diffuse component, by contrast, is blue-rich. On cloudy days the spectrum is dominated by diffuse light and shifts blue. The resulting spectral mismatch for crystalline silicon is modest, typically within about ±3% of the AM1.5 rating over a year at a given site, but it is larger for technologies with different band gaps: amorphous silicon (gap about 1.7 eV) gains relatively under blue-rich diffuse light, while a low-gap cell gains under red-rich morning light. Tandem and multi-junction cells, which stack gaps to use more of the spectrum, are more sensitive still, because their series-connected subcells must generate matched currents and a spectral shift unbalances them.

For engineering estimates, three numbers carry most of the weight. First, the reference spectrum is a convention, not a promise: a module's nameplate wattage assumes AM1.5G at 1000 W/m², and real spectra will move output by a few percent either way. Second, air mass is a quick predictor of beam strength and colour: AM = 1/cos θ_z, with θ_z from latitude, declination and hour angle. At a site at φ = −15° at noon on an equinox, θ_z = 15°, AM ≈ 1.04, near the best case; at 9 a.m. solar time on the same day the hour angle is −45°, cos θ_z = cos φ cos δ cos ω = cos 15° × 1 × cos 45° ≈ 0.683, θ_z ≈ 46.9°, AM ≈ 1.46. Third, altitude and aerosol loading shift the resource at fixed geometry: a clean site at 2000 m may receive 10–20% more beam irradiance than a humid sea-level site at the same latitude, and smoke seasons can cut beam irradiance sharply while raising the diffuse fraction.

Diffuse fraction is the companion quantity: the share of GHI that is diffuse. On a clear day at noon it may be 10–15%; averaged over a clear day, 15–25%; under full overcast, 100% by definition, since no beam survives. The diffuse fraction decides how much orientation and tracking can help. A tracker or an optimally tilted fixed plane gains by facing the beam; if most light is diffuse, arriving from the whole sky, tilting gains little and can even lose, because a tilted plane sees less of the sky dome. Cloudy equatorial sites therefore favour low tilt angles, while clear arid sites reward precise orientation and, economically permitting, tracking. This coupling between spectrum, diffuse fraction and geometry is the physical basis of the tilt rules in Topic 5.

> **Misconception:** AM1.5 means the sunlight is 1.5 times stronger than normal. Air mass is a path-length ratio; larger air mass means more atmosphere traversed, weaker and redder beam light, and AM1.5 is simply the agreed reference condition for rating modules.

## Worked examples

1. **Air mass from zenith angle.** θ_z = 55°, cos 55° = 0.574, AM = 1/0.574 = 1.74.
2. **Cutoff wavelength.** A semiconductor has E_g = 1.42 eV (gallium arsenide). λ_max = 1240/1.42 ≈ 873 nm. Photons longer than 873 nm cannot be absorbed in a single-photon process.
3. **Thermalisation loss.** A 450 nm photon has energy 1240/450 = 2.76 eV. Absorbed in silicon (1.12 eV), at most 1.12 eV can appear as electrical potential energy; at least 1.64 eV, about 59% of the photon energy, becomes heat.

## Exercises

1. Find AM at θ_z = 0°, 41.4° and 66.4°. (cos 41.4° ≈ 0.75, cos 66.4° ≈ 0.40.)
2. Find the absorption cutoff wavelength for E_g = 1.70 eV and for E_g = 0.66 eV.
3. A 350 nm photon is absorbed in silicon (E_g = 1.12 eV). Find its energy and the minimum fraction lost to thermalisation.
4. At noon, GHI = 900 W/m² and DHI = 135 W/m². Find the diffuse fraction and, if θ_z = 20° (cos ≈ 0.940), the DNI.
5. Beam irradiance is 850 W/m² at AM1.5. Assuming each unit of air mass multiplies beam irradiance by 0.75, estimate beam irradiance at AM2.5 and AM0.5 under the same atmosphere.
6. Rayleigh scattering scales as 1/λ⁴. Compare scattering at 400 nm with that at 700 nm as a ratio.

## Solutions

1. AM = 1.00; 1/0.75 = 1.33; 1/0.40 = 2.50.
2. 1240/1.70 = 729 nm; 1240/0.66 = 1879 nm.
3. E = 1240/350 = 3.54 eV. Lost at least 3.54 − 1.12 = 2.42 eV, fraction 2.42/3.54 ≈ 0.68.
4. Diffuse fraction = 135/900 = 0.15. DNI = (900 − 135)/0.940 = 814 W/m².
5. AM2.5 is one more air mass: 850 × 0.75 = 638 W/m². AM0.5 is one less: 850/0.75 = 1133 W/m².
6. Ratio = (700/400)⁴ = 1.75⁴ ≈ 9.4. Blue light is scattered about nine times more strongly.

## Essay prompts

1. Explain why the direct beam reddens and weakens as air mass increases, why diffuse light is blue-rich, and how each effect bears on a silicon module's output per watt.
2. Two sites have equal annual GHI, one clear and arid, one cloudy and humid. Compare diffuse fraction, spectrum, and the value of tilting or tracking at each site.
