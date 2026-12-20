# Topic 3 — Integrating ODEs II: Runge–Kutta, Verlet, and Respecting Conservation Laws

Euler fails in two distinct ways: it is inaccurate (first order) and it disrespects the geometry of conservative systems (energy grows secularly). This topic presents the two classic repairs. Runge–Kutta methods fix accuracy by sampling the derivative several times per step. Verlet-type methods fix geometry by being time-reversible and symplectic, so energy error oscillates instead of accumulating. Choosing between them — or combining their virtues — is the central practical decision in ODE simulation.

## Midpoint and Runge–Kutta: sampling the slope

Euler's error comes from using the slope at the start of the step for the whole step. The **midpoint method** first takes a half Euler step to estimate the state at the middle, evaluates the slope there, and uses that slope for the full step:

$$ k₁ = f(yₙ, tₙ),    k₂ = f(yₙ + (h/2)k₁, tₙ + h/2),    yₙ₊₁ = yₙ + h k₂ $$

This is second order: global error proportional to h², so halving h quarters the error. The classical **fourth-order Runge–Kutta method (RK4)** samples four slopes — at the start, twice at the midpoint, once at the end — and averages them with weights 1, 2, 2, 1:

$$ yₙ₊₁ = yₙ + (h/6)(k₁ + 2k₂ + 2k₃ + k₄) $$

RK4 is fourth order: halving h divides global error by 16. For dy/dt = −y at t = 1, RK4 with the coarse step h = 0.5 gives y = 0.36817, error +0.00029 — already 400 times better than Euler at the same step. With h = 0.25 the error falls to about 1.5 × 10⁻⁵, a factor of 20 improvement, close to the theoretical 16. RK4 costs four derivative evaluations per step, but the accuracy gain is so large that it is almost always worth it for smooth, non-stiff problems. It is the workhorse default: when in doubt, start with RK4.

```python
def rk4_step(y, t, h, f):
    k1 = f(y, t)
    k2 = f(y + 0.5*h*k1, t + 0.5*h)
    k3 = f(y + 0.5*h*k2, t + 0.5*h)
    k4 = f(y + h*k3, t + h)
    return y + (h/6.0)*(k1 + 2*k2 + 2*k3 + k4)
```

(For vector states, the additions and multiplications are componentwise; numerical libraries make this notation literal.)

## Adaptive step size: let the solution decide

Fixed steps waste effort where the solution is smooth and risk error where it changes fast — a comet far from the Sun versus whipping around perihelion. **Adaptive** integrators estimate the local error each step, typically by comparing two methods of different order that share evaluations (Runge–Kutta–Fehlberg and Dormand–Prince pairs), and adjust h to keep the estimated error near a user-set tolerance. If the estimate exceeds tolerance, the step is rejected and retried smaller; if it is far below, h grows. The user specifies accuracy; the algorithm finds the steps. This is what professional library integrators do; use them rather than hand-rolled fixed-step code. Tolerance controls local error per step, not global error, which can still accumulate — in chaotic systems trajectories diverge exponentially and the honest products are statistical: distributions, averages, Lyapunov exponents.

## Verlet and symplectic integration: geometry over accuracy

For Newtonian mechanics, x′′ = a(x) with acceleration depending only on position, the **velocity Verlet** method updates position and velocity in a staggered, time-symmetric way:

$$ xₙ₊₁ = xₙ + h vₙ + (h²/2) aₙ $$
$$ vₙ₊₁ = vₙ + (h/2)(aₙ + aₙ₊₁) $$

where aₙ₊₁ is the acceleration at the new position. Verlet is only second order, yet for the oscillator of Topic 2 with h = 0.1 it holds energy at 0.500000 (to six figures) after 628 steps, where Euler reached 259. The reason is structural: Verlet is **symplectic**, meaning it exactly preserves a slightly modified energy and the phase-space volume, so its energy error oscillates within a bounded band instead of drifting. Its phase (timing) error still grows — after ten periods the position is slightly ahead or behind — but the orbit's shape and energy remain right indefinitely. The simpler **symplectic Euler** (update velocity first, then position using the new velocity) shares the bounded-energy property at first order; in Topic 2's oscillator it ended 628 steps at energy 0.5003, versus Euler's 259, from merely swapping the update order.

The lesson generalises: for long-time conservative dynamics — orbits, molecular dynamics, accelerator beams — a symplectic method at moderate order beats a high-order non-symplectic method, because bounded energy error matters more than small local error. RK4 on the same oscillator ended at energy 0.499996, excellent but very slowly decaying; over millions of periods that slow drift, in either direction, eventually falsifies the physics, while Verlet's energy stays in its band forever.

## Stiffness and implicit methods

A system is **stiff** when it contains timescales much faster than the timescale of interest, typically decaying modes that explicit methods must resolve for stability even though they contribute nothing to the answer. Chemical kinetics, circuit simulation, and atmospheric chemistry are classic cases. The cure is **implicit** methods, where the new state appears inside f: implicit Euler solves yₙ₊₁ = yₙ + h f(yₙ₊₁, tₙ₊₁) for yₙ₊₁, usually by Newton iteration. For decay dy/dt = −λy this gives yₙ₊₁ = yₙ/(1 + λh), which decays monotonically for every h: unconditionally stable. The price is solving equations each step, and some damping of genuine oscillations. Recognising stiffness — explicit integration demanding absurdly small steps while the solution looks smooth — is a diagnostic skill; the remedy is an implicit or exponential integrator from a library, not patience.

## Choosing a method

The decision tree is short. Smooth non-stiff ODE, moderate time span: adaptive RK (Dormand–Prince) with a sensible tolerance. Conservative mechanics over long times: velocity Verlet (or higher-order symplectic compositions). Stiff decay-dominated system: implicit method (BDF or Radau in libraries). Chaotic system: any accurate method, short pointwise horizons, statistical products. In all cases: verify by tightening tolerance or halving h and confirming the quantities you report stop changing, and monitor conserved quantities as an independent witness.

> **Misconception:** Higher order is always better, so RK4 beats Verlet for everything. Order measures how fast error shrinks as h → 0 over a fixed interval. It says nothing about error behaviour over very long times at fixed h. For a million-period orbit, Verlet's bounded energy error is worth more than RK4's smaller per-step error, because RK4's energy drift, however slow, is secular and eventually changes the orbit's size, while Verlet's does not.

## Worked examples

**Example 1 — RK4 by hand, one step.** dy/dt = −y, y(0) = 1, h = 0.5. k₁ = −1. k₂ = −(1 + 0.25 × (−1)) = −0.75. k₃ = −(1 + 0.25 × (−0.75)) = −0.8125. k₄ = −(1 + 0.5 × (−0.8125)) = −0.59375. Then y₁ = 1 + (0.5/6)(−1 − 1.5 − 1.625 − 0.59375) = 1 − 0.39323 = 0.60677 at t = 0.5. Exact: e⁻⁰·⁵ = 0.60653. One coarse RK4 step is accurate to 2.4 × 10⁻⁴, where one Euler step gives 0.5, wrong by 0.11.

**Example 2 — Nonlinear pendulum period.** A pendulum of length 1 m released from rest at 2.0 rad has period about 2.67 s, versus the small-angle value 2π√(L/g) = 2.01 s — 33 percent longer. RK4 integration of θ′′ = −(g/L) sin θ with h = 0.001 s reproduces 2.67 s easily; the point is that no small-angle formula can, and the simulation must resolve the fast swing through the bottom, where adaptive stepping earns its keep. Energy, (1/2)L²θ′² − gL cos θ per unit mass, is the diagnostic to monitor.

**Example 3 — Stiff decay.** dy/dt = −1000(y − cos t) − sin t has exact solution y = cos t (starting at y(0) = 1): a slow oscillation with a fast transient mode of rate 1000 s⁻¹. Explicit Euler needs h < 0.002 s for stability — over 500 steps per second of simulated time — although the solution varies on a timescale of seconds. An implicit method can step at h = 0.05 s or larger, resolving only the oscillation. The fast mode is physically real but irrelevant after milliseconds; stiffness is the tax explicit methods pay for it.

## Exercises

1. Take one midpoint-method step for dy/dt = −y, y(0) = 1, h = 0.5, and compare with the exact value and with Euler and RK4 from Example 1.
2. RK4 error at h = 0.2 is 3.2 × 10⁻⁵ for some problem. Estimate the error at h = 0.1 and h = 0.05, assuming fourth-order scaling holds.
3. For the oscillator x′′ = −x, h = 0.1, symplectic Euler ended 628 steps near energy 0.5003 while explicit Euler reached about 259. Explain the difference in one paragraph, referencing update order.
4. A comet orbit is integrated with adaptive RK4, tolerance 10⁻⁹, for 10⁴ periods, and the orbital energy drifts by 1 percent. Is this acceptable? What would you change?
5. Implicit Euler for dy/dt = −λy gives factor 1/(1 + λh). Show it is stable and monotone for all h > 0, and find its value at λh = 1 compared with the exact e⁻¹.
6. A chemical system has rates from 10⁻² s⁻¹ to 10⁴ s⁻¹ and you need one hour of simulated time. Estimate explicit Euler's step count from stability alone, and state the appropriate method family.

### Solutions

1. k₁ = −1; midpoint state 1 + 0.25 × (−1) = 0.75; k₂ = −0.75; y₁ = 1 + 0.5 × (−0.75) = 0.625. Exact 0.6065; error +0.0185, versus Euler's −0.107 and RK4's +0.00024. Second order sits between, as advertised.
2. Halving h divides error by 16: at h = 0.1, about 2.0 × 10⁻⁶; at h = 0.05, about 1.25 × 10⁻⁷. This assumes h is small enough for asymptotic scaling and rounding is negligible.
3. Explicit Euler updates position with the old velocity and velocity with the old position, which stretches phase-space area by factor (1 + h²) per step, pumping energy in. Symplectic Euler updates velocity first and uses the new velocity for position; this map preserves phase-space area exactly and is time-reversible in structure, so energy error oscillates in a bounded band instead of accumulating.
4. A 1 percent energy drift changes the orbit's semi-major axis by about 1 percent and the period by about 1.5 percent, so after 10⁴ periods the phase is meaningless and even the orbit size is wrong at the percent level. Switch to a symplectic integrator (Verlet or a higher-order composition) with fixed step, accepting phase error but bounding energy error; or tighten tolerance drastically if RK must be kept.
5. 1/(1 + λh) lies between 0 and 1 for all λh > 0, so iterates decay monotonically without sign flips: unconditionally stable. At λh = 1 the factor is 0.5 versus exact 0.368 — stable but inaccurate, damping too slowly. Stability bought with large steps is paid for in accuracy.
6. Stability needs h < 2/10⁴ = 2 × 10⁻⁴ s, so one hour (3600 s) needs over 1.8 × 10⁷ steps, almost all resolving a mode that decayed in the first millisecond. Use an implicit stiff solver (BDF/Radau family), which steps on the slow timescale.

## Essay prompts

1. Accuracy, stability, and geometric fidelity (symplecticity, reversibility) are three different virtues an integrator can have. Explain each, give a physical problem where it is the decisive one, and argue which you would sacrifice first for (a) a spacecraft trajectory, (b) a protein simulation, (c) a chemical reactor.
2. Adaptive integrators let the user specify tolerance instead of step size. Does this remove the need to understand error, or merely relocate it? Discuss local versus global error, chaotic divergence, and what a responsible user still checks.
