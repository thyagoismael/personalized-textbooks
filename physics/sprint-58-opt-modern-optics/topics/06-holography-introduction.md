# Topic 6 — Holography: Recording the Wavefront

A photograph records how bright light was at each point of a film. It throws away phase, and with it, depth: move your head and a photograph does not change. A hologram records brightness and phase together, by interference, and reconstructs the original wavefront so faithfully that moving your head reveals parallax, objects hide behind other objects, and a microscope focused on the reconstruction finds different planes sharp. Holography had to wait for the laser, because it needs coherence that ordinary light cannot supply.

## Recording: interference as storage

Split a laser beam into two parts. The **reference beam** goes directly to the recording medium, film or sensor. The **object beam** illuminates the object, scatters from it, and reaches the medium carrying the object's amplitude and phase at every point. Where the two beams overlap they interfere. The recorded intensity is:

$$ I = |R + O|² = |R|² + |O|² + R* O + R O* $$

R is the reference wave, O the object wave, and R* means complex conjugate. The cross terms R*O and RO* contain the object's phase information, encoded as fine interference fringes. The medium records only intensity, a real quantity, but the interference pattern has stored phase indirectly, the way a contour map stores height. This developed pattern is the **hologram**. It usually looks like meaningless grey swirls; the image is not visible in it directly, because the information is distributed across the whole plate. Cut a hologram in half and each half still reconstructs the whole scene, with reduced resolution and narrower viewing angle. That distributed storage is a genuine difference from photography.

Fringe spacing sets the recording resolution needed. Two beams crossing at angle θ produce fringes of spacing:

$$ Λ = λ / (2 sin(θ/2)) $$

For λ = 633 nm and θ = 30°, Λ = 633/(2 × sin 15°) = 633/0.518 = 1220 nm ≈ 1.2 µm, about 820 lines per millimetre. Photographic emulsions for holography resolve thousands of lines per millimetre, far finer than ordinary film. Electronic sensors, with pixel pitch of a few micrometres, can record only small crossing angles, which limits digital holography geometry. This resolution requirement is the main practical cost of the technique.

## Reconstruction

Shine the reference beam alone onto the developed hologram. The hologram acts as a complex diffraction grating. One diffracted order reproduces R*O multiplied by R, which simplifies to a term proportional to O itself: the original object wave, recreated in space. Your eye receives exactly the wave the object once scattered, so you see a three-dimensional image floating where the object was, the **virtual image**. Another order produces the conjugate wave, a **real image** that can be projected on a screen, with depth reversed. Gabor's original in-line geometry overlapped these images and limited usefulness; Leith and Upatnieks introduced the off-axis reference beam in the 1960s, separating the orders angularly. That, plus the laser, made practical holography.

Coherence requirements follow from Topic 2. Path difference between reference and object beams must stay well within the coherence length, or fringes wash out. During exposure, the apparatus must not move by more than a fraction of a wavelength, about 100 nm, or fringes blur. Hence optical tables on air springs, darkrooms, and patience. A table bump invisible to the eye destroys a hologram. Pulsed lasers freeze motion for recording living subjects, with exposures of nanoseconds.

## Kinds and uses

**Transmission holograms** are viewed with light passing through, usually laser light. **Reflection holograms** record with beams from opposite sides, creating fringe planes parallel to the surface that reflect only a narrow wavelength band by Bragg diffraction; these can be viewed in white light and appear on credit cards and security seals, though commercial embossed holograms are surface-relief copies, cheap to stamp, hard to forge well. **Rainbow holograms** sacrifice vertical parallax so white-light viewing works with horizontal parallax preserved.

Real applications are mostly measurement, not display. **Holographic interferometry** records an object, stresses or heats it, records again on the same plate, and the reconstructed waves interfere: fringes map deformation with sub-wavelength sensitivity, revealing cracks, vibration modes, and tyre defects. **Digital holography** records on a sensor and reconstructs numerically, giving quantitative phase maps for microscopy of living cells without staining. Holographic optical elements act as lenses and gratings that are light and cheap to replicate. Data storage research packs many holograms into one volume at different angles. Display holography remains limited by the enormous information content: a true hologram of a window-sized scene needs pixel pitches near a micrometre over the whole window, of order 10¹¹ pixels, far beyond current displays. What shops call holographic displays are usually Pepper's ghost illusions or light-field screens, not wavefront reconstruction.

> **Misconception:** "A hologram is a 3D photograph stored in the film, visible if you look closely." Wrong. The film stores an interference pattern, not an image. The image exists only when the pattern diffracts a suitable reference beam and rebuilds the object wavefront. No wavefront, no image.

## Volume holograms and Bragg selectivity

Thick recording media store fringes throughout a volume, not just on a surface. Such **volume holograms** reconstruct efficiently only near the recording geometry, a selectivity called Bragg matching: change the reconstruction angle or wavelength slightly and the contributions from different depths cancel. Selectivity sounds like a defect and is in fact a feature. Many holograms can be stored in the same volume at different angles or wavelengths and read out independently, the basis of holographic data storage research. Wavelength selectivity is what lets reflection holograms reconstruct in white light, reflecting only the recorded band.

The same principle runs fibre Bragg gratings, Topic 8, and volume holographic filters in astronomy and laser systems, where they notch out a laser line while transmitting nearby Raman-shifted light. Whenever a periodic index structure selects wavelength by constructive interference from many planes, Bragg's law is doing the work, whether the structure is a crystal, a hologram, or a grating written in fibre.

## Worked examples

**Example 1 — fringe spacing.** Beams cross at 60° with λ = 532 nm. Λ = 532/(2 × sin 30°) = 532/1.0 = 532 nm, about 1880 lines/mm. Doubling the angle from 30° to 60° roughly halved the spacing. Check the limit: beams crossing at 180°, counter-propagating as in reflection holography, give Λ = λ/2, the finest possible, about 266 nm here. That is why reflection holograms need the finest emulsions.

**Example 2 — sensor limit.** A camera has pixel pitch p = 3.0 µm. Fringes must span at least two pixels, so Λ must exceed 6.0 µm. With λ = 633 nm, sin(θ/2) = λ/(2Λ) = 633/(2 × 6000) = 0.0528, so θ/2 = 3.0° and θ = 6.1°. Digital holography with this sensor is confined to small angles, hence small objects and microscope geometries, unless magnification optics intervene.

**Example 3 — deformation fringes.** In double-exposure interferometry, surface displacement d along the viewing direction changes optical path by about 2d. Each fringe corresponds to path change λ, so d per fringe = λ/2 = 316 nm at 633 nm. Counting 20 fringes across a panel means 6.3 µm of deformation. Nanometre-scale measurement with a ruler and a laser: that is the engineering value.

## Calculation exercises

1. Find fringe spacing for λ = 633 nm and crossing angle 20°, and lines per millimetre.
2. A reflection hologram is recorded at 532 nm. Find fringe plane spacing inside emulsion of index 1.5, using λ/(2n).
3. A sensor has pixel pitch 2.2 µm. Find the maximum crossing angle at 532 nm, requiring Λ at least 2p.
4. Double-exposure interferometry at 633 nm shows 35 fringes. Find the displacement, assuming d = fringes × λ/2.
5. A hologram plate is 10 cm × 10 cm with 2000 lines/mm resolution. Estimate the number of resolvable spots, treating it as (lines across)².
6. Reference and object path lengths differ by 40 cm. What minimum coherence length and maximum linewidth, Δf = c/L_c, are needed?
7. During a 2 s exposure the table drifts at 20 nm/s. Total drift? Compare with λ/4 at 633 nm and judge the hologram.
8. An embossed security hologram diffracts green 550 nm at 30° from normal incidence, first order. Find grating spacing using d sin θ = λ.

## Essay prompts

1. Explain why holography needed the laser, identifying two separate coherence requirements, temporal and spatial, and what fails without each.
2. A cut hologram still shows the whole scene. Explain why, and what exactly is lost when you cut it smaller.
3. True holographic television is often promised and rarely delivered. Use pixel-pitch and information arguments to explain the obstacle, and distinguish it from light-field displays.

## Solutions

1. Λ = 633/(2 × sin 10°) = 633/0.347 = 1820 nm = 1.82 µm. Lines per mm = 1000/1.82 = 550.
2. Spacing = 532/(2 × 1.5) = 177 nm. These stacked planes Bragg-reflect a narrow band, enabling white-light viewing.
3. Λ minimum = 4.4 µm. sin(θ/2) = 532/(2 × 4400) = 0.0605, θ/2 = 3.47°, θ = 6.9°.
4. d = 35 × 316 nm = 11,060 nm ≈ 11 µm.
5. Lines across = 100 mm × 2000 = 200,000. Spots ≈ (2 × 10⁵)² = 4 × 10¹⁰. Forty billion resolvable elements on one plate: the information argument in numbers.
6. Coherence length must exceed 0.40 m, comfortably more in practice. Δf = c/L_c = 3.00 × 10⁸/0.40 = 750 MHz maximum linewidth.
7. Drift = 40 nm. λ/4 = 158 nm. Drift is well below the limit; fringes survive with modest contrast loss.
8. d = λ/sin θ = 550/0.50 = 1100 nm = 1.1 µm grating spacing.

## Summary

A hologram records the interference of reference and object beams, storing phase in fringe patterns of spacing λ/(2 sin(θ/2)). Illuminating it with the reference rebuilds the object wavefront, giving a true three-dimensional virtual image and a conjugate real image. Off-axis geometry separates the orders. Requirements are coherence, sub-wavelength stability, and recording resolution of thousands of lines per millimetre. Engineering value lies in interferometric measurement, digital phase microscopy, security elements, and optical components, not yet in display.

**What you can now do:** compute fringe spacing and resolution needs, sensor angle limits, and deformation from fringe counts, and explain recording and reconstruction.

Forward link: Topic 7 raises the intensity until matter responds nonlinearly: frequency doubling, self-focusing, and light controlling light.
