# Topic 5 — Rayleigh Criterion and the Meaning of Resolution

Two headlights on a road outside an equatorial town at night start as one glow. As the car approaches, the glow splits into two. Nothing about the headlights changed. Your eye's aperture and the angular separation crossed a threshold. Two stars in a double-star system, two lines in a spectrum, two bacteria under a microscope: the same question recurs. When are two things resolved, meaning seen as two, and when have their diffraction patterns merged into one blob that no amount of magnification can split?

## Point spread function

Every imaging system turns a point into a blob. The blob shape is the **point spread function**, PSF. For a perfect circular aperture, the PSF is the Airy pattern of Topic 2: central disc radius θ₁ = 1.22 λ ÷ D, faint rings. For a slit aperture, the PSF is the sinc-squared pattern of Topic 1. For a real system with aberrations, atmosphere, or motion blur, the PSF is wider. Resolution talk without a PSF is hand-waving. State the PSF, then state the criterion.

Two point sources, incoherent with each other as stars or headlights are, produce two PSFs added in intensity. If separation is large, two peaks with a deep valley between. If separation shrinks, valley fills. At some point one peak remains. The question is where to draw the line, and the honest answer is: by a stated convention, backed by what the eye or algorithm can detect.

## Rayleigh criterion

The **Rayleigh criterion** states two point sources are just resolved when the central maximum of one falls on the first minimum of the other. For a circular aperture, that separation angle is:

$$ θ_R = 1.22 λ ÷ D $$

For a slit or rectangular aperture of width a, the corresponding result is θ_R = λ ÷ a, without the 1.22. At Rayleigh separation, the combined intensity shows a dip of about 26% between peaks for circular apertures, clearly visible. Closer than that, dip shrinks; at half Rayleigh separation there is essentially one peak. Rayleigh is not a law of nature. It is a useful convention marking where separation becomes hard. With high signal-to-noise and a known PSF, fitting can estimate separations below Rayleigh, as in super-resolution microscopy, Topic 7. With low light and noise, even Rayleigh separation may be invisible. Criterion plus conditions, always.

Check with the eye: pupil D = 2.0 mm in bright light, λ = 550 nm, θ_R ≈ 69 arcseconds ≈ 1.15 arcminutes. Eye-chart 20/20 vision corresponds to about 1 arcminute detail. Agreement is not coincidence. The eye is a well-matched instrument: retinal sampling roughly matches diffraction blur in good light. Bigger pupil at night, D = 6 mm, gives θ_R ≈ 23 arcseconds on paper, but retinal rod sampling and aberrations prevent realising it. Diffraction limit is a ceiling, not a promise.

## Linear resolution at a distance

Angular resolution becomes linear resolution at distance L: smallest separable spacing s ≈ L θ_R. Headlights 1.4 m apart, eye θ_R = 3.36 × 10^-4 rad: resolved within L = s ÷ θ_R = 1.4 ÷ 3.36 × 10^-4 ≈ 4200 m, about 4.2 km, ignoring glare, atmosphere, and contrast. Real recognition is shorter. The calculation gives the diffraction ceiling, then reality negotiates down.

For a microscope, object distance is tiny and angles are huge, so linear form changes. Topic 7 derives s ≈ 0.61 λ ÷ NA. Note 0.61 is 1.22 ÷ 2: same Rayleigh idea, different geometry. For a telescope looking at the Moon, L = 384400 km, D = 200 mm, θ_R = 3.36 × 10^-6 rad, s ≈ 1.3 km. Craters smaller than about a kilometre merge in a perfect 200 mm telescope, before atmosphere. Hubble, D = 2.4 m, s ≈ 110 m at the Moon. Numbers like these kill vague claims about reading licence plates from orbit. Aperture and distance decide; wishful thinking does not.

## Magnification is not resolution

**Magnification** enlarges the image. **Resolution** is smallest detail present in the image. Enlarging beyond the point where diffraction blur is comfortably visible is **empty magnification**: bigger blob, no new detail. A cheap microscope advertising 2000× with a low-quality objective is selling empty magnification. A telescope at 400× on a night of poor seeing shows a larger, dimmer, shakier blur than at 150×.

Useful magnification rule of thumb for telescopes: maximum useful about 2× per millimetre of aperture, so 200 mm gives about 400× under excellent conditions, often less. For microscopes, useful total magnification is roughly 500 to 1000 times numerical aperture. NA = 1.4 gives 700× to 1400×. Beyond that, empty. These rules encode Rayleigh plus eye resolution: magnify until Airy disc is a few arcminutes apparent, then stop.

Digital zoom is empty magnification in pure form: cropping and interpolating pixels. It can help framing and visibility. It creates no detail the PSF and sampling did not capture. Sharpening algorithms can increase contrast at edges and, with priors, hallucinate plausible detail. Hallucinated detail is not measured detail. In engineering and evidence, that distinction is absolute.

## Contrast, noise, and other criteria

Rayleigh assumes equal-brightness points, good contrast, low noise. A faint companion star next to a bright one is harder: it sits in the bright star's rings. Coronagraphs block the bright core to reveal faint neighbours, an extreme contrast problem: Earth next to the Sun is about 10^10 times fainter in visible light. Resolution there is contrast-limited, not angle-limited alone.

Other criteria exist. Sparrow criterion: separation where dip just vanishes, about 0.94 λ ÷ D for circular apertures, tighter than Rayleigh. Dawes limit: empirical double-star limit for telescopes, about 116 ÷ D_mm arcseconds, close to Rayleigh's 138 ÷ D_mm at 550 nm. In spectroscopy, Rayleigh-style criterion gave R = m N. In imaging sensors, sampling and modulation transfer function, MTF, describe contrast versus spatial frequency. The pattern: every field states a criterion, and comparisons without matching criteria are meaningless.

Spatial frequency language helps: detail of spacing s corresponds to frequency 1 ÷ s. Diffraction imposes a cutoff frequency; for incoherent imaging through circular aperture, cutoff is D ÷ (λ f) cycles per metre on the sensor, equivalently 2 NA ÷ λ in microscopy. Beyond cutoff, contrast transfer is zero. No deconvolution recovers frequencies that never arrived, except by adding assumptions. Information first, processing second.

> **Misconception:** "If I magnify enough, or buy enough megapixels, I will eventually see finer detail." Wrong. Magnification and pixel count sample the PSF; they do not shrink it. Once Airy disc spans several pixels and apparent size exceeds eye resolution, more magnification or pixels add cost, noise, and file size. Finer detail needs larger aperture, shorter wavelength, closer distance, or a different method such as interferometry or near-field techniques.

## Worked examples

**Example 1 — double star.** Two stars separated by 1.0 arcsecond. λ = 550 nm. Minimum D by Rayleigh: θ_R = 1.0 arcsecond = 4.85 × 10^-6 rad. D = 1.22 λ ÷ θ_R. Numerator: 1.22 × 550 × 10^-9 = 6.71 × 10^-7 m. Divide by 4.85 × 10^-6: D = 0.138 m = 138 mm. Check Dawes: 116 ÷ 138 ≈ 0.84 arcseconds, similar. So a 150 mm telescope resolves it in perfect conditions; atmosphere may still prevent it.

**Example 2 — licence plate from orbit.** Plate characters need detail s = 0.02 m from L = 500 km. θ = s ÷ L = 4.0 × 10^-8 rad. D = 1.22 × 550 × 10^-9 ÷ 4.0 × 10^-8 ≈ 16.8 m. A 17 m mirror in orbit, diffraction alone, before atmosphere and motion. Claims of reading plates from satellites fail this arithmetic. Imaging vehicles, yes. Reading plates, no.

**Example 3 — empty magnification.** Microscope objective NA = 0.65. Useful magnification up to about 1000 × 0.65 = 650×. A setup giving 2000× total is about three times into empty magnification. Detail limit s ≈ 0.61 × 550 nm ÷ 0.65 ≈ 516 nm regardless. Bigger image, same 516 nm floor.

## Calculation exercises

1. θ_R in arcseconds for D = 80 mm, 200 mm, and 1.0 m at λ = 550 nm.
2. Headlights 1.6 m apart, eye pupil 2.5 mm. Diffraction-limited resolution distance at λ = 550 nm?
3. Two points 2.0 mm apart at L = 10 m. What D resolves them at λ = 550 nm by Rayleigh?
4. Camera lens D = 40 mm. θ_R at 550 nm? Smallest detail at 100 m?
5. Slit aperture a = 0.50 mm versus circular D = 0.50 mm: compare θ_R at 600 nm and explain the factor.
6. Telescope D = 250 mm. Maximum useful magnification by 2× per mm rule? Dawes limit?
7. Detail s = 1.0 μm at microscope, λ = 550 nm. What NA is needed by s = 0.61 λ ÷ NA?
8. Sensor cutoff: D = 25 mm, f = 50 mm, λ = 550 nm. Cutoff frequency D ÷ (λ f) in cycles per mm? Pixel pitch needed to sample it?

## Essay prompts

1. Rayleigh is a convention, not a law. Defend using it anyway in instrument specifications, and state conditions under which sub-Rayleigh claims can be legitimate.
2. Explain empty magnification to a buyer comparing a 2000× toy microscope and a 600× laboratory microscope. Use NA and PSF, not brand loyalty.
3. A vendor claims a small camera resolves 1 cm detail from 10 km. Test the claim with Rayleigh, list every assumption you made, and state what aperture would make it true.

## Solutions

1. θ_R = 1.22 × 550 × 10^-9 ÷ D. D = 80 mm: 8.39 × 10^-6 rad ≈ 1.73 arcseconds. D = 200 mm: ≈ 0.69 arcseconds. D = 1.0 m: ≈ 0.138 arcseconds.
2. θ_R = 1.22 × 550 × 10^-9 ÷ 2.5 × 10^-3 = 2.68 × 10^-4 rad. L = 1.6 ÷ 2.68 × 10^-4 ≈ 6000 m = 6.0 km, diffraction ceiling only.
3. θ = 2.0 × 10^-3 ÷ 10 = 2.0 × 10^-4 rad. D = 6.71 × 10^-7 ÷ 2.0 × 10^-4 = 3.4 × 10^-3 m = 3.4 mm. Eye-scale aperture suffices at that distance.
4. θ_R = 6.71 × 10^-7 ÷ 0.040 = 1.68 × 10^-5 rad. s = 100 × 1.68 × 10^-5 = 1.7 × 10^-3 m = 1.7 mm.
5. Slit: λ ÷ a = 600 × 10^-9 ÷ 5.0 × 10^-4 = 1.20 × 10^-3 rad. Circular: 1.22 λ ÷ D = 1.46 × 10^-3 rad. Factor 1.22 is disc geometry versus slit geometry.
6. Maximum useful ≈ 500×. Dawes: 116 ÷ 250 ≈ 0.46 arcseconds. Rayleigh: 138 ÷ 250 ≈ 0.55 arcseconds.
7. NA = 0.61 × 550 nm ÷ 1000 nm = 0.34. A modest objective suffices for 1 μm detail.
8. Cutoff = 0.025 ÷ (550 × 10^-9 × 0.050) = 0.025 ÷ 2.75 × 10^-8 = 9.1 × 10^5 cycles per m = 910 cycles per mm. Nyquist pixel pitch at most half period: period = 1 ÷ 910 mm = 1.1 μm, pitch ≤ 0.55 μm. Real sensors do not sample full diffraction cutoff at f/2; they do not need to for most scenes.

## Summary

Resolution is governed by the point spread function. Rayleigh criterion places just-resolved separation at θ_R = 1.22 λ ÷ D for circular apertures, λ ÷ a for slits, with about a 26% dip between peaks. Linear detail is s ≈ L θ_R. Magnification beyond matching PSF to eye or detector is empty magnification. Contrast, noise, sampling, and stated criterion all qualify any resolution claim. Larger aperture, shorter wavelength, or shorter distance are the physical routes to finer detail.

**What you can now do:** apply Rayleigh to eyes, cameras, telescopes, and claims; convert angle to linear detail; spot empty magnification; and demand PSF, criterion, and conditions behind any resolution number.

Forward link: Topic 6 applies Rayleigh to telescopes, where atmosphere, not mirror size alone, usually sets the delivered resolution, and adaptive optics fights back.
