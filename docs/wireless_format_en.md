# Wireless Data Format

U6G-WISE wireless data are stored as MATLAB `.mat` files containing complex-valued frequency-domain received signals after synchronization, FFT, and active-subcarrier extraction. Both amplitude and phase information are preserved.

The primary variable is `rxSigUserIn`, with the following format:

| Property | Description |
|---|---|
| Variable | `rxSigUserIn` |
| Data type | Complex single (`complex64`) |
| Shape | `[2, 1664, 28, 8]` |
| Dimension order | `[Rx, Subcarrier, OFDM Symbol, UE Slot]` |

The four dimensions represent 2 receive channels, 1,664 active subcarriers per UE, 28 stored OFDM symbols, and 8 reserved UE slots, respectively. The actual number of active UEs depends on the acquisition configuration.

The received signals are not provided as precomputed CSI. Users can refer to the [frame format](frame_format_en.md) and the example code in `../examples/wireless/` to extract received DMRS symbols, estimate channels, or perform other wireless signal processing tasks.
