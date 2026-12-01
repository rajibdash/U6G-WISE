# Dataset Directory Structure

U6G-WISE organizes its measured receive-side data hierarchically by **environment type → physical location → scenario condition → acquisition batch → data modality → IMCS (wireless data only)**. Transmitter-side reference data is stored separately under `data/Tx/` and grouped by IMCS.

```text
U6G-WISE/
├── metadata/
│   ├── dataset_manifest.csv
│   └── acquisition_config.csv
├── docs/
├── examples/
├── data/
│   ├── Indoor/
│   │   ├── Corridor/
│   │   ├── Rm501/
│   │   └── Rm502/
│   └── Tx/
│       ├── IMCS07/
│       ├── IMCS14/
│       ├── IMCS16/
│       ├── IMCS19/
│       ├── IMCS29/
│       └── IMCS36/
├── README.md
├── LICENSE
└── CITATION.cff
```

The purpose of each directory is summarized below:

| Directory | Description |
|---|---|
| `metadata/` | Dataset manifest and acquisition configuration metadata |
| `docs/` | Documentation of data formats, frame structure, and multimodal alignment |
| `examples/` | Example code for data loading and signal processing |
| `data/Indoor/` | Measured receive-side data and associated camera and LiDAR data, organized by scenario and acquisition batch |
| `data/Tx/` | Transmitter-side reference data organized by IMCS |

The following example shows a receive-side acquisition batch containing all three modalities:

```text
data/
└── Indoor/
    └── Rm501/
        └── LOS_Moving/
            └── 20260922_batch02/
                ├── wireless/
                │   └── IMCS_36/
                │       └── *.mat
                ├── camera/
                ├── lidar/
                ├── alignment.csv
                └── alignment_summary.json
```

Here, `20260922_batch02` denotes the second acquisition batch recorded on September 22, 2026. The `wireless/IMCS_36/` directory contains received wireless data corresponding to the specified MCS index. The `camera/` and `lidar/` directories contain the selected multimodal data, while the corresponding alignment information is recorded in `alignment.csv`.

Transmitter-side data is stored separately under `data/Tx/` and is not organized by receive-side scenario or acquisition batch. Its directory structure and file naming conventions are shown below (`NNNN` denotes a file sequence number):

```text
data/
└── Tx/
    ├── IMCS07/
    │   └── trBlk_8UE_1Tx_IMCS07_NNNN.mat
    ├── IMCS14/
    │   └── trBlk_8UE_1Tx_IMCS14_NNNN.mat
    ├── IMCS16/
    │   ├── trBlk_8UE_1Tx_IMCS16_NNNN.mat
    │   └── ul_slot_8UE_1Tx_IMCS16_NNNN.bin
    ├── IMCS19/
    │   └── trBlk_8UE_1Tx_IMCS19_NNNN.mat
    ├── IMCS29/
    │   └── trBlk_8UE_1Tx_IMCS29_NNNN.mat
    └── IMCS36/
        ├── trBlk_8UE_1Tx_IMCS36_NNNN.mat
        └── ul_slot_8UE_1Tx_IMCS36_NNNN.bin
```

Each MAT file in the IMCS directories contains a variable named `trBlk`, a `TBS × 8` matrix of binary values (0 or 1) stored as `int8`. This matrix holds the Transport Block information bits for eight UEs before UL-SCH encoding, with each column corresponding to one UE. The `IMCS16/` and `IMCS36/` directories also contain `.bin` files with matching sequence numbers; their exact payload format and physical-layer interpretation have not yet been confirmed.

**Note:** A Tx file sequence number should not be interpreted as a receive-side acquisition batch number or received-frame index. A verified frame-by-frame mapping between Tx files and Rx frames and UEs is not currently available for the complete set of received samples. Files with the same sequence number must therefore not be assumed to correspond to each other.

Not all acquisition batches include camera and LiDAR data. For the complete dataset inventory and corresponding acquisition configurations, refer to `metadata/dataset_manifest.csv` and `metadata/acquisition_config.csv`.
