# Topic 8 — Entanglement as a Resource

A pair of entangled photons does not let Alice send a message faster than light. Yet if Alice and Bob already share such a pair, they can do tasks that no shared classical randomness can match. Alice can transfer an unknown qubit state to Bob using only two classical bits, provided the state itself is destroyed at her end. She can send two classical bits by transmitting one qubit. Distant parties who never interacted can become entangled through a middle station. Two strangers can grow a secret key whose security rests on physics rather than on the assumed difficulty of a mathematical problem. Entanglement is therefore treated as a resource: it can be created, stored briefly, consumed, distilled, and wasted by noise.

A **qubit** is a two-level quantum system whose pure state is α|0⟩ + β|1⟩, with |α|² + |β|² = 1. An **ebit** is one maximally entangled pair, such as (|00⟩ + |11⟩)/√2, used as a unit of entanglement resource. A **Bell measurement** distinguishes the four Bell states of two qubits. **Fidelity** measures closeness between an actual state and a target state; fidelity 1 means perfect, and for many protocols a threshold value separates useful from useless operation. **Monogamy** means entanglement cannot be shared arbitrarily: if Alice is maximally entangled with Bob, she cannot also be maximally entangled with Eve.

Resource accounting matters because entanglement is fragile: photons are lost, memories decohere, and operations are imperfect. A protocol elegant with perfect ebits may fail at fidelity 0.85 and transmission 0.01. Engineering limits decide whether it is a demonstration or a network technology.

## Quantum teleportation

Teleportation transfers an unknown qubit state, not matter and not a copy. Alice holds an input qubit in state |ψ⟩ = α|0⟩ + β|1⟩ and one half of an entangled pair shared with Bob. She performs a Bell measurement on the input and her half of the pair. There are four possible outcomes, each with probability 1/4 regardless of α and β. She sends Bob two classical bits identifying the outcome. Bob applies one of four corrections: do nothing, flip bit, flip phase, or both. His qubit is then in state |ψ⟩.

Three constraints prevent paradox: Alice's measurement destroys the input, so no cloning occurs; before the classical bits arrive, Bob's local state contains no usable information about α and β; and the message travels no faster than light. Teleportation consumes one ebit and two classical bits to transmit one qubit state.

## Superdense coding

Superdense coding reverses the accounting. Alice and Bob pre-share an ebit. Alice wants to send one of four messages: 00, 01, 10, or 11. She applies one of four operations to her half of the pair, converting the shared state into one of four orthogonal Bell states. She then sends her single qubit to Bob. Bob, now holding both qubits, performs a Bell measurement and learns both bits.

One transmitted qubit carries two classical bits because the other half was already with Bob as part of an entangled resource. No rule is broken: a lone qubit without the pre-shared partner cannot carry two accessible classical bits. Superdense coding consumes one ebit and one qubit transmission to send two classical bits. Teleportation and superdense coding are complementary faces of the same resource trade.

## Entanglement swapping

Entanglement swapping extends entanglement across distance. Suppose Alice shares a pair with a middle station, and the station shares another pair with Bob. Alice and Bob have never interacted. The station performs a Bell measurement on its two qubits, one from each pair, and announces the result. Conditioned on that result, Alice's and Bob's qubits are projected into an entangled state, up to a known correction.

Swapping is the core of a quantum repeater. Direct fibre transmission suffers exponential loss, so repeaters divide a link into segments, create and store entanglement on each, purify noisy pairs, and swap across segments. Timing is hard: all segments must succeed while memories retain coherence. A repeater is a synchronisation and error-management machine, not merely a brighter source.

## Quantum key distribution: BB84 and E91

Quantum key distribution, QKD, lets Alice and Bob establish a shared secret key and detect eavesdropping. In BB84, Alice sends qubits prepared randomly in one of two bases, for example rectilinear and diagonal polarisation, encoding random bits. Bob measures randomly in one of the bases. They publicly compare bases, keep only matching-basis events, sacrifice a sample to estimate error rate, then perform error correction and privacy amplification. Security rests on no-cloning and measurement disturbance: an eavesdropper who measures in the wrong basis introduces errors.

E91, proposed by Ekert, uses entangled pairs. Alice and Bob measure their halves with randomly chosen settings. Some setting combinations generate key bits from correlated outcomes; others test a Bell inequality. A strong violation certifies that outcomes were not predetermined by a local hidden-variable strategy available to an eavesdropper. Modern device-independent QKD pushes this idea further, reducing trust in the internal workings of devices, at the cost of demanding very high detection efficiency and low noise.

BB84 is simpler and dominates commercial systems. E91 makes Bell violation explicit and can support device-independent claims, but is harder. Both require an authenticated classical channel, produce keys rather than encrypted messages, and can be defeated by implementation flaws.

> **Misconception:** Entanglement lets Alice signal instantly, teleport matter, or copy an unknown state. It does none of these. Teleportation needs classical communication and destroys the input. Superdense coding needs pre-shared entanglement. QKD detects disturbance but does not send the secret message itself. The advantage is in correlations and resource conversion, not in violating relativity or no-cloning.

## Monogamy and security

Monogamy is the physical reason entanglement helps secrecy. If Alice and Bob share a pure maximally entangled state, Eve cannot be entangled with either of them in a way that gives her the same correlations. In CHSH Bell tests, classical local models obey S ≤ 2, quantum mechanics allows S up to 2√2 ≈ 2.828, and monogamy constraints limit how strongly Alice can violate CHSH with Bob and with Eve simultaneously. A common form states that S_AB² + S_AE² ≤ 8. If Alice and Bob reach the quantum maximum with S_AB = 2.828, then S_AE must be 0 in that inequality's terms, meaning no Bell-violating correlation with Eve.

Monogamy also limits networks: a node cannot broadcast perfect entanglement to everyone. Entanglement is not a file that can be copied to all users; distribution is the scarce step.

## Engineering limits

Loss is usually the first limit. Fibre attenuation near 0.2 dB per kilometre means 100 km adds 20 dB loss, transmitting only 1 percent of photons. Detector efficiency, coupling loss, and source brightness multiply further. Memory coherence time limits how long a heralded pair can wait for neighbouring links. Gate and measurement errors reduce fidelity at every swap; after several swaps, a pair may fall below the threshold for purification or device-independent security.

Rates matter as much as fidelity: only a tiny fraction of pairs survive and produce valid coincidences. QKD key rate falls with loss and error; near roughly 11 percent quantum bit error rate in ideal BB84 analysis, secret key generation becomes impossible without more advanced protocols. Real systems operate well below that.

Count ebits, classical bits, transmissions, loss, memory time, and error budget together. A diagram with perfect Bell pairs is a starting point, not a network.

## Worked examples

### Example 1 — Teleportation accounting and outcome probability

Alice teleports |ψ⟩ = 0.6|0⟩ + 0.8|1⟩ using one ebit. Each Bell outcome has probability 1/4 = 0.25, independent of 0.6 and 0.8. She sends 2 classical bits. Bob's correction restores amplitudes 0.6 and 0.8. If the shared pair instead has fidelity 0.90 and a simple model gives output fidelity F_out = (2F + 1)/3, then F_out = (1.80 + 1)/3 = 0.933. That exceeds the classical teleportation limit of 2/3 ≈ 0.667, so the process is genuinely quantum by that benchmark, though not perfect.

### Example 2 — Superdense coding capacity with loss

Alice sends one qubit per message to encode 2 bits. At a transmission rate of 5.0 × 10⁶ qubits per second with total efficiency 0.020, successful receptions are 5.0 × 10⁶ × 0.020 = 1.0 × 10⁵ per second. Each carries 2 bits, so the delivered classical rate is 2.0 × 10⁵ bit/s, before error correction and protocol overhead. The factor of two from superdense coding survives, but loss sets the absolute scale.

### Example 3 — Fibre loss and BB84 sifting

Fibre loss is 0.20 dB/km over 75 km, giving 15 dB total. Transmission = 10^(-15/10) = 10⁻¹.5 ≈ 0.0316, or 3.16 percent. Alice sends 1.0 × 10⁸ pulses, Bob detects with efficiency 0.50, and basis matching keeps about half of detections. Sifted bits ≈ 1.0 × 10⁸ × 0.0316 × 0.50 × 0.50 = 7.9 × 10⁵. Error estimation, error correction, and privacy amplification reduce the final secret key further.

## Exercises

1. A teleportation experiment uses 4000 ebits. Calculate how many classical bits Alice sends and the expected number of each Bell outcome if outcomes are uniform.
2. Using F_out = (2F + 1)/3, calculate output fidelity for pair fidelity F = 0.75, and compare it with the classical limit 0.667.
3. Superdense coding sends qubits at 2.0 × 10⁷ per second with efficiency 0.0050. Calculate successful qubits per second and delivered classical bit rate before overhead.
4. Fibre attenuation is 0.20 dB/km. Calculate transmission after 50 km and after 150 km.
5. Alice and Bob obtain CHSH value S_AB = 2.60. Using S_AB² + S_AE² ≤ 8, calculate the maximum allowed S_AE.
6. BB84 produces 2.0 × 10⁶ sifted bits with quantum bit error rate 0.040. Calculate the expected number of erroneous sifted bits. If privacy amplification and error correction together keep 55 percent of sifted bits as final key, calculate final key length.

### Solutions

1. Classical bits = 4000 × 2 = 8000 bits. Each of four outcomes has probability 1/4, so expected count per outcome = 4000 / 4 = 1000.
2. F_out = (2 × 0.75 + 1)/3 = 2.50/3 ≈ 0.833. This is above 0.667, so it beats the classical teleportation benchmark in this model.
3. Successful qubits = 2.0 × 10⁷ × 0.0050 = 1.0 × 10⁵ per second. At 2 bits each, delivered rate = 2.0 × 10⁵ bit/s before overhead.
4. At 50 km, loss = 10 dB, transmission = 10⁻¹ = 0.10. At 150 km, loss = 30 dB, transmission = 10⁻³ = 0.0010. Tripling distance reduced transmission by a factor of 100.
5. S_AE² ≤ 8 − 2.60² = 8 − 6.76 = 1.24. Thus S_AE ≤ √1.24 ≈ 1.11, well below the Bell-violation threshold of 2.
6. Erroneous bits = 2.0 × 10⁶ × 0.040 = 8.0 × 10⁴. Final key = 0.55 × 2.0 × 10⁶ = 1.1 × 10⁶ bits.

## Essay prompts

1. Teleportation consumes entanglement and classical communication to move a qubit state, while superdense coding consumes entanglement and a qubit transmission to move two classical bits. Explain why neither violates relativity or no-cloning, and why the resource accounting is more informative than the names.
2. Compare BB84 and E91 for a bank link over 80 km of installed fibre and for a research network aiming at device independence. Which limits dominate in each case: loss, detector trust, Bell violation, authentication, or key rate? Justify the choice.
