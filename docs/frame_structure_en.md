# Uplink OFDM Symbol Structure

![Uplink OFDM symbol structure](frame_structure.png)

The illustrated **1 ms** interval contains **28 OFDM symbols**. Symbol numbers below are **1-based**:

| OFDM symbol(s) | Purpose |
|---|---|
| 1, 14 | DMRS (QPSK), used for channel estimation |
| 2–13, 15–27 | Uplink data (25 symbols in total) |
| 28 | Empty symbol, used for noise estimation |

Each UE has **1,664 active subcarriers**. The released `rxSigUserIn` contains **frequency-domain received symbols**, not precomputed CSI; channel estimates can be derived using the known DMRS sequence. With zero-based array indexing, symbols 1, 14, and 28 correspond to indices `0`, `13`, and `27`.
