# Topic 5 — Cameras: Focal Length, Exposure, and Depth of Field

Your phone lens is about 4 mm in focal length, yet frames scenes like a much larger camera. A shop security camera in an equatorial town, a webcam, and a professional camera do the same physics: a lens forms a real, inverted image on a sensor, and aperture, shutter time, and sensitivity decide how much light is recorded.

## The camera as a thin lens

A **camera** is a light-tight box with a lens at one end and a **sensor**, a grid of light-sensitive pixels, at the other. The lens forms a real image on the sensor; focusing means adjusting lens-to-sensor distance, or moving elements, so that s′ from the thin-lens equation lands exactly on the sensor for the chosen object distance. For distant objects s′ ≈ f, so the sensor sits about one focal length behind the lens. For close objects s′ exceeds f, and the lens must move away from the sensor, which is why macro focusing needs travel.

Image size for a distant object is f times angular size (Topic 3). A person 1.8 m tall at 5.0 m with a 50 mm lens: image height ≈ f × h/s = 50 × 1800/5000 = 18 mm. A full-frame sensor is 36 mm × 24 mm, so the person fills most of the frame height. Check with the exact equation if you like: s = 5000 mm, f = 50 mm, s′ = 50.5 mm, m = −0.0101, image 18.2 mm. The approximation is fine at these ratios, and knowing when approximations hold is part of the skill.

**Field of view** is set by sensor size and focal length together. Horizontally, for sensor width w:

$$ field = 2 × arctan(w / (2f)) $$

Full frame w = 36 mm, f = 50 mm: field = 2 × arctan(0.36) = 39.6 degrees. A 24 mm lens gives 73.7 degrees, wide angle. A 200 mm lens gives 10.3 degrees, telephoto. Same sensor, different f, different framing. A phone sensor is about 6 mm wide with f ≈ 4 mm, giving a similar field to a 24 mm lens on full frame. That is the origin of **equivalent focal length**: the full-frame f that would give the same field. Equivalence is about framing only; depth of field and noise do not carry over, a point marketing prefers to blur.

## Exposure: three controls, one product

**Exposure** is the total light recorded per unit area of sensor. It is proportional to aperture area, to **shutter time**, how long the sensor collects light, and, for the recorded brightness, to **ISO sensitivity**, electronic gain applied after collection. Aperture enters through f-number: brightness proportional to 1/N² (Topic 4). So recorded signal scales as:

$$ signal ∝ (shutter time × ISO) / N² $$

Each control has a side effect. Aperture changes depth of field and diffraction. Shutter time changes motion blur: a moving subject, or a shaking hand, smears during long exposures; a rough rule is shutter time shorter than 1/f seconds with f in millimetres, so 1/50 s for a 50 mm lens, unless stabilisation helps. ISO amplifies noise along with signal; high ISO in dim light gives grainy images because fewer photons were collected and their random arrival, shot noise, is a larger fraction. There is no free brightness. Every exposure decision is choosing which defect you accept.

Stops unify the arithmetic. One stop is a factor of 2. Aperture f/2.8 to f/4 loses one stop; doubling shutter time gains one; doubling ISO gains one. A correct exposure can be traded: f/2.8 at 1/250 s equals f/4 at 1/125 s equals f/5.6 at 1/60 s, same total light, different depth of field and motion blur. Automatic exposure meters scene brightness and picks a combination; understanding stops lets you override it intelligently instead of arguing with the camera.

## Depth of field

**Depth of field** is the range of object distances that appear acceptably sharp at a given focus setting. Acceptably means blur discs smaller than a **circle of confusion**, c, about 0.03 mm for full frame viewed normally, smaller for critical work. Points nearer or farther than the focus distance image slightly in front of or behind the sensor, producing blur discs that grow with aperture diameter and with distance error.

Depth of field increases as you stop down, decreases at close focus and with longer focal length at the same framing, and lies roughly one third in front of the focus plane, two thirds behind. Portraits use f/1.8 to isolate a face; landscape work stops to f/8 or f/11, accepting diffraction softening past that.

The **hyperfocal distance**, H, is the focus distance that puts the far limit of depth of field at infinity, with near limit at H/2. Approximately:

$$ H ≈ f² / (N × c) $$

For f = 35 mm, N = 8, c = 0.03 mm: H = 1225/(8 × 0.03) = 5104 mm, about 5.1 m. Focus at 5.1 m and everything from about 2.6 m to infinity is acceptably sharp. This is how fixed-focus cameras and zone-focusing street photography work, and how a shop security camera can be set once and left alone. Check units: mm² divided by mm gives mm. Correct.

## Sensors and pixels

Detail finer than about two pixels cannot be recorded faithfully. A 24-megapixel full-frame sensor has pixels about 6 micrometres across; diffraction at f/8 gives an Airy disc near 11 micrometres, spanning two pixels, so f/16 visibly softens such cameras. Phone pixels near 1 micrometre hit diffraction and noise sooner; phone quality comes from computation, stacking frames, as much as optics. Photons collected scale with sensor area and aperture; information cannot exceed what the optics delivered.

> **Misconception:** "More megapixels means a better camera, and a longer equivalent focal length means the phone lens is physically long." Both confuse a single number with a system. Beyond the diffraction and noise limits, extra pixels record blur more finely. Equivalent focal length describes field of view, not physical length, aperture, or depth of field. Ask for sensor size, actual f, and f-number; those three predict most of what matters.

## Worked examples

**Example 1 — framing.** A 1.8 m person must fill the 24 mm height of a full-frame sensor from 3.0 m. Required image height 24 mm, so |m| = 24/1800 = 0.0133. With m ≈ f/s for distant objects, f ≈ 0.0133 × 3000 = 40 mm. A 35 mm or 50 mm lens, with slight reframing, does the job. Check direction: longer f, bigger image; at f = 85 mm the image would be 51 mm, cropped at the knees. Plausible for portraits.

**Example 2 — exposure trade.** A scene meters correctly at f/4, 1/500 s, ISO 100. You want f/8 for depth of field, two stops less light. Compensate with shutter 1/125 s, two stops more time, or ISO 400, or one stop each: 1/250 s and ISO 200. Check motion: at f = 50 mm, 1/125 s is safely faster than the 1/50 s hand-holding rule. The trade is feasible; at f/16 it would demand 1/30 s or ISO 1600, and something must give.

**Example 3 — hyperfocal setting.** A fixed security camera, f = 4 mm actual, N = 2, circle of confusion for its small sensor c = 0.005 mm. H = 16/(2 × 0.005) = 1600 mm = 1.6 m. Focused at 1.6 m, sharp from 0.8 m to infinity. That is why such cameras need no focusing mechanism. Check the small-sensor advantage: short f makes H small, depth of field huge, which is also why phone photos rarely show blurred backgrounds without software help.

## Calculation exercises

1. A 50 mm lens images a 10 m wide building facade from 40 m. Find image width on the sensor. Does it fit a 36 mm wide sensor?
2. Find horizontal field of view for full frame with f = 35 mm and f = 135 mm.
3. A phone sensor is 6.4 mm wide, lens f = 4.2 mm. Find its horizontal field and equivalent focal length on full frame, width 36 mm.
4. Exposure is correct at f/2.8, 1/1000 s, ISO 100. Give two equivalent settings, one at f/5.6 and one at ISO 800 with f/2.8.
5. A lens at f/2 gives correct exposure at 1/60 s. What shutter time is needed at f/8, same ISO? Comment on hand-holding a 50 mm lens.
6. Compute hyperfocal distance for f = 50 mm, N = 11, c = 0.03 mm, and the near limit when focused there.
7. An object 0.50 m from a 50 mm lens: find s′ and m. How far must the lens move from its infinity position?
8. A sensor has 4 micrometre pixels. At what f-number does the Airy disc diameter, about 2.44 λ N with λ = 0.55 micrometres, reach two pixels? Comment.

## Essay prompts

1. Explain to a shopkeeper choosing a security camera why a wide field of view and deep depth of field matter more than megapixels for identifying a face at the door, with numbers.
2. What would break if ISO gain created light rather than amplifying signal? Which exposure trade-offs would disappear, and why does physics forbid it?
3. Phone cameras use computation to imitate shallow depth of field. What does the real optical version do that software must fake, and where does the fake typically fail?

## Solutions

1. Image width ≈ f × W/s = 50 × 10000/40000 = 12.5 mm. Fits easily in 36 mm; the building fills about a third of the width.
2. f = 35 mm: 2 × arctan(18/35) = 54.4 degrees. f = 135 mm: 2 × arctan(18/135) = 15.2 degrees.
3. Field = 2 × arctan(3.2/4.2) = 74.6 degrees. Equivalent f: same field on 36 mm width needs f = 18/tan(37.3°) = 23.6 mm, about 24 mm equivalent. Matches typical phone main cameras.
4. f/5.6 is two stops down from f/2.8, so shutter four times longer: 1/250 s, ISO 100. ISO 800 is three stops up, so shutter eight times shorter at f/2.8: 1/8000 s. Same total signal, different blur and noise.
5. f/2 to f/8 is four stops, factor 16. Time: 16/60 s = 0.27 s, about 1/4 s. Far slower than the 1/50 s hand-holding rule; tripod or higher ISO required.
6. H = 2500/(11 × 0.03) = 7576 mm, about 7.6 m. Near limit about H/2 = 3.8 m, far limit infinity.
7. 1/s′ = 1/50 − 1/500 per mm = 9/500, s′ = 55.6 mm. m = −55.6/500 = −0.111. Lens moves 5.6 mm out from the infinity position. Macro work needs much more travel.
8. Airy diameter = 2.44 × 0.55 × N micrometres = 1.34 N. Set equal to 8 micrometres: N = 6.0. Beyond about f/5.6, diffraction blur exceeds two pixels, so smaller apertures trade sharpness for depth of field on this sensor.

## Summary

A camera is a lens forming a real image on a sensor. Focal length with sensor size sets field of view and image scale; equivalent focal length is framing shorthand only. Exposure signal scales as time × ISO / N², traded in stops, each control carrying its own defect. Depth of field grows with stopping down and shorter focal lengths; hyperfocal focusing, H ≈ f²/(N c), explains fixed-focus cameras. Diffraction and pixel size cap useful sharpness.

**What you can now do:** predict framing from f and sensor size, trade exposure settings in stops, and set or explain hyperfocal focus.

Forward link: Topic 6 turns to the original camera, the eye, whose lens changes power instead of position and whose defects spectacles correct.
