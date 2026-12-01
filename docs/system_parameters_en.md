# U6G-WISE Data Acquisition System and Key Parameters

This document describes the Upper 6 GHz (U6G) wireless data acquisition platform used for the U6G-WISE dataset and its key signal parameters. It is intended to help researchers understand the frequency range, resource grid, frame structure, and meaning of the received data.

> **Scope:** The tables below first describe the acquisition platform and the illustrated uplink signal configuration. The number of active channels, number of users, modulation and coding settings, and available data may vary across acquisition batches. Refer to the corresponding data files and `metadata/acquisition_config.csv` for batch-specific details. The hardware channel capacity of the platform should not be confused with the number of channels actually used in each publicly released sample.

## 1. System Overview

The system consists of a **user equipment transmitter (UE/Tx)** and a **base station receiver and data acquisition unit (BS/Rx)**. The UE generates and transmits uplink OFDM signals, while the base station receives the signals and records data for subsequent wireless AI research. The platform supports multiple RF channels, and the transmit and receive chains can be configured for specific acquisition tasks.

| Parameter | Configuration | Description |
| --- | --- | --- |
| Operating frequency band | Upper 6 GHz (U6G) | Wireless data acquisition in real-world environments in the U6G band |
| Carrier center frequency | **6.954 GHz** | Configuration shown for the acquisition platform |
| Nominal operating bandwidth | **400 MHz** | Distinct from the sampling rate; the occupied bandwidth of the active subcarriers is approximately 399.36 MHz |
| System sampling rate | **491.52 MS/s** | Baseband sampling rate, also expressible as 491.52 MHz |
| Number of base station RF channels | **16** | Number of RF channels configured on the platform, not the number of receive channels in an individual sample |
| Number of UE RF channels | **4** | Number of RF channels configured on the platform, not the number of transmit channels in an individual sample |
| Typical data acquisition configuration | **1 Tx / 2 Rx** | Transmit/receive configuration of the illustrated acquisition link; refer to the data files for the actual available receive channels |
| Link direction | **Uplink (UL)** | Transmission by the UE; reception and data acquisition at the base station |

## 2. OFDM and Frequency-Domain Resource Configuration

| Parameter | Configuration | Description |
| --- | --- | --- |
| OFDM FFT size | **16,384** | Number of FFT points used for each OFDM symbol |
| Subcarrier spacing (SCS) | **30 kHz** | Spacing between adjacent subcarriers in the frequency domain |
| Number of active subcarriers across the full bandwidth | **13,312** | Number of active subcarriers within the nominal 400 MHz frequency-domain resource |
| Nominal occupied bandwidth of active subcarriers | **399.36 MHz** | `13,312 × 30 kHz`, slightly different from the nominal 400 MHz operating bandwidth |
| Sampling rate corresponding to the FFT | **491.52 MS/s** | `16,384 × 30 kHz` |

In the relevant multi-user data format, the full set of 13,312 active subcarriers can be organized into **8 frequency-domain UE partitions, each containing 1,664 subcarriers** (`8 × 1,664 = 13,312`). Each partition occupies **49.92 MHz** of active-subcarrier bandwidth and may be referred to as a nominal **50 MHz** partition.

The term “8 frequency-domain UE partitions” describes the organization of frequency resources; **it does not imply that every publicly released sample contains 8 simultaneously active UEs**. Refer to the actual file dimensions, UE indices, and batch metadata.

## 3. Uplink OFDM Frame Structure

The illustrated uplink signal uses a structure comprising **28 OFDM symbols over 1 ms**.

| Parameter | Configuration |
| --- | --- |
| Duration of an uplink structure unit | **1 ms** |
| Number of OFDM symbols per 1 ms unit | **28** |
| DMRS symbol positions | **1, 14** |
| Uplink data symbols | **The remaining 25 symbols (excluding the 28th null symbol)** |
| Null symbol position | **28** |

| Symbol indices | Type | Purpose |
| --- | --- | --- |
| 1, 14 | DMRS | Demodulation reference signals, which can be used for channel estimation and related tasks |
| 2–13, 15–27 | Uplink data | Carry uplink modulated data |
| 28 | Null symbol | No uplink data is mapped to this symbol; it can be used for noise estimation in the corresponding receiver processing workflow |

This structure contains **2 DMRS symbols + 25 data symbols + 1 null symbol**. The 28th symbol should not be treated as a regular data symbol. For details of noise estimation methods and data preprocessing, refer to [`frame_structure.md`](./frame_structure.md) and [`wireless_format.md`](./wireless_format.md).

## 4. Relationship Between the Data and Experimental Configurations

U6G-WISE provides not only channel information extracted from the received data but also **frequency-domain OFDM received-symbol data**, enabling researchers to extract reference signals, perform channel estimation and equalization, or investigate AI-based receivers according to their research needs.

For some multi-user acquisition files, a received frequency-domain array may have the following example dimensions:

```text
[Rx channel, subcarrier per UE, OFDM symbol, UE]
[2,          1664,              28,          8 ]
```

These dimensions are **illustrative and are not guaranteed to be consistent across the entire dataset**. Publicly released files may contain only a subset of UEs, a subset of receive chains, or subsets produced during data organization. For actual variable names, dimension ordering, numerical data types, and indexing conventions, refer to [`wireless_format.md`](./wireless_format.md) and the example data-reading code.

Some acquisition batches also use the following configurations. These settings should be recorded in the batch metadata rather than inferred solely from the platform-level parameters:

- **Modulation and coding:** Data acquisition includes different IMCS configurations. Modulation schemes used include 16QAM and 256QAM. Refer to the acquisition configuration for the specific mapping and batch-level settings.
- **DMRS modulation:** QPSK.
- **Automatic gain control (AGC):** AGC is enabled in the acquisition chain. When comparing absolute amplitudes or received power across samples, receiver gain and any available calibration information should be taken into account. **The amplitudes of uncalibrated digital samples should not be interpreted directly as absolute received power.**
