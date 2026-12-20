# Topic 6 — Partial Waves and Phase Shifts

Send a slow neutron, wavelength 100 times a nucleus, at that nucleus. Classically it should almost never hit; quantum mechanically it can scatter with cross section far exceeding the geometric area, equally in every direction. A fast proton instead gives a sharp forward peak with ripples. Both come from one decomposition: split the plane wave into definite-angular-momentum components, let each pick up a phase crossing the potential, add them back. That is the partial-wave method — exact, unlike Born, if you can compute the phases.

## Definitions

Consider elastic scattering from a spherically symmetric, short-range potential V(r), zero beyond range R$. **Elastic** means the particle's kinetic energy is unchanged; only its direction changes. The incident particle has wavevector \mathbf{k} along z, magnitude k = p/\hbar = \sqrt{2mE}/\hbar, where m is the reduced mass, E the kinetic energy, and \hbar \equiv h/(2\pi). The **scattering amplitude** f(\theta) is defined by \psi(\mathbf{r}) \approx e^{ikz} + f(\theta)e^{ikr}/r far from the target, \theta being the angle between incident and scattered directions. The **differential cross section** is d\sigma/d\Omega = |f(\theta)|^{2} and the **total cross section** is \sigma_{\text{tot}} = \int |f(\theta)|^{2} d\Omega.

**Angular momentum quantum number** l = 0,1,2,\dots labels states with angular momentum magnitude \sqrt{l(l+1)} \hbar, called s-, p-, d-waves for l=0,1,2. **Legendre polynomials** P_{l}(\cos\theta) are the angular functions for axial symmetry: P_{0}(x)=1, P_{1}(x)=x, P_{2}(x)=(3x^{2}-1)/2, and in general they form a complete orthogonal set on [-1,1], so any function of \theta alone can be expanded in them.

## Expanding the plane wave

A plane wave travelling along z is not a state of definite l, but it can be written as a sum over all l:

$$ e^{ikz} = \sum_{l=0}^{\infty} (2l+1) i^{l} j_{l}(kr) P_{l}(\cos\theta), $$

where j_{l}(x) is the **spherical Bessel function**, the regular radial solution for a free particle with angular momentum l. Far away, j_{l}(kr) \approx \sin(kr - l\pi/2)/(kr), which is an equal mixture of an incoming spherical wave e^{-ikr}/r and an outgoing one e^{+ikr}/r. Physically: each l-component flows in toward the target, interacts, and flows back out.

Spherical symmetry means V(r) cannot mix different l; each wave scatters independently. Elastically, the potential can only change the phase of its outgoing part — probability is conserved in the channel, so outgoing magnitude stays unity. That change is the **phase shift** \delta_{l}, real, defined modulo \pi, depending on l and k. At large r,

$$ R_{l}(r) \propto \frac{\sin\left(kr - l\pi/2 + \delta_{l}\right)}{kr}. $$

An attractive potential pulls the wave in, so it accumulates phase faster and \delta_{l} > 0; a repulsive potential pushes it out, \delta_{l} < 0. A hard sphere of radius R$ gives \delta_{0} = -kR$ exactly: the s-wave must vanish at r=R$, as if reflected from a wall.

## The amplitude and cross sections

Subtracting the free outgoing waves from the interacting ones, keeping the incoming parts unchanged (the target cannot alter what has not reached it), gives the exact amplitude

$$ f(\theta) = \frac{1}{k}\sum_{l=0}^{\infty} (2l+1) e^{i\delta_{l}}\sin\delta_{l} P_{l}(\cos\theta). $$

Each term is one partial wave's contribution. The factor (2l+1) counts the m = -l,\dots,l magnetic substates, all equivalent for a central potential. Integrating |f(\theta)|^{2} over solid angle and using orthogonality of the P_{l} kills cross terms, leaving a sum of independent partial cross sections:

$$ \sigma_{\text{tot}} = \sum_{l=0}^{\infty} \sigma_{l}, \qquad \sigma_{l} = \frac{4\pi}{k^{2}} (2l+1)\sin^{2}\delta_{l}. $$

Two consequences matter. First, the **unitarity bound**: since \sin^{2}\delta_{l} \le 1,

$$ \sigma_{l} \le \frac{4\pi}{k^{2}}(2l+1), $$

with equality at \delta_{l} = \pi/2. No potential, however strong, can make a single partial wave scatter more than this. The bound is probability conservation — **unitarity** of the scattering matrix S_{l} = e^{2i\delta_{l}}, whose unit modulus says incoming flux in channel l equals outgoing flux. Second, the **optical theorem** \sigma_{\text{tot}} = (4\pi/k) \text{Im} f(0) follows automatically: at \theta=0, P_{l}(1)=1, and \text{Im}[e^{i\delta_{l}}\sin\delta_{l}] = \sin^{2}\delta_{l}. The Born approximation violated this theorem; the partial-wave expansion cannot, because it builds unitarity in from the start. When \delta_{l} passes through \pi/2 at some energy, \sigma_{l} peaks at its unitarity limit: that is a **resonance**, a quasi-bound state of the particle in the potential, temporarily trapped before leaking out.

## How many partial waves matter: the centrifugal barrier

A particle with angular momentum l feels, in addition to V(r), the **centrifugal potential** l(l+1)\hbar^{2}/(2mr^{2}), a repulsive barrier that keeps it away from the centre. Classically, a particle with impact parameter b (perpendicular distance from target centre to the incoming trajectory) has angular momentum pb = \hbar k b, so l \approx kb. It only reaches the potential if b \lesssim R$, i.e.

$$ l_{\max} \sim kR. $$

For l\gg kR$ the barrier at r\sim R$ is far above the energy, the interior wavefunction is exponentially small, \delta_{l}\approx0: the sum is effectively finite. Slow, kR\ll1: only l=0. Fast, kR\gg1: many waves, interference builds the forward peak, method laborious — where Born (Topic 5) takes over. Complementary, not rivals.

## Low energy: s-wave scattering and the scattering length

When kR \ll 1, only \delta_{0} is appreciable, P_{0}=1, and

$$ f(\theta) \approx \frac{e^{i\delta_{0}}\sin\delta_{0}}{k}, \qquad \sigma_{\text{tot}} \approx \frac{4\pi}{k^{2}}\sin^{2}\delta_{0}, $$

independent of \theta: isotropic scattering, as advertised for slow neutrons. At sufficiently low k, \delta_{0} is proportional to k, and one defines the **scattering length** a by

$$ \delta_{0} \approx -ka \qquad (k \to 0), $$

so that f \to -a and \sigma_{\text{tot}} \to 4\pi a^{2}, a constant. The scattering length is the single number that summarises all low-energy scattering from a target: neutron tables list a for every isotope, and ultracold-atom physics is largely the art of tuning a with magnetic fields (Feshbach resonances). Its sign carries information: a > 0 typically signals a bound state just below threshold or a repulsive core (hard sphere: a = R$); a < 0 signals an attractive potential too weak to bind. Its magnitude can dwarf R$: if the potential nearly binds a state, |a| \gg R$ and \sigma = 4\pi a^{2} is enormous compared with the geometric \pi R^{2}. The neutron–proton system is the classic case, with a \approx -23.7\ \text{fm} in the singlet channel against a force range of about 2\ \text{fm}.

Near threshold, the **effective-range expansion**

$$ k\cot\delta_{0} = -\frac{1}{a} + \tfrac{1}{2}r_{0}k^{2} + \cdots, $$

where r_{0}, the **effective range**, is of order R$. Two numbers, a and r_{0}, predict \delta_{0} at all low energies without knowing V(r) — why scattering data constrain nuclear forces so tightly.

> **Misconception:** "A huge cross section means a huge target, and \sigma_{l} can grow without limit if the potential is strong enough." Both halves are false. Unitarity caps each \sigma_{l} at (4\pi/k^{2})(2l+1), and at low energy that cap, \sim 4\pi/k^{2}, is set by the wavelength, not the target size — a slow neutron's \lambda^{2}/\pi can exceed a nucleus's geometric area by 10^{6}. Conversely a physically large but weakly interacting target can have a small cross section. Cross section measures interaction probability per unit flux, not size.

## Worked examples

**Example 1 — How many partial waves?** A 10\ \text{MeV} neutron scatters from a nucleus of radius R = 5\ \text{fm}. Estimate l_{\max}. Neutron mass energy m_{n}c^{2} = 939\ \text{MeV}; pc = \sqrt{2m_{n}c^{2}E} = \sqrt{2(939)(10)} \approx 137\ \text{MeV}. Then k = p/\hbar = pc/(\hbar c) = 137\ \text{MeV}/(197\ \text{MeV·fm}) \approx 0.70\ \text{fm}^{-1}, and kR \approx 3.5. So l = 0,1,2,3 matter, l=4 marginally. Four phase shifts describe the full angular distribution — a tractable fit to data. At 0.1\ \text{MeV} instead, kR \approx 0.35 and s-wave alone suffices.

**Example 2 — Resonance cross section.** At some energy an l=2 resonance occurs (\delta_{2} = \pi/2) for k = 0.50\ \text{fm}^{-1}, other \delta_{l} \approx 0. Find \sigma_{\text{tot}} and the angular shape. \sigma_{2} = (4\pi/k^{2})(5)(1) = 4\pi(5)/0.25 = 251\ \text{fm}^{2} = 2.51\ \text{barn} (1\ \text{barn} = 100\ \text{fm}^{2}). The amplitude is f(\theta) = (1/k)(5)(i)(1)P_{2}(\cos\theta) = 10i P_{2}(\cos\theta)\ \text{fm}, so d\sigma/d\Omega = 100 P_{2}(\cos\theta)^{2}\ \text{fm}^{2}/\text{sr}, zero at \cos\theta = \pm 1/\sqrt{3}, i.e. \theta \approx 54.7^{\circ} and 125.3^{\circ}. Those nodes are the fingerprint of a d-wave resonance in the data; measuring where the minima sit identifies l without any model of V(r).

**Example 3 — Scattering length from a cross section.** Thermal neutrons scatter from hydrogen with measured \sigma_{\text{tot}} \approx 20\ \text{barn} (bound-proton value aside, take this as the free s-wave result). Estimate |a|. From \sigma = 4\pi a^{2}, a^{2} = 20\ \text{barn}/(4\pi) = 2000\ \text{fm}^{2}/12.57 \approx 159\ \text{fm}^{2}, so |a| \approx 12.6\ \text{fm}. The proton's charge radius is 0.84\ \text{fm} and the nuclear force range \sim 2\ \text{fm}; the scattering length is six times the range, signalling a near-threshold state — indeed the deuteron is bound by only 2.2\ \text{MeV}. A single cross-section number has told you about a bound state you did not put in.

## Exercises

1. A particle with k = 2.0\ \text{Å}^{-1} scatters from an atom of radius R = 1.0\ \text{Å}. Estimate l_{\max} and state whether Born or partial waves is the practical method.
2. Given \delta_{0} = 30^{\circ}, \delta_{1} = 10^{\circ}, all other \delta_{l}=0, and k = 1.0\ \text{fm}^{-1}, compute \sigma_{\text{tot}} in \text{fm}^{2}.
3. For the phase shifts of Exercise 2, compute f(0) and verify the optical theorem numerically.
4. A hard sphere has radius R = 3.0\ \text{fm}. Using \delta_{0} = -kR$, find \sigma_{\text{tot}} in the limit k \to 0 and compare with the geometric area \pi R^{2}. Explain the factor.
5. An s-wave resonance (\delta_{0}=\pi/2) occurs at k = 0.20\ \text{fm}^{-1}. What is \sigma_{0}, in barn? What neutron energy does this k correspond to? (m_{n}c^{2}=939\ \text{MeV}, \hbar c = 197\ \text{MeV·fm}.)
6. A target has scattering length a = -5.0\ \text{fm} and effective range r_{0} = 2.0\ \text{fm}. Use the effective-range expansion to find \delta_{0} at k = 0.10\ \text{fm}^{-1}, and hence \sigma_{\text{tot}}.

### Solutions

1. kR = 2.0, so l_{\max} \sim 2: s, p, d waves. Few partial waves, so the partial-wave method is practical; Born would need |V_{0}|a/(\hbar v) \ll 1, not guaranteed at this modest k.
2. \sigma_{0} = (4\pi/1)(1)\sin^{2}30^{\circ} = 4\pi(0.25) = 3.14\ \text{fm}^{2}. \sigma_{1} = (4\pi)(3)\sin^{2}10^{\circ} = 12\pi(0.0302) = 1.14\ \text{fm}^{2}. Total \sigma_{\text{tot}} \approx 4.28\ \text{fm}^{2} = 0.0428\ \text{barn}.
3. f(0) = (1/k)[e^{i\delta_{0}}\sin\delta_{0} + 3e^{i\delta_{1}}\sin\delta_{1}]. \text{Im}[e^{i\delta}\sin\delta] = \sin^{2}\delta, so \text{Im} f(0) = 0.25 + 3(0.0302) = 0.341\ \text{fm}. Then (4\pi/k)\text{Im} f(0) = 4\pi(0.341) = 4.28\ \text{fm}^{2}, matching Exercise 2. The theorem holds identically, as it must.
4. \sigma_{0} = (4\pi/k^{2})\sin^{2}(kR) \to (4\pi/k^{2})(kR)^{2} = 4\pi R^{2} = 4\pi(9) \approx 113\ \text{fm}^{2} as k\to0. That is four times \pi R^{2} \approx 28.3\ \text{fm}^{2}. The factor of 4 is wave physics: a long-wavelength s-wave scatters isotropically with amplitude -R$, as if from a sphere of area 4\pi R^{2} (its full surface), not its shadow \pi R^{2}. Classical intuition fails when \lambda \gg R$.
5. \sigma_{0} = 4\pi/k^{2} = 4\pi/0.040 = 314\ \text{fm}^{2} = 3.14\ \text{barn}. Energy: E = (\hbar ck)^{2}/(2m_{n}c^{2}) = (197\times0.20)^{2}/(2\times939) = (39.4)^{2}/1878 \approx 0.83\ \text{MeV}.
6. k\cot\delta_{0} = -1/a + \tfrac{1}{2}r_{0}k^{2} = 0.20 + \tfrac{1}{2}(2.0)(0.010) = 0.21\ \text{fm}^{-1}. So \cot\delta_{0} = 2.1, \delta_{0} = \arctan(1/2.1) \approx 25.5^{\circ} (positive, consistent with a<0 giving \delta_{0}\approx -ka = +0.50\ \text{rad} \approx 28.6^{\circ} before the r_{0} correction). Then \sigma = (4\pi/k^{2})\sin^{2}\delta_{0} = (4\pi/0.010)(0.185) \approx 233\ \text{fm}^{2} = 2.33\ \text{barn}, below the zero-energy value 4\pi a^{2} = 314\ \text{fm}^{2}.

## Essay prompts

1. The Born approximation and the partial-wave method are both called "scattering theory", yet one is an approximation that violates unitarity and the other is exact but often impractical. Explain, with the kR$ criterion and one numerical case each, when you would use each method and what you give up in each choice.
2. A measured low-energy cross section gives |a| \gg R$ for some target. Explain what this implies about bound or near-bound states, how the sign of a sharpens the conclusion, and why two numbers (a and r_{0}) can substitute for detailed knowledge of the potential at low energy but not at high energy.
