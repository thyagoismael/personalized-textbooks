# Topic 1 — Entangled States

Two particles leave a source in opposite directions. Neither particle, examined alone, has a definite spin along any axis: measure the left particle along z and you get up half the time, down half the time, with no pattern in the sequence. Measure the right particle along z and the same holds. Yet compare the two records afterwards and a perfect pattern appears: whenever the left result is up, the right result is down, and whenever the left is down, the right is up. Every single pair disagrees, although each side alone looks like a fair coin toss. This combination — complete local randomness with complete joint order — is the signature of entanglement, and it cannot be described by giving each particle its own private quantum state.

## Product states and entangled states

Consider two systems, call them A and B. Each might be a spin-1/2 particle or photon polarization; take qubits with basis states |0⟩ and |1⟩ (for spin, |↑⟩ and |↓⟩). The joint system has four basis states, formed by pairing one state of A with one state of B: |00⟩, |01⟩, |10⟩, |11⟩, where the first symbol refers to A and the second to B. A general pure state of the pair is a superposition of these four, with four complex amplitudes whose squared magnitudes sum to 1.

A **product state** is a joint state that can be factored into a state of A alone times a state of B alone. If A is in state a|0⟩ + b|1⟩ and B is in state c|0⟩ + d|1⟩, the product is ac|00⟩ + ad|01⟩ + bc|10⟩ + bd|11⟩. 

An **entangled state** is a pure joint state that cannot be written as such a product, no matter how you choose the individual amplitudes. The four amplitudes then contain information that belongs to the pair as a whole and cannot be split into a part owned by A and a part owned by B.

A practical test for two qubits: a state with amplitudes α, β, γ, δ in front of |00⟩, |01⟩, |10⟩, |11⟩ respectively is a product state exactly when αδ = βγ. This follows by comparing with the factored form above: α = ac, β = ad, γ = bc, δ = bd, so αδ = abcd = βγ. If αδ differs from βγ, no factorization exists and the state is entangled.

## The Bell states

The most entangled two-qubit states are the four **Bell states**:

$$ |Φ+⟩ = (|00⟩ + |11⟩)/√2 $$

$$ |Φ−⟩ = (|00⟩ − |11⟩)/√2 $$

$$ |Ψ+⟩ = (|01⟩ + |10⟩)/√2 $$

$$ |Ψ−⟩ = (|01⟩ − |10⟩)/√2 $$



The state |Ψ−⟩ is the **singlet state** when the qubits are spins: (|↑↓⟩ − |↓↑⟩)/√2. It has total spin zero, and it looks the same in every direction: rewrite it using the x-axis basis, or any axis at all, and you obtain exactly the same form, (|↑↓⟩ − |↓↑⟩)/√2 with arrows now referring to the new axis.

For |Φ+⟩, αδ = 1/2 while βγ = 0: maximal failure of the product test. The four are mutually orthogonal, forming a basis of maximally entangled states.

## Correlations in the singlet

Measure both spins of a singlet along the same axis, say z. The state contains only |↑↓⟩ and |↓↑⟩, each with probability 1/2. So the outcomes are always opposite, and each side alone gives up with probability 1/2. Now measure A along an axis at angle θ to B's axis. Quantum mechanics predicts the probability that the two outcomes agree (both up or both down, each relative to its own axis) is (1 − cos θ)/2, and the probability that they disagree is (1 + cos θ)/2. The average of the product of outcomes, coding up as +1 and down as −1, is E(θ) = −cos θ. This cosine dependence is the fingerprint that later topics will test against local hidden-variable theories.

Note what does not happen: A cannot use the singlet to send a message to B. Whatever axis A chooses, and whatever result A gets, B's local statistics remain 50/50. The correlation is visible only when the two records are brought together and compared through an ordinary, slower-than-light channel. Entanglement produces correlations stronger than any local classical mechanism allows, but it does not produce controllable signals.

## The reduced density matrix

If B is far away or simply ignored, how do we describe A alone? The tool is the **reduced density matrix**: start with the density matrix of the joint pure state and trace out (sum over) B's degrees of freedom. For the singlet, the result for A is the 2×2 matrix with 1/2 on each diagonal entry and 0 off the diagonal. That is the maximally mixed state: it predicts probability 1/2 for up and 1/2 for down along every axis, exactly matching the coin-toss behaviour described at the start.



The joint state is pure — maximally specified — yet each part alone is maximally mixed. For a product state each part would be pure. The entropy of the reduced state, S = −Tr(ρ log ρ), quantifies this: 0 for a product state, one bit for a Bell state.

This also clarifies why no local state assignment works. Suppose you tried to assign A a definite pure state, say some superposition a|↑⟩ + b|↓⟩. That state has a definite axis along which A would give a certain outcome with probability 1. But the singlet's A gives 50/50 along every axis, so no pure state assignment can reproduce its local statistics.

> **Misconception:** Entanglement means the particles influence each other instantly when one is measured. Nothing measurable changes at B when A is measured: B's local statistics are 50/50 before and after, for every choice A makes. What changes is the correct description of the pair conditional on A's result — if A got up, then B, if measured along the same axis, will certainly give down. A second common error is picturing the singlet as a classical mixture: half the pairs secretly |↑↓⟩ and half secretly |↓↑⟩. That mixture matches the z-axis anti-correlation but fails for other axes: it predicts no correlation at all for x-axis measurements, whereas the singlet predicts perfect anti-correlation along x as well. The minus sign and the coherent superposition are physically essential.

## Worked examples

**Example 1 — Testing for entanglement.** Is the state (3|00⟩ + |01⟩ + |10⟩ + 3|11⟩)/√20 entangled? The amplitudes are α = 3/√20, β = 1/√20, γ = 1/√20, δ = 3/√20. Compute αδ = 9/20 = 0.45 and βγ = 1/20 = 0.05. They are unequal, so the state is entangled, though not maximally: |αδ − βγ| = 0.40, compared with the maximum 0.50. Measuring both qubits in this basis, the probability of agreement (00 or 11) is 9/20 + 9/20 = 0.90, and each side alone gives 0 with probability 9/20 + 1/20 = 0.50. 

**Example 2 — Singlet correlation at an angle.** A singlet pair is measured with B's axis at θ = 60° = π/3 to A's axis. The probability of agreement is (1 − cos 60°)/2 = (1 − 0.5)/2 = 0.25, and disagreement has probability 0.75. The correlation average is E = −cos 60° = −0.5. In 400 pairs, expect roughly 100 agreements and 300 disagreements, with statistical fluctuations of order √400 = 20. Each side alone still gives up about 200 times.

**Example 3 — Partial entanglement and local probabilities.** Consider the state √(0.8)|00⟩ + √(0.2)|11⟩. It is entangled since αδ = √(0.16) = 0.4 while βγ = 0. The reduced state of A has diagonal entries 0.8 and 0.2: A gives 0 with probability 0.8 and 1 with probability 0.2, and B's result always matches A's. The entropy of the reduced state is S = −0.8 log2(0.8) − 0.2 log2(0.2) = 0.258 + 0.464 = 0.72 bits, between the product value 0 and the Bell value 1 bit, quantifying the partial entanglement.

## Exercises

1. Apply the αδ = βγ test to the state (|00⟩ + |01⟩ + |10⟩ + |11⟩)/2. Is it entangled? If not, find the individual states of A and B.
2. A state is cos φ |00⟩ + sin φ |11⟩. For which values of φ in [0, π/2] is it a product state? For which is it maximally entangled? Compute |αδ − βγ| at φ = π/6.
3. For a singlet, compute the agreement probability and E(θ) at θ = 30°, 90°, and 135°.
4. In 1000 singlet pairs measured along the same axis, A gets up 512 times. How many times does B get up? How many agreements occur? Is A's count consistent with probability 1/2?
5. For the state √(0.6)|01⟩ + √(0.4)|10⟩, find the probability that A gives 0, the probability that B gives 0, and the reduced-state entropy of A in bits.
6. A classical mixture is half |↑↓⟩ and half |↓↑⟩. Both spins are measured along x. Using |↑⟩ = (|→⟩ + |←⟩)/√2 and |↓⟩ = (|→⟩ − |←⟩)/√2 for the z states in the x basis, compute the agreement probability for the mixture and compare with the singlet prediction.

### Solutions

1. α = β = γ = δ = 1/2, so αδ = 1/4 = βγ: product state. Each side is (|0⟩ + |1⟩)/√2, and indeed the product expands to the given state. Superposition on each side does not by itself create entanglement.
2. αδ = cos φ sin φ, βγ = 0. Product only when cos φ sin φ = 0, i.e. φ = 0 or φ = π/2, giving |00⟩ or |11⟩. Maximal at φ = π/4, the Bell state |Φ+⟩. At φ = π/6: cos φ sin φ = (√3/2)(1/2) = √3/4 ≈ 0.433.
3. θ = 30°: agreement (1 − cos 30°)/2 = (1 − 0.866)/2 ≈ 0.067, E ≈ −0.866. θ = 90°: agreement 0.5, E = 0. θ = 135°: agreement (1 − (−0.707))/2 ≈ 0.854, E ≈ +0.707.
4. B gets up exactly when A gets down: 1000 − 512 = 488 times. Agreements: 0, by perfect anti-correlation. Expected count for A is 500 with standard deviation √(1000 × 0.5 × 0.5) ≈ 15.8, so 512 is well within normal fluctuation.
5. A gives 0 in the |01⟩ term: probability 0.6. B gives 0 in the |10⟩ term: probability 0.4. Entropy S = −0.6 log2(0.6) − 0.4 log2(0.4) = 0.442 + 0.529 ≈ 0.97 bits, nearly maximal.
6. For |↑↓⟩: substituting gives (1/2)(|→→⟩ − |→←⟩ + |←→⟩ − |←←⟩), so agreement probability is 1/4 + 1/4 = 1/2. The same holds for |↓↑⟩, hence for the mixture. The singlet, by rotational symmetry, gives agreement probability 0 along x. The mixture and the singlet are therefore experimentally distinguishable, despite agreeing along z.

## Essay prompts

1. "The whole is known completely while the parts are not." Explain, using the singlet and its reduced density matrix, how this is possible, and why it does not contradict the idea that a complete physical description should specify each part. Where exactly does the information reside?
2. Entanglement gives correlations that no local classical mechanism can reproduce, yet it cannot send a signal. Explain both claims quantitatively for the singlet, and discuss why the second claim is essential for compatibility with relativity.
