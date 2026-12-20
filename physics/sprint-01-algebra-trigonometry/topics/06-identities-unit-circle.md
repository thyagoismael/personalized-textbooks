# 6. Trigonometric identities and the unit circle

Alternating current in a wall socket does not flow one way. Voltage rises, falls through zero, reverses, and repeats 60 times per second in Brazil. A point on a rotating wheel does the same dance: its height oscillates. Triangles only describe angles between 0° and 90°. Rotation does not stop at 90°. This topic extends sine and cosine to all angles using the unit circle, and collects the identities — equations true for every angle — that let you rewrite trigonometric expressions into useful forms.

## 6.1 The unit circle: sine and cosine for any angle

Draw a circle of radius 1 centred at the origin. Start at the point (1, 0) and rotate by angle θ, counterclockwise positive. You land at a point (x, y) on the circle. Define:

$$ cos θ = x-coordinate, sin θ = y-coordinate $$

For acute θ this matches Topic 5: drop a perpendicular to the x-axis and you get a right triangle with hypotenuse 1, adjacent side x, opposite side y. So cos θ = x/1 and sin θ = y/1. Same definitions, wider domain.

Now the extension is free. At θ = 90° the point is (0, 1): cos 90° = 0, sin 90° = 1. At 180°: (−1, 0), so cos 180° = −1, sin 180° = 0. At 270°: (0, −1). At 360° you are home. Beyond 360°, you lap the circle: sin(390°) = sin(30°) = 0.5. Negative angles rotate clockwise: sin(−30°) = −0.5, cos(−30°) = cos 30° = 0.866.

Signs by quadrant, where quadrants are numbered counterclockwise from the positive x-axis:

| Quadrant | θ range | sin | cos | tan |
|---|---|---|---|---|
| I | 0°–90° | + | + | + |
| II | 90°–180° | + | − | − |
| III | 180°–270° | − | − | + |
| IV | 270°–360° | − | + | − |

Do not memorise the table blindly. Derive it: sin is the y-coordinate, positive above the x-axis (quadrants I, II). Cos is the x-coordinate, positive right of the y-axis (I, IV). Tan = sin/cos, so its sign follows division. Ten seconds of picture beats a memorised chant.

## 6.2 The fundamental identity

The point (cos θ, sin θ) lies on the unit circle, so its coordinates satisfy x² + y² = 1. Therefore, for every angle θ:

$$ sin²θ + cos²θ = 1 $$

Here sin²θ means (sin θ)². This is Pythagoras wearing a new coat: opposite² + adjacent² = hypotenuse², divided through by hypotenuse².

Consequences you will use constantly. If sin θ = 0.6 and θ is in quadrant I, then cos²θ = 1 − 0.36 = 0.64, so cos θ = 0.8. (The 3-4-5 triangle again: 0.6-0.8-1.) If θ were in quadrant II, cos θ = −0.8: same magnitude, sign from the quadrant. The identity gives magnitude; the circle gives sign. Both steps are yours to do.

Also: since sin²θ ≤ 1, sine and cosine always lie between −1 and 1. Any calculation producing sin θ = 1.4 is wrong, full stop. This is a free error check, like units.

## 6.3 Tangent and the quotient identity

By definition tan θ = sin θ / cos θ. Check against Topic 5: (opposite/hypotenuse) / (adjacent/hypotenuse) = opposite/adjacent. Consistent. Tangent is undefined where cos θ = 0, at 90° and 270°, matching the explosion you saw in the special-angle table.

Dividing sin²θ + cos²θ = 1 by cos²θ gives another identity: tan²θ + 1 = 1/cos²θ. You may not need it this sprint. Recognise the move: identities generate identities.

## 6.4 Symmetry identities

The circle's symmetry gives relations between angles. The ones worth owning:

- sin(−θ) = −sin θ. Sine is an **odd** function: flip the angle, flip the sign. Picture: rotate clockwise instead, y-coordinate negates.
- cos(−θ) = cos θ. Cosine is **even**: x-coordinate unchanged.
- sin(90° − θ) = cos θ and cos(90° − θ) = sin θ. This explains sin 30° = cos 60° from Topic 5. The "co" in cosine literally means sine of the complementary angle.
- sin(180° − θ) = sin θ. Supplementary angles share a height on the circle. So sin 150° = sin 30° = 0.5.
- cos(180° − θ) = −cos θ. So cos 150° = −cos 30° = −0.866.
- sin(θ + 360°) = sin θ, cos(θ + 360°) = cos θ. **Periodicity**: full turns change nothing. Sine and cosine have period 360° (2π rad). Tangent repeats every 180°.

Worked example. Evaluate sin 210° and cos 210° without a calculator. 210° is 180° + 30°, quadrant III, where both are negative, with magnitudes of 30°: sin 210° = −sin 30° = **−0.5**; cos 210° = −cos 30° = **−0.866**. Method: find the reference angle to the x-axis, take its sine/cosine, attach quadrant signs.

## 6.5 Angle-addition identities

Sine of a sum is not the sum of sines. sin(30° + 60°) = sin 90° = 1, but sin 30° + sin 60° = 0.5 + 0.866 = 1.366, which is impossible anyway since sine cannot exceed 1. The correct identities:

$$ sin(A + B) = sin A cos B + cos A sin B $$
$$ cos(A + B) = cos A cos B − sin A sin B $$

You do not need to derive these now. Know they exist, know they are the tool when angles add — combining waves, rotating vectors, analysing alternating current. Setting B = A gives the double-angle forms:

$$ sin(2θ) = 2 sin θ cos θ $$
$$ cos(2θ) = cos²θ − sin²θ = 2cos²θ − 1 = 1 − 2sin²θ $$

Worked example. If sin θ = 0.6 and cos θ = 0.8, then sin(2θ) = 2 × 0.6 × 0.8 = 0.96. Check plausibility: θ ≈ 36.9°, 2θ ≈ 73.7°, sin 73.7° ≈ 0.96. Consistent.

> **Misconception:** "sin(A + B) = sin A + sin B, because multiplication distributes." Sine is not multiplication. It is a function, and functions do not distribute over addition unless proven. Test any claimed identity with numbers before trusting it. Thirty seconds, one counterexample, done.

## 6.6 Graphs of sine and cosine

Plot sin θ against θ: starts at 0, peaks at 1 when θ = 90°, back to 0 at 180°, trough −1 at 270°, home at 360°, then repeats. Cosine is the same wave shifted: starts at 1, crosses zero at 90°, trough at 180°. In fact cos θ = sin(θ + 90°): cosine is sine a quarter-turn ahead.

These waves are the shape of oscillation itself: pendulums, springs, sound, light, alternating current. Amplitude (peak height), period (length of one cycle), and phase (horizontal shift) will become vocabulary in the waves node. For now, own the picture: sine starts at zero rising, cosine starts at maximum falling.

## Summary

The unit circle defines sine as y-coordinate and cosine as x-coordinate for any angle, giving signs by quadrant and periodicity of 360°. The identity sin²θ + cos²θ = 1 is Pythagoras and bounds both functions between −1 and 1. Symmetry identities reduce any angle to a reference angle with signs. Angle-addition and double-angle identities handle sums; sine never distributes over addition.

**What you can now do:** evaluate sine, cosine, tangent for angles in any quadrant using reference angles, recover one function from another with the fundamental identity plus quadrant sign, and reject impossible values on sight.

**Used later in:** vectors (Topic 7), oscillations and waves, alternating current, optics.

## Calculation exercises

1. Using reference angles and quadrant signs, evaluate: sin 135°, cos 135°, sin 225°, cos 300°, tan 225°.
2. θ is in quadrant II and sin θ = 0.8. Find cos θ and tan θ.
3. Verify numerically that sin²50° + cos²50° = 1, using sin 50° ≈ 0.766 and cos 50° ≈ 0.643.
4. Evaluate sin(−60°), cos(−60°), sin 450°, cos 720°.
5. If cos θ = 5/13 and θ is in quadrant IV, find sin θ and tan θ.
6. Use the double-angle identity: if sin θ = 0.6, cos θ = 0.8, find cos(2θ) two ways (cos²θ − sin²θ and 2cos²θ − 1). Confirm they agree.
7. A wheel rotates at constant speed. A point on its rim has height h(θ) = 0.40 sin θ metres relative to the centre. Find h at θ = 30°, 90°, 180°, 270°. What is the maximum height, and at what angle?
8. Show with numbers that cos(A + B) ≠ cos A + cos B, choosing A = B = 60°. Then verify the correct identity gives cos 120° = −0.5.

## Solutions

1. Reference angle 45° for 135° (quadrant II): sin 135° = **+0.707**, cos 135° = **−0.707**. 225° is quadrant III, reference 45°: sin 225° = **−0.707**, tan 225° = (−0.707)/(−0.707) = **1**. 300° is quadrant IV, reference 60°: cos 300° = **+0.500**.
2. cos²θ = 1 − 0.64 = 0.36; quadrant II gives cos θ = **−0.6**. tan θ = 0.8/(−0.6) ≈ **−1.33**.
3. 0.766² = 0.587; 0.643² = 0.413; sum = **1.000**. Confirmed within rounding.
4. sin(−60°) = **−0.866**. cos(−60°) = **0.500**. sin 450° = sin 90° = **1**. cos 720° = cos 0° = **1**.
5. sin²θ = 1 − 25/169 = 144/169; quadrant IV: sin θ = **−12/13 ≈ −0.923**. tan θ = (−12/13)/(5/13) = **−12/5 = −2.4**.
6. cos²θ − sin²θ = 0.64 − 0.36 = **0.28**. 2cos²θ − 1 = 1.28 − 1 = **0.28**. Agree, as they must.
7. h(30°) = 0.40 × 0.5 = **0.20 m**. h(90°) = **0.40 m**. h(180°) = **0**. h(270°) = **−0.40 m**. Maximum **0.40 m** at θ = **90°**, the top of the wheel.
8. cos 60° + cos 60° = 0.5 + 0.5 = 1, but cos 120° = −0.5. Not equal. Correct identity: cos(60°+60°) = cos²60° − sin²60° = 0.25 − 0.75 = **−0.5**. Confirmed.

## Essay prompts

1. Explain, using the unit circle picture in words, why sin(180° − θ) = sin θ but cos(180° − θ) = −cos θ. Your explanation should work for a reader who cannot see your hands.
2. A student claims sin θ = 1.4 for some angle and moves on. Explain two independent reasons this should have stopped them, and what habit would catch this class of error generally.
3. Alternating current voltage follows a sine wave. Explain why a triangle-based definition of sine (Topic 5) cannot describe it, and what the unit circle adds. What does "period" mean for the socket in your house?
