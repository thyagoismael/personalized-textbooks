# Topic 5 — Born Examples: Yukawa, Rutherford, and Form Factors

Fire an alpha particle at gold foil: almost all pass straight through, about one in 8000 bounces back. Fire an electron at a neutral atom and count deflections by angle. In first Born approximation both are the same calculation: Fourier-transform the potential energy and square it. This topic works that calculation, finds where it reproduces a famous classical result exactly, and marks where it fails.

## What you need, defined

**Scattering amplitude** f(\theta,\phi): coefficient in \psi(\mathbf{r}) \approx e^{ikz} + f(\theta,\phi) e^{ikr}/r for incidence along z, with k=p/\hbar and \hbar \equiv h/(2\pi). The **differential cross section** d\sigma/d\Omega = |f|^{2} is effective area per unit solid angle: flux times d\sigma/d\Omega times d\Omega equals particles scattered per time into d\Omega.

**Momentum transfer** \hbar\mathbf{q} = \hbar(\mathbf{k} - \mathbf{k}'), where \mathbf{k} is the incident wavevector and \mathbf{k}' the scattered wavevector, |\mathbf{k}'| = |\mathbf{k}| = k for elastic scattering. Its magnitude is

$$ q = |\mathbf{k}-\mathbf{k}'| = 2k\sin\frac{\theta}{2}, $$

with \theta the angle between \mathbf{k} and \mathbf{k}'. Small q senses only large-scale structure; large q senses fine detail, \Delta x \sim 1/q.

**First Born approximation**: treat the potential V(\mathbf{r}) as a weak perturbation, replace the exact wavefunction inside the scattering integral by the incident plane wave, and keep only the first term. The result is

$$ f_{B}(\mathbf{q}) = -\frac{2m}{\hbar^{2}q}\int_{0}^{\infty} V(r)\sin(qr) r dr $$

for spherically symmetric V(r), m the reduced mass. Equivalently f_{B} is proportional to \int V(\mathbf{r}) e^{-i\mathbf{q}\cdot\mathbf{r}} d^{3}r. Hence f_{B} depends only on q, and is real for real V(r) — the seed of its main failure.

## The Yukawa (screened Coulomb) potential

A bare charge gives Coulomb energy V(r)=Z_{1}Z_{2}e^{2}/(4\pi\varepsilon_{0}r). In an atom the electron cloud screens the nucleus: far away the atom is neutral, close in the full nucleus shows. The simplest model is the **Yukawa potential**

$$ V(r) = \frac{Z_{1}Z_{2}e^{2}}{4\pi\varepsilon_{0}} \frac{e^{-\mu r}}{r}, $$

where 1/\mu is the **screening length**. For an atom it is of order the Bohr radius a_{0}\approx0.529\ \text{Å} divided by Z^{1/3} (Thomas–Fermi). For nuclear forces, 1/\mu\approx1.4\ \text{fm} describes pion exchange, Yukawa's 1935 use.

Insert V(r) into the Born integral. The needed integral is elementary:

$$ \int_{0}^{\infty} e^{-\mu r}\sin(qr) dr = \frac{q}{q^{2}+\mu^{2}}. $$

Therefore

$$ f_{B}(q) = -\frac{2m}{\hbar^{2}} \frac{Z_{1}Z_{2}e^{2}}{4\pi\varepsilon_{0}} \frac{1}{q^{2}+\mu^{2}}, \qquad \frac{d\sigma}{d\Omega} = \left(\frac{2m Z_{1}Z_{2}e^{2}}{4\pi\varepsilon_{0}\hbar^{2}}\right)^{2}\frac{1}{(q^{2}+\mu^{2})^{2}}. $$

For q\ll\mu the cross section flattens: screening caps the forward divergence. For q\gg\mu it falls as 1/q^{4}. Crossover: 2k\sin(\theta_{c}/2)=\mu, i.e. \theta_{c}\approx\mu/k. Where the distribution bends measures the cloud size — scattering as microscope.

## The Coulomb limit and the Rutherford formula

Now remove the screening: \mu \to 0. Then q^{2} = 4k^{2}\sin^{2}(\theta/2) and, using k = mv/\hbar with v the incident speed and E = \tfrac{1}{2}mv^{2} the kinetic energy,

$$ \frac{d\sigma}{d\Omega} = \left(\frac{Z_{1}Z_{2}e^{2}}{16\pi\varepsilon_{0}E}\right)^{2}\frac{1}{\sin^{4}(\theta/2)}. $$

This is the **Rutherford formula** (1911, classical hyperbolic orbits), whose large-angle tail forced the nuclear atom. Born reproduces it exactly in magnitude.

Why? Not because Born is generally exact. For 1/r, the exact quantum solution (Mott, 1928) gives

$$ f_{\text{exact}}(\theta) = -\frac{Z_{1}Z_{2}e^{2}}{8\pi\varepsilon_{0}mv^{2}\sin^{2}(\theta/2)} \exp\left[-i\eta\ln\left(\sin^{2}\frac{\theta}{2}\right) + 2i\sigma_{0}\right], $$

where \eta=Z_{1}Z_{2}e^{2}/(4\pi\varepsilon_{0}\hbar v) is the **Sommerfeld parameter** and \sigma_{0}=\arg\Gamma(1+i\eta). Exact and Born amplitudes differ only by a unit-modulus phase; squaring kills it. Classical mechanics gives the same |f|^{2} too, a consequence of the Kepler problem's hidden Runge–Lenz symmetry. Born's error here is purely the phase accumulated from the long-range tail.

Agreement with Rutherford does **not** validate Born generally. Phase-sensitive observables — Coulomb–nuclear interference, say — expose the error. And \sigma=\int(d\sigma/d\Omega) d\Omega diverges at \theta\to0 for pure Coulomb; screening makes real cross sections finite.

> **Misconception:** "Born gives the Rutherford formula, so Born must be accurate whenever the answer looks classical." No. The 1/r potential is a pathological special case where the exact amplitude differs from Born only by a phase. For a generic potential — a square well, a Gaussian, a screened potential at low energy — Born can be wrong by factors of several in magnitude, misses resonances entirely, and always gives a real f_{B}, which violates the optical theorem \sigma_{\text{tot}} = (4\pi/k) \text{Im} f(0): Born predicts \text{Im} f_{B}(0) = 0 yet \sigma_{\text{tot}} > 0. That contradiction is not a small correction; it is proof the approximation is internally inconsistent at order V^{2}.

## Atomic form factors: X-rays and electrons

Replace the point charge by an extended charge distribution \rho(\mathbf{r}), charge per volume, with total charge \int \rho(\mathbf{r}) d^{3}r = Ze. Scattering of a wave off this distribution in Born approximation gives an amplitude proportional to the **atomic form factor**

$$ F(\mathbf{q}) = \frac{1}{e}\int \rho(\mathbf{r}) e^{-i\mathbf{q}\cdot\mathbf{r}} d^{3}r, $$

the Fourier transform of the charge density in units of e. At q = 0, F = Z: the whole atom scatters coherently, as if all its charge were at a point. As q grows past 1/a (with a the atomic size), contributions from different parts of the cloud interfere destructively and F(q) falls. For a hydrogen 1s electron, \rho(r) = -(e/\pi a_{0}^{3})e^{-2r/a_{0}}, and

$$ F_{e}(q) = -\frac{1}{\left(1 + q^{2}a_{0}^{2}/4\right)^{2}}, $$

so |F_{e}| drops to half at qa_{0} \approx 1.3.

**X-ray scattering**: photons scatter off electrons, amplitude \propto F(q) from electron density alone; the heavy nucleus contributes negligibly. Crystallography thus maps electron density. **Electron scattering**: the probe feels nucleus plus cloud, f_{B}(q)\propto (Z-F_{e}(q))/q^{2} (Mott–Bethe). At large q, F_{e}\to0, bare nucleus, Rutherford-like; at small q, screening suppresses forward scattering, the Yukawa flattening with \mu\sim1/a. Same physics, different weighting — a real cross-check between the two diffractions.

## When Born fails

Born is controlled by a dimensionless smallness condition. The perturbation must not distort the wavefunction much inside the potential range a. For a potential of depth V_{0} and range a, the criteria are roughly

$$ \frac{|V_{0}|a}{\hbar v} \ll 1 \quad (\text{fast particle, } ka \gg 1), \qquad \frac{m|V_{0}|a^{2}}{\hbar^{2}} \ll 1 \quad (\text{slow particle, } ka \ll 1). $$

Either the particle crosses too fast to notice the potential, or the potential is too weak to distort even a slow particle. Failures: **low energy** (slow neutrons, thermal electrons — Born misses bound states, resonances, scattering-length regime); **strong potentials** (nuclear, |V_{0}|\sim50\ \text{MeV}, a\sim2\ \text{fm}); **phase-sensitive observables** (interference minima shift, f_{B} real vs true complex f); **forward direction** (optical-theorem violation worst at \theta=0). Born is excellent for keV electrons on atoms and weak smooth potentials at ka\gg1. Knowing the criterion is the skill.

## Worked examples

**Example 1 — Screening angle for electron–atom scattering.** A 1\ \text{keV} electron scatters from an atom with screening length 1/\mu = 0.5\ \text{Å}. Find the crossover angle \theta_{c} below which screening flattens d\sigma/d\Omega. Electron speed: v = \sqrt{2E/m_{e}} = \sqrt{2(1000)(1.602\times10^{-19})/(9.11\times10^{-31})} \approx 1.87\times10^{7}\ \text{m/s}. Then k = m_{e}v/\hbar = (9.11\times10^{-31})(1.87\times10^{7})/(1.055\times10^{-34}) \approx 1.62\times10^{11}\ \text{m}^{-1} = 16.2\ \text{Å}^{-1}. And \mu = 1/(0.5\ \text{Å}) = 2.0\ \text{Å}^{-1}. So \theta_{c} \approx \mu/k = 2.0/16.2 \approx 0.123\ \text{rad} \approx 7.1^{\circ}. Below about 7^{\circ} the distribution flattens; above it, it falls roughly as \sin^{-4}(\theta/2). A detector that only measured \theta < 3^{\circ} would badly underestimate the nuclear charge if it assumed pure Rutherford.

**Example 2 — Rutherford backscattering estimate.** A 5\ \text{MeV} alpha particle (Z_{1}=2) hits gold (Z_{2}=79). Compute d\sigma/d\Omega at \theta = 180^{\circ}. Use e^{2}/(4\pi\varepsilon_{0}) = 1.44\ \text{eV·nm} = 1.44\ \text{MeV·fm}. The prefactor is Z_{1}Z_{2}(1.44\ \text{MeV·fm})/(4E) = (2)(79)(1.44)/(4\times5)\ \text{fm} = 11.4\ \text{fm}; note the formula above has 16\pi\varepsilon_{0} in the denominator, i.e. an extra factor of 4 relative to 4\pi\varepsilon_{0}, already included here. At \theta=180^{\circ}, \sin(\theta/2)=1, so d\sigma/d\Omega = (11.4\ \text{fm})^{2} \approx 130\ \text{fm}^{2}/\text{sr} = 1.30\ \text{barn/sr}, since 1\ \text{barn} = 100\ \text{fm}^{2}. Compare \theta = 10^{\circ}: \sin 5^{\circ} = 0.0872, \sin^{-4} = 1.73\times10^{4}, giving 2.25\times10^{4}\ \text{barn/sr}. The 10^{4}-fold forward peaking is why Geiger and Marsden needed a thin foil and patience to see backscattering at all.

**Example 3 — Form factor suppression.** X-rays scatter from hydrogen; find q where |F_{e}(q)| falls to 0.1 of its q=0 value, and the corresponding \theta for wavelength \lambda = 1.0\ \text{Å}. Solve (1+q^{2}a_{0}^{2}/4)^{-2} = 0.1: then 1 + q^{2}a_{0}^{2}/4 = \sqrt{10} \approx 3.16, so qa_{0} = 2\sqrt{2.16} \approx 2.94 and q = 2.94/0.529\ \text{Å} \approx 5.56\ \text{Å}^{-1}. With k = 2\pi/\lambda = 6.28\ \text{Å}^{-1} and q = 2k\sin(\theta/2), \sin(\theta/2) = 5.56/(2\times6.28) = 0.443, so \theta \approx 52.6^{\circ}. Beyond roughly 50^{\circ}, hydrogen scatters X-rays at under 1% of its forward intensity per unit solid angle from the form factor alone — which is why hydrogen positions are hard to pin down by X-ray crystallography and neutron diffraction is used instead.

## Exercises

1. A Yukawa potential has \mu = 1.0\ \text{Å}^{-1}. An electron with k = 10\ \text{Å}^{-1} scatters from it. At what angle does d\sigma/d\Omega fall to half its \theta = 0 value?
2. Using the Rutherford formula, find the ratio (d\sigma/d\Omega)_{30^{\circ}}/(d\sigma/d\Omega)_{150^{\circ}} for any charges and energy.
3. A 2\ \text{MeV} proton (Z_{1}=1) scatters from copper (Z_{2}=29). Compute d\sigma/d\Omega at \theta = 90^{\circ} in barn/sr. Use e^{2}/(4\pi\varepsilon_{0}) = 1.44\ \text{MeV·fm}.
4. For hydrogen, compute |F_{e}(q)| at q = 2.0\ \text{Å}^{-1} and at q = 6.0\ \text{Å}^{-1}.
5. A potential has depth |V_{0}| = 10\ \text{eV} and range a = 1\ \text{Å}. Estimate the minimum electron energy for the fast-particle Born criterion |V_{0}|a/(\hbar v) < 0.1.
6. Show that the total cross section for the Yukawa potential in Born approximation is finite, by integrating d\sigma/d\Omega over solid angle with q^{2} = 2k^{2}(1-\cos\theta), and state how it diverges as \mu \to 0.

### Solutions

1. d\sigma/d\Omega \propto (q^{2}+\mu^{2})^{-2}; at \theta=0, q=0, value \propto \mu^{-4}. Half value requires (q^{2}+\mu^{2})^{2} = 2\mu^{4}, so q^{2} = (\sqrt{2}-1)\mu^{2}, q = 0.644\ \text{Å}^{-1}. Then \sin(\theta/2) = q/(2k) = 0.0322, \theta \approx 3.7^{\circ}.
2. Ratio = [\sin(75^{\circ})/\sin(15^{\circ})]^{4} = (0.966/0.259)^{4} = (3.73)^{4} \approx 194. Independent of Z_{1}, Z_{2}, E, as stated.
3. Prefactor = Z_{1}Z_{2}(1.44)/(4E) = (29)(1.44)/(8) = 5.22\ \text{fm}. At 90^{\circ}, \sin 45^{\circ} = 0.707, \sin^{-4} = 4.0. So d\sigma/d\Omega = (5.22)^{2}(4.0) \approx 109\ \text{fm}^{2}/\text{sr} \approx 1.09\ \text{barn/sr}.
4. a_{0} = 0.529\ \text{Å}. At q=2.0: qa_{0} = 1.058, (1+1.058^{2}/4)^{-2} = (1.280)^{-2} \approx 0.61. At q=6.0: qa_{0} = 3.17, (1+3.17^{2}/4)^{-2} = (3.52)^{-2} \approx 0.081.
5. Need \hbar v > 10|V_{0}|a = 10(10\ \text{eV})(1\ \text{Å}) = 100\ \text{eV·Å}. With \hbar = 6.58\times10^{-16}\ \text{eV·s}, v > 100\ \text{eV·Å}/\hbar; converting, \hbar v in \text{eV·Å} equals 1973\ \text{eV·Å}\times(v/c) since \hbar c = 1973\ \text{eV·Å}. So v/c > 100/1973 = 0.0507, and E = \tfrac{1}{2}m_{e}c^{2}(v/c)^{2} = \tfrac{1}{2}(511\ \text{keV})(0.00257) \approx 0.66\ \text{keV}. Above roughly 0.7\ \text{keV} Born should be decent for this potential; at 10\ \text{eV} it would not be.
6. With d\Omega = 2\pi d(\cos\theta) and q^{2} = 2k^{2}(1-\cos\theta), d\Omega = (2\pi/k^{2}) q dq, q from 0 to 2k. Then \sigma = C\int_{0}^{2k} q dq/(q^{2}+\mu^{2})^{2} with C the prefactor squared times 2\pi/k^{2}; the integral equals \tfrac{1}{2}[1/\mu^{2} - 1/(4k^{2}+\mu^{2})], finite for \mu > 0. As \mu \to 0 it diverges like 1/(2\mu^{2}): the Coulomb total cross section is infinite, entirely from the forward peak.

## Essay prompts

1. The Born approximation, classical mechanics, and the exact quantum solution all give the same Rutherford cross section, yet they disagree on the scattering amplitude. Explain what each method gets right and wrong, name an experiment that can distinguish them, and state what that experiment would measure.
2. A colleague proposes using first Born approximation for thermal neutrons (E \approx 0.025\ \text{eV}) scattering from nuclei, and for 100\ \text{keV} electrons scattering from atoms. Assess both proposals using the validity criteria, with numbers, and say what method you would use instead where Born fails.
