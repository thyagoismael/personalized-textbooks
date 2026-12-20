# Topic 3 — Laser Types, Power, and Eye Safety

In a metal workshop in a small town, a fibre laser cuts steel plate. In a clinic, a pulsed laser removes a tattoo. In every phone, a laser diode or LED lights a camera sensor, and in the fibre under the street, laser diodes carry the internet. These devices share stimulated emission and almost nothing else: wavelengths from ultraviolet to far infrared, powers from microwatts to megawatts, sizes from a grain of sand to a building. Choosing a laser is choosing a gain medium, a pump, and a wavelength that the target material actually absorbs.

## The main families

**Gas lasers** use a discharge through a gas. Helium-neon, 633 nm, milliwatts, excellent beam quality, long coherence: the classic laboratory and alignment laser, now mostly replaced by diodes. Carbon dioxide, 10.6 µm, watts to tens of kilowatts: cutting and engraving wood, acrylic, and sheet metal, because many materials absorb strongly in the mid-infrared. Argon-ion and excimer lasers give blue, green, and ultraviolet; excimers at 193 nm reshape corneas in LASIK surgery because ultraviolet photons break molecular bonds cleanly with little heating.

**Solid-state lasers** use ions doped into crystals or glass. Nd:YAG emits 1064 nm, pulsed or continuous, for machining, rangefinding, and surgery; frequency doubling gives 532 nm green, Topic 7. Ruby at 694 nm is historically first and now niche. Titanium-sapphire tunes across roughly 700 to 1000 nm and mode-locks into femtosecond pulses for research and eye surgery.

**Semiconductor laser diodes** pass current through a p-n junction. Electrons and holes recombine in a thin active layer; cleaved crystal faces form the cavity mirrors. They are small, efficient, directly modulated by current, and made in wavelengths from violet 405 nm to infrared beyond 1550 nm. They power pointers, barcode scanners, optical drives, fibre transmitters, and, in arrays, the pumps for other lasers. **VCSELs** emit vertically from the wafer surface and dominate phone face-recognition illuminators and short data links.

**Fibre lasers** use rare-earth-doped optical fibre, usually ytterbium, as the gain medium, pumped by diodes. The fibre guides both pump and signal, gives excellent beam quality, high efficiency, and robust packaging. Kilowatts of output cut and weld steel in factories. Erbium-doped fibre amplifiers, close cousins, amplify 1550 nm telecom signals directly in the network, Topic 5.

Dye lasers, chemical lasers, and free-electron lasers exist for specialised tuning, military power, or research wavelengths. The pattern to remember: the gain medium sets the wavelength, the pump sets the power budget, and the cavity sets beam quality and pulse format.

## Power, intensity, and why focus matters

Laser usefulness usually depends on **intensity**, power per unit area, at the target. A 1 W beam spread over 1 cm² gives 1 W/cm², about ten times sunlight. Focused to a spot 50 µm across, area = π × (25 × 10⁻⁶ m)² ≈ 2.0 × 10⁻⁹ m², intensity = 1/2.0 × 10⁻⁹ = 5 × 10⁸ W/m² = 5 × 10⁴ W/cm². That vaporises material. Same laser, same power; focusing changed the outcome by concentrating energy faster than heat can conduct away. Cutting, welding, drilling, and marking all exploit this, with wavelength chosen for absorption: fibre lasers near 1 µm cut metals well, CO₂ at 10.6 µm cuts organics and acrylic, ultraviolet marks plastics with minimal heat.

For measurement, the reverse matters: low power, high coherence. Interferometers measure displacement to nanometres. Lidar times pulses to measure distance, Topic 8. Barcode scanners sweep a low-power spot and read reflected intensity. Spectroscopy uses narrow linewidth to probe specific molecular transitions. In each case the laser is a precision ruler or probe, not a torch.

Efficiency, called **wall-plug efficiency**, is optical output divided by electrical input. Laser diodes reach 30 to 60 percent. Fibre lasers reach 30 to 40 percent at system level. CO₂ lasers manage 10 to 20 percent. Helium-neon is below 0.1 percent, which is why it survives only where its beam quality justifies it. Waste heat must be removed; a 1 kW optical fibre laser may dump 2 kW of heat into cooling water. Thermal management, not optics, often sets the size and cost.

## Eye hazard and laser classes

The eye is a lens that focuses a collimated beam onto a retinal spot roughly 10 to 20 µm across. A 5 mW pointer beam 2 mm wide has intensity about 1600 W/m² at the cornea, comparable to sunlight. Focused by the eye, retinal intensity rises by a factor of order 10⁵, because the pupil area is about ten thousand times the focal spot area. That is why staring into a pointer can injure the retina while staring at a sunlit wall cannot. Wavelengths from about 400 to 1400 nm reach the retina, the **retinal hazard region**. Beyond 1400 nm, the cornea and lens absorb the light first; damage is still possible at high power, but the focusing amplification is absent. Ultraviolet damages cornea and lens photochemically.

Lasers are classified by hazard. **Class 1** is safe under normal use, including enclosed systems like optical drives. **Class 2** is low-power visible, where the blink reflex, about 0.25 s, protects you; pointers should be in this class, at most 1 mW. **Class 3R** is up to 5 mW visible: direct viewing is hazardous, diffuse reflections are generally safe. **Class 3B** can injure eyes directly and from specular reflections; viewing diffuse reflections is normally safe. **Class 4** injures eyes and skin, diffuse reflections included, and can start fires. Cheap imported pointers are frequently mislabelled and emit far more than stated, sometimes with invisible infrared leakage from badly filtered green pointers. Treat any unknown pointer as Class 3B until measured.

Rules that follow from the physics: never look into a beam or its specular reflection; terminate beams with matte blocks; remove watches and jewellery that reflect; use wavelength-rated eyewear with adequate optical density for Class 3B and 4 work; never aim at people, vehicles, or aircraft, which is also a crime in Brazil; and keep beams below or above eye level where possible. Invisible infrared beams demand extra discipline because there is no blink reflex and no visual warning.

> **Misconception:** "A 5 mW laser is harmless because 5 mW is a tiny power." Wrong. Hazard depends on intensity at the retina after the eye focuses the beam, not on total power alone. The same 5 mW from an LED spread over a wide angle is harmless; collimated into 2 mm and focused by the eye, it can burn retina.

## Choosing wavelength for the target

Absorption decides whether laser power does work or merely reflects. Polished copper and aluminium reflect most near-infrared light, which made them hard to weld with fibre lasers until higher intensities and beam shaping forced coupling; blue lasers near 450 nm are absorbed better by copper and are entering battery manufacturing for exactly this reason. Water absorbs strongly near 2.9 µm and at 10.6 µm, so those wavelengths cut tissue and wet materials with shallow penetration. Clear glass transmits visible and near-infrared, so marking inside glass uses nonlinear absorption at a focus, Topic 7, leaving the surface untouched.

The engineering habit to build is: ask what the target does at the candidate wavelength before asking how many watts are available. Reflectance, absorption depth, and thermal conduction together set the process window. A cheaper laser at the wrong wavelength is not cheaper; it is a heater for the wrong material, or a hazard with no product. Datasheets quote power prominently because power is easy to measure. Absorption spectra decide whether that power matters.

## Worked examples

**Example 1 — focused intensity.** A 20 W fibre laser focuses to a 40 µm diameter spot. Area = π × (20 × 10⁻⁶)² = 1.26 × 10⁻⁹ m². Intensity = 20/1.26 × 10⁻⁹ = 1.6 × 10¹⁰ W/m² = 1.6 × 10⁶ W/cm². That is cutting territory for steel with assist gas. Check units: watts per square metre, enormous because the denominator is tiny.

**Example 2 — pointer at distance.** A pointer diverges at 1.0 mrad. At 100 m, beam radius grows by 0.10 m, so spot diameter is about 0.20 m and area about 0.031 m². A 5 mW beam gives intensity 0.16 W/m², far below sunlight. The hazard is at close range and through optics like binoculars, which collect more power and refocus it. Distance and divergence are protection; lenses remove that protection.

**Example 3 — cooling load.** A laser system draws 3.0 kW electrical and emits 1.0 kW optical. Wall-plug efficiency = 33%. Waste heat = 2.0 kW, roughly a strong electric shower's worth of heat to remove continuously from a cabinet. If cooling fails, output drops or the device shuts down; thermal design is not optional.

## Calculation exercises

1. A 2 W beam is focused to 100 µm diameter. Find intensity in W/m² and W/cm².
2. A pointer emits 3 mW in a 1.5 mm diameter beam. Find corneal intensity, and compare with sunlight at about 1000 W/m².
3. A CO₂ laser outputs 100 W at 15% wall-plug efficiency. Find electrical input and waste heat.
4. A beam of divergence 0.50 mrad travels 2.0 km. Find spot radius growth and approximate spot area.
5. Eyewear has optical density 4 at the laser wavelength, transmitting 10⁻⁴ of incident power. A 2 W beam hits it. What power reaches the eye?
6. A laser diode needs 25 mA threshold current and then gives 0.80 mW per mA above threshold. Find output at 60 mA.
7. How long must a 10 W laser dwell on a spot to deliver 5.0 J? What energy density is that on a 1.0 mm diameter spot, in J/cm²?
8. A tattoo-removal pulse delivers 0.50 J in 5 ns onto 0.20 cm². Find peak power and fluence in J/cm².

## Essay prompts

1. A workshop must cut 6 mm steel and engrave wood signs. Argue for one laser type or two, using wavelength absorption, power, and efficiency.
2. Explain to a school director why a mislabelled 50 mW pointer sold as 5 mW is a serious hazard, using retinal focusing, not fear.
3. Laser diodes replaced helium-neon in most jobs but not all. State two properties where gas lasers still win and why.

## Solutions

1. Area = π × (50 × 10⁻⁶)² = 7.85 × 10⁻⁹ m². Intensity = 2/7.85 × 10⁻⁹ = 2.5 × 10⁸ W/m² = 2.5 × 10⁴ W/cm².
2. Area = π × (0.75 × 10⁻³)² = 1.77 × 10⁻⁶ m². Intensity = 0.003/1.77 × 10⁻⁶ = 1700 W/m², about 1.7 times sunlight at the cornea, before retinal focusing.
3. Input = 100/0.15 = 667 W. Waste heat = 567 W.
4. Radius growth = 0.50 × 10⁻³ × 2000 = 1.0 m. Area ≈ π × 1.0² = 3.1 m².
5. Transmitted = 2 × 10⁻⁴ W = 0.20 mW.
6. Above threshold: 35 mA × 0.80 mW/mA = 28 mW.
7. Time = 5.0/10 = 0.50 s. Spot area = π × (0.050 cm)² = 0.00785 cm². Fluence = 5.0/0.00785 = 640 J/cm².
8. Peak power = 0.50/5 × 10⁻⁹ = 1.0 × 10⁸ W. Fluence = 0.50/0.20 = 2.5 J/cm².

## Summary

Gas, solid-state, semiconductor, and fibre lasers cover wavelengths from ultraviolet to far infrared; the medium sets wavelength, the pump sets power, and the cavity sets beam quality. Usefulness tracks focused intensity and absorption at the target, while wall-plug efficiency sets cooling load. The eye focuses collimated beams by about 10⁵ in intensity, which is why milliwatt pointers are retinal hazards and why classes 1 to 4, eyewear, and beam discipline exist.

**What you can now do:** match laser families to jobs, compute focused intensity, efficiency, and cooling, and apply laser classes and eye-safety rules quantitatively.

Forward link: Topic 4 turns from generating light to guiding it. Optical fibres trap light by total internal reflection and carry it for kilometres.
