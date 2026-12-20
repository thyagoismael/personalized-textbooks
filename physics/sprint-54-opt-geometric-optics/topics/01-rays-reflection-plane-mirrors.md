# Topic 1 — Rays, the Reflection Law, and Plane Mirrors

Aim a laser pointer at a flat steel plate. A second spot appears on the wall, moving predictably as you move the laser. Rough sandpaper turns it into a weak blur. **Geometric optics** predicts those directions by treating light as travelling along lines, called rays, ignoring wave effects such as interference and diffraction. It works when mirrors and openings are much larger than the wavelength, 400 nm to 700 nm for visible light, and fails for narrow slits and fine gratings.

## What a ray is, and is not

A **ray** is a line in the direction of energy flow, perpendicular to the wavefronts, surfaces of equal phase. A distant source gives nearly parallel rays; a small bulb gives rays pointing radially outward. A ray is not a physical string. A real beam has width and contains many rays in the model, each traced by simple angle rules.

A **medium** is the material light travels through, such as air, water, or glass. A **boundary** is the surface between two media. At a boundary, light may reflect, refract (Topic 2), be absorbed, or scatter.

Reflection from a smooth surface is **specular reflection**: one incoming direction gives one outgoing direction. Reflection from a rough surface is **diffuse reflection**: incoming light is sent into many directions. A wall looks visible from many positions because it scatters diffusely. A mirror looks like a mirror because it reflects specularly. Both obey the same local law. On a rough surface, each tiny facet has its own normal direction, so the outgoing directions spread.

## The normal and the reflection law

The **normal** is the line perpendicular to the surface at the point where the ray strikes. All angles in optics are measured from the normal, not from the surface. This is the single most common source of error in this sprint. If a problem says a ray makes 20° with the surface, its angle from the normal is 70°. Convert before calculating.

The **angle of incidence**, θ₁, is the angle between the incoming ray and the normal. The **angle of reflection**, θ₁′, is the angle between the outgoing ray and the normal. The prime mark means "after reflection" here. The **law of reflection** states:

$$ θ₁′ = θ₁ $$

The incident ray, reflected ray, and normal lie in one plane, the **plane of incidence**. That is the whole law. It does not depend on the mirror material, the colour, or the brightness, as long as the surface is smooth on the scale of the wavelength. A polished metal mirror and a still water surface both obey it. Their reflected brightness differs, but their directions do not.

A useful way to remember the geometry: the component of the ray direction parallel to the surface stays the same, and the component perpendicular to the surface reverses. This is like an ideal ball bouncing without friction from a hard floor. The analogy is only for direction. Light is not a ball, and the analogy must not be pushed further.

## Plane mirrors and images

A **plane mirror** is a flat reflecting surface. Put an object in front of it. Rays from one point of the object reflect from the mirror. Your eye receives some reflected rays. Your visual system assumes light travelled in straight lines, so it extends the reflected rays backward in straight lines. Those extensions meet at a point behind the mirror. That point is the **image** of the object point.

For a plane mirror, the image is as far behind the mirror as the object is in front. If the object distance is s = 0.40 m, the image distance behind the mirror is 0.40 m. The image has the same size as the object. The **magnification** m is image height divided by object height. For a plane mirror, m = +1. The plus sign will mean "upright relative to the object" in the sign convention of Topic 4. The image is **virtual**: no light actually passes through the image point behind the mirror. A screen placed there catches nothing. A **real image**, by contrast, is a point where rays actually converge, and a screen can catch it.

The image is reversed front-to-back: text reads reversed, and an arrow pointing into the mirror has an image arrow pointing out. The mirror reverses the coordinate perpendicular to its surface, not up-down.

## Field of view and mirror size

How large must a plane mirror be to see your whole body? The answer surprises most people. Your eyes are at height 1.70 m. Your feet are at height 0. The ray from your feet to your eye reflects at a point halfway in height between feet and eye, by the equal-angle geometry, if you stand upright facing a vertical mirror. That point is at 0.85 m. The ray from the top of your head, say 1.80 m, to your eye reflects near 1.75 m. So a mirror from about 0.85 m to 1.75 m, only 0.90 m tall, half your height, is enough. Moving farther back does not change the required mirror height. It changes where the mirror must be placed only if you also change posture. This is a buildable check: mark the two heights on a wall and test with a small mirror.

A larger mirror, or one closer to the eye, widens the field of view. A convex mirror widens it further at the cost of smaller images, Topic 4.

> **Misconception:** "A mirror image is on the surface of the mirror, like a picture painted on the glass." Wrong. The image is behind the mirror, as far behind as the object is in front. Move your head sideways. The image shifts relative to marks on the mirror surface, exactly as a real object behind a window would. Parallax proves the depth. The silvering is at the surface. The image is not.

## Two mirrors and periscopes

Two plane mirrors can redirect a ray around a corner. In a simple **periscope**, two mirrors are set at 45° to the vertical tube. Light enters horizontally, reflects down the tube, then reflects horizontally into the eye. Each reflection turns the ray by 90°. Two turns restore the original direction, displaced sideways or vertically.

If two plane mirrors meet at angle φ, a ray reflecting once from each is deviated by 2φ, independent of incidence angle. For φ = 60°, deviation is 120°. A **corner reflector** of three mutually perpendicular mirrors sends a ray back parallel to itself. Bicycle reflectors, road studs, and the lunar laser reflectors use this; Apollo reflectors still return Earth laser pulses for centimetre Earth-Moon ranging.

Two facing parallel mirrors produce many images, each dimmer because reflection is never perfect.

## Worked examples

**Example 1 — angle conversion.** A ray strikes a mirror at 25° to the surface. Find the incidence and reflection angles from the normal, and the angle between incoming and outgoing rays. Incidence from normal: 90° − 25° = 65°. Reflection: 65° on the other side of the normal. Angle between the incoming direction, reversed, and the outgoing ray: 180° − 65° − 65° = 50°. Check the limiting case: a ray at 90° to the surface is normal incidence, 0° from the normal, and returns on itself. The formula gives 180° − 0° − 0° = 180° between reversed incoming and outgoing, which means they coincide. Correct.

**Example 2 — image motion.** You walk toward a plane mirror at 1.2 m/s. How fast do you and your image approach each other? Your distance to the mirror shrinks at 1.2 m/s. The image distance behind the mirror also shrinks at 1.2 m/s. Relative speed: 2.4 m/s. Units: m/s. Size check: twice walking speed, reasonable. If the mirror itself moves toward a fixed object at 0.50 m/s, the image moves at 1.0 m/s. Moving mirrors double the effect. This matters in laser scanners and interferometers.

**Example 3 — minimum mirror.** A person 1.80 m tall, eyes at 1.70 m, wants to see head to feet in a vertical plane mirror. The mirror must span from 0.85 m, half the eye height, to (1.80 + 1.70)/2 = 1.75 m. Height needed: 0.90 m. Check: half of 1.80 m is 0.90 m. The eye height sets placement, not size.

## Calculation exercises

1. A ray hits a plane mirror at 35° from the normal. State the reflection angle from the normal and from the surface.
2. A ray makes 15° with a mirror surface. Find its angle of incidence and the angle between incident and reflected rays.
3. An object stands 0.65 m in front of a plane mirror. How far is the image from the object? What is the magnification?
4. A child 1.20 m tall, eyes at 1.10 m, uses a vertical mirror. Find the minimum mirror height to see head to feet, and the height of its lower edge.
5. Two plane mirrors meet at 45°. A ray reflects once from each. By what angle is it deviated? Repeat for mirrors at 90° and state what that device does.
6. You walk away from a plane mirror at 0.80 m/s. At what rate does the object-image separation grow?
7. A periscope has mirrors 0.60 m apart vertically. A horizontal ray enters the top mirror. Describe its path and total path length inside, ignoring entry and exit segments.
8. Two mirrors at 72° face each other with an object between them. How many images form, using 360°/φ − 1?

## Essay prompts

1. Explain to a shopkeeper why a 0.90 m mirror can show a 1.80 m person, and why stepping back does not help if the mirror is hung too high. Use the equal-angle law, not authority.
2. What would break if reflection angles were measured from the surface in some books and from the normal in others? Give one concrete numerical error that would follow in a periscope design.
3. A rough wall and a mirror both obey the reflection law locally. Explain why one shows an image and the other does not, and what "smooth" means compared with the wavelength.

## Solutions

1. Reflection is 35° from the normal, on the opposite side. From the surface: 90° − 35° = 55°.
2. Incidence from normal: 90° − 15° = 75°. Angle between rays: 180° − 75° − 75° = 30°. Equivalently, twice the angle to the surface.
3. Image is 0.65 m behind the mirror. Object-image distance: 1.30 m. Magnification m = +1, same size, upright, virtual.
4. Mirror height: half of 1.20 m = 0.60 m. Lower edge at half eye height: 0.55 m. Upper edge at (1.20 + 1.10)/2 = 1.15 m. Check: 1.15 − 0.55 = 0.60 m.
5. Deviation = 2φ = 90°. For φ = 90°, deviation = 180°: the ray returns antiparallel to itself, the two-mirror corner reflector in two dimensions.
6. Object recedes at 0.80 m/s and image recedes behind the mirror at 0.80 m/s. Separation grows at 1.60 m/s.
7. The ray reflects down vertically from the top 45° mirror, travels 0.60 m, reflects from the bottom 45° mirror into the horizontal direction. Inside path: 0.60 m vertical, plus the two short horizontal segments at entry and exit. Direction out equals direction in, displaced down by 0.60 m.
8. 360°/72° − 1 = 5 − 1 = 4 images.

## Summary

Geometric optics traces rays, lines in the direction of energy flow, valid when objects are much larger than the wavelength. Angles are measured from the normal. The reflection law is θ₁′ = θ₁, in one plane. A plane mirror forms a virtual, upright, same-size image as far behind the mirror as the object is in front, reversed front-to-back. Half your height of mirror shows your whole body. Two mirrors deviate a ray by twice the angle between them; corner reflectors return rays on themselves.

**What you can now do:** convert surface angles to normal angles, locate plane-mirror images, size and hang a full-length mirror, and predict periscope and corner-reflector paths.

Forward link: Topic 2 adds the second boundary process, refraction, where the ray enters the other medium and bends. Together they cover every ray diagram in this sprint, and later lens systems in node opt-lenses.
