# Topic 7 — Resonances: Phase Shifts, Breit–Wigner Peaks, and Bound States

Fire neutrons of slowly increasing energy at a thin target of, say, indium or uranium. Most of the time the count rate for captured or scattered neutrons changes smoothly. Then, inside an energy interval far narrower than the neutron energy itself, the rate jumps by a factor of a hundred or a thousand, peaks, and falls back. Nothing in the apparatus changed. The neutron briefly became part of a system that almost existed as a bound state, stayed there for a measurable time, and then decayed. That temporary capture is a **resonance**, and it is one of the most informative events in scattering: its position tells you an energy level of a system you cannot hold still, and its width tells you how long that system lived.

A phase shift through \pi/2, a Lorentzian peak, and a pole in the complex energy plane are the same fact in three languages. Bound states, virtual states, and the Ramsauer–Townsend minimum are then points on one map.

## Phase shift through \pi/2

Recall the partial-wave description. For a spherically symmetric, short-range potential, the scattering amplitude is built from phase shifts \delta_l(E), one for each angular momentum l:

$$ f(\theta) = \frac{1}{k} \sum_{l=0}^{\infty} (2l+1) e^{i\delta_l} \sin\delta_l P_l(\cos\theta), \qquad k = \frac{\sqrt{2\mu E}}{\hbar}, \quad \hbar = \frac{h}{2\pi} $$

where \mu is the reduced mass and P_l is a Legendre polynomial. The contribution of wave l to the total cross section is

$$ \sigma_l(E) = \frac{4\pi}{k^2} (2l+1) \sin^2\delta_l(E). $$

Everything interesting is in \sin^2\delta_l. It is zero when \delta_l = 0, \pi, 2\pi, \dots and maximal, equal to 1, when \delta_l = \pi/2, 3\pi/2, \dots So if, as energy increases, \delta_l(E) rises rapidly through \pi/2 (modulo \pi), then \sigma_l rises to its largest possible value for that l,

$$ \sigma_l^{\max} = \frac{4\pi}{k^2}(2l+1), $$

and then falls again. That maximum is called the **unitarity limit**: no matter how strong the interaction, one partial wave cannot scatter more than this, because probability must be conserved. A resonance is, in this language, a rapid rise of \delta_l by about \pi across a narrow energy interval, passing through \pi/2 at the centre.

Why would \delta_l rise rapidly? The interior is a cavity. At most energies the wave is reflected at the surface; at a special energy the wavelength inside fits like a standing wave in an organ pipe, amplitude builds up, and the particle dwells there before leaking out. The **time delay** (Wigner delay) is

$$ \tau_{\text{delay}} = \hbar \frac{d\delta_l}{dE} \times 2 \text{(for the full } S_l = e^{2i\delta_l}\text{)}, $$

so a steep \delta_l(E) means a long-lived intermediate state: a resonance is a long dwell time at a preferred energy, not by definition a new force or particle.

> **Misconception:** A resonance peak means the cross section became infinite, or that a new stable particle was created. Neither is true. The peak is capped by the unitarity limit above, and the intermediate state decays; its finite lifetime is exactly what gives the peak a finite width. A peak with zero width would be a bound state, which cannot be reached by scattering at positive energy at all.

## The Breit–Wigner formula

Near an isolated resonance at energy E_r, expand the phase shift:

$$ \delta_l(E) \approx \delta_{\text{bg}} + \arctan\left(\frac{\Gamma/2}{E_r - E}\right), $$

where \delta_{\text{bg}} is a slowly varying background phase and \Gamma (capital gamma) is the **width**, with units of energy. As E passes E_r, the arctangent term climbs from 0 to \pi, crossing \pi/2 at E = E_r. Insert this into \sigma_l, ignoring background for clarity (\delta_{\text{bg}} = 0). Using \sin^2(\arctan x) = x^2/(1+x^2) gives the **Breit–Wigner formula**:

$$ \sigma_l(E) = \frac{4\pi}{k^2}(2l+1) \frac{(\Gamma/2)^2}{(E - E_r)^2 + (\Gamma/2)^2}. $$

This Lorentzian peaks at E_r and falls to half at E_r \pm \Gamma/2, so \Gamma is the **full width at half maximum**. Each decay channel i has a **partial width** \Gamma_i, with \Gamma = \sum_i \Gamma_i; entering through a and leaving through b gives

$$ \sigma_{a\to b}(E) = \frac{\pi}{k_a^2}(2l+1) \frac{\Gamma_a \Gamma_b}{(E - E_r)^2 + (\Gamma/2)^2}, $$

up to spin statistical factors. The branching ratio for b is \Gamma_b/\Gamma. This factorised form is the fingerprint of an intermediate state that forgets how it was formed.

## Width and lifetime

A state that decays exponentially with mean lifetime \tau has a wavefunction amplitude proportional to e^{-iE_r t/\hbar} e^{-t/(2\tau)} for t > 0. Its energy distribution is the squared modulus of the Fourier transform,

$$ \left| \int_0^{\infty} e^{iEt/\hbar} e^{-iE_r t/\hbar} e^{-t/(2\tau)} dt \right|^2 \propto \frac{1}{(E-E_r)^2 + (\hbar/(2\tau))^2}, $$

the Breit–Wigner Lorentzian, with

$$ \Gamma = \frac{\hbar}{\tau}. $$

Short-lived states are broad, long-lived states narrow. \Gamma = 1\ \text{eV} gives \tau \approx 6.58\times10^{-16}\ \text{s}; \Gamma = 1\ \text{MeV}, typical of the \Delta baryon, gives \tau \approx 6.6\times10^{-22}\ \text{s}, barely a proton light-crossing time. Such objects are never seen directly — only their decay products and the bump they make.

In complex-energy language, the amplitude has a **pole** at E = E_r - i\Gamma/2, in the lower half-plane. The real part is the resonance energy, the imaginary part encodes the decay. Bound states, by contrast, are poles on the real axis at negative energy, E = -|E_b|, with no width because they cannot decay.

## Compound nucleus

A slow neutron entering a heavy nucleus shares its energy among roughly A nucleons. The **compound nucleus** — an excited A+1 system — lives far longer than a crossing time (\sim10^{-21}\ \text{s}), because the energy must reconcentrate on one nucleon for it to leave. Lifetimes of 10^{-16}–10^{-14}\ \text{s} give widths of 0.01–1\ \text{eV}, so slow-neutron cross sections are a forest of sharp spikes, each an excited level. Branching ratios depend only on energy, spin, and parity, not on the projectile — the factorised Breit–Wigner form.

## Ramsauer–Townsend effect

Phase shifts also give minima. In 1921 Ramsauer and Townsend found slow electrons pass through argon with an anomalously small cross section near 0.7\ \text{eV}: the gas is nearly transparent. Here \sin^2\delta_0 \approx 0 with \delta_0 \approx \pi — the potential pulls the s-wave phase forward by half a wavelength, so the scattered wave cancels. It is the opposite extreme from a resonance, and early direct evidence that electron phase inside a potential matters.

## Bound states, virtual states, and Levinson's theorem

Lower a resonance's energy toward zero and watch the pole move. If the potential deepens enough, the pole reaches the negative real axis: a **bound state** appears, \delta_l(0) increases by \pi, and the scattering length a (defined by k\cot\delta_0 \to -1/a as k\to 0) diverges and changes sign. Just before binding, the pole sits on the negative imaginary k-axis: a **virtual state**. It is not normalisable and cannot be occupied, but if it lies very close to zero energy it produces a huge low-energy cross section, \sigma \approx 4\pi a^2 with |a| much larger than the potential range. The neutron–proton system is the famous pair: the spin-triplet channel has a bound state (the deuteron, bound by 2.22\ \text{MeV}), while the spin-singlet channel has a virtual state only tens of keV from threshold, giving it a large negative scattering length, a_s \approx -23.7\ \text{fm}.

**Levinson's theorem** ties the counting together:

$$ \delta_l(0) - \delta_l(\infty) = n_l \pi, $$

where n_l counts bound states of angular momentum l. With \delta_l(\infty)\to0, the zero-energy phase shift literally counts them; each new bound state adds \pi, and each positive-energy resonance is a state that almost bound but leaked. One function \delta_l(E) tells both stories.

## Worked examples

**Example 1 — Peak cross section.** A p-wave (l=1) neutron resonance sits at E_r = 10\ \text{eV}. Then pc = \sqrt{2 m_n c^2 E} = \sqrt{2(939.6\times10^6\ \text{eV})(10\ \text{eV})} \approx 1.37\times10^5\ \text{eV}, so k = pc/(\hbar c) \approx 1.37\times10^5/197.3\ \text{nm}^{-1} \approx 694\ \text{nm}^{-1} (wavelength 2\pi/k \approx 9\ \text{pm}). Hence \sigma^{\max} = (4\pi/k^2)(3) \approx 7.8\times10^{-5}\ \text{nm}^2 = 7.8\times10^{5} barns, since 1\ \text{barn} = 10^{-10}\ \text{nm}^2. That dwarfs a nuclear geometric area of a few barns: at low energy the unitarity limit is huge because 1/k^2 is huge.

**Example 2 — Lifetime from width.** A resonance has \Gamma = 0.10\ \text{eV}. Then \tau = \hbar/\Gamma = (6.582\times10^{-16}\ \text{eV·s})/(0.10\ \text{eV}) = 6.6\times10^{-15}\ \text{s}. Compared with a nuclear crossing time of \sim10^{-21}\ \text{s}, the neutron dwells about 10^7 crossing times — the compound-nucleus picture in numbers.

**Example 3 — Off-peak suppression and branching.** A resonance at E_r = 100\ \text{eV} has \Gamma_n = 0.8\ \text{eV}, \Gamma_\gamma = 0.2\ \text{eV}, so \Gamma = 1.0\ \text{eV}. The capture branching ratio is 0.2/1.0 = 20%. At E = 105\ \text{eV}, the Lorentzian factor is (0.5)^2/((5)^2 + (0.5)^2) = 0.25/25.25 \approx 0.0099, about 1% of peak. Five widths away, the resonance is essentially gone — narrow resonances are easy to miss with coarse energy steps.

## Exercises

1. An s-wave resonance occurs at E_r = 1.0\ \text{eV} for neutrons. Compute k and \sigma_0^{\max} in barns.
2. A particle resonance has \Gamma = 120\ \text{MeV}. Find its lifetime and the distance it travels at 0.9c in that time.
3. At what energies does a Breit–Wigner peak with E_r = 50\ \text{eV}, \Gamma = 2\ \text{eV} fall to one quarter of its peak value?
4. A compound nucleus decays by neutron emission (\Gamma_n = 0.05\ \text{eV}), gamma emission (\Gamma_\gamma = 0.10\ \text{eV}), and fission (\Gamma_f = 0.05\ \text{eV}). Find \Gamma, \tau, and each branching ratio.
5. A potential supports 3 s-wave bound states and 1 p-wave bound state. Using Levinson's theorem, give \delta_0(0) and \delta_1(0), assuming \delta_l(\infty)=0.
6. A virtual state gives scattering length a = -20\ \text{fm}. Estimate the zero-energy s-wave cross section \sigma \approx 4\pi a^2 in barns, and compare with a geometric area \pi R^2 for R = 2\ \text{fm}.

### Solutions

1. pc = \sqrt{2(939.6\times10^6\ \text{eV})(1.0\ \text{eV})} \approx 4.33\times10^4\ \text{eV}; k = pc/(\hbar c) = 4.33\times10^4/197.3\ \text{nm}^{-1} \approx 220\ \text{nm}^{-1}. \sigma_0^{\max} = 4\pi/k^2 = 4\pi/(220)^2\ \text{nm}^2 \approx 2.6\times10^{-4}\ \text{nm}^2 = 2.6\times10^6 barns.
2. \tau = \hbar/\Gamma = 6.582\times10^{-16}/(1.20\times10^8)\ \text{s} \approx 5.5\times10^{-24}\ \text{s}. Distance = 0.9c\tau \approx 0.9(3.00\times10^8)(5.5\times10^{-24}) \approx 1.5\times10^{-15}\ \text{m} = 1.5\ \text{fm} — it decays where it was made.
3. Need (\Gamma/2)^2/((E-E_r)^2+(\Gamma/2)^2) = 1/4, so (E-E_r)^2 = 3(\Gamma/2)^2, |E-E_r| = \sqrt{3} \Gamma/2 \approx 1.73\ \text{eV}. Energies: 48.3\ \text{eV} and 51.7\ \text{eV}.
4. \Gamma = 0.20\ \text{eV}; \tau = 6.582\times10^{-16}/0.20 \approx 3.3\times10^{-15}\ \text{s}. Branching: neutron 25%, gamma 50%, fission 25%.
5. \delta_0(0) = 3\pi; \delta_1(0) = \pi.
6. \sigma \approx 4\pi(20\ \text{fm})^2 \approx 5027\ \text{fm}^2. Since 1\ \text{barn} = 100\ \text{fm}^2, \sigma \approx 50 barns. Geometric: \pi(2)^2 \approx 12.6\ \text{fm}^2 \approx 0.13 barns. The virtual state enhances the cross section by a factor of about 400.

## Essay prompts

1. A resonance, a bound state, and a virtual state are poles of one amplitude in different places. Explain, with a diagram of the complex energy or k plane described in words, how deepening a potential moves a pole through these regimes, and what an experimenter measuring only positive-energy cross sections would see at each stage.
2. The Ramsauer–Townsend minimum and a Breit–Wigner maximum both come from \sin^2\delta_l. Discuss what each reveals about the potential, why the minimum was historically decisive evidence for wave behaviour, and why a deep potential can show both features at different energies.
