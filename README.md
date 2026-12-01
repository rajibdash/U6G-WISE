# U6G-WISE

The current repo contains a Real-World Multimodal Dataset for Wireless AI Research in the Upper 6 GHz Band (U6G) case.

## Details

**A Real-World Multimodal Dataset for Wireless AI Research in the Upper 6 GHz Band**

U6G-WISE (Wireless, Imaging, and Spatial Sensing of Environments) is an open dataset collected in real indoor environments in the upper 6 GHz (U6G) band. It brings together wireless measurements, camera images, and LiDAR point clouds to support research on wireless AI using real-world data.

The current dataset contains **more than 44,000 valid data samples**, covering **over 20 combinations of indoor scenarios and wireless configurations**. Rather than providing only derived channel representations, U6G-WISE also makes lower-level **received OFDM symbol data** available, enabling researchers to __investigate a broader range of physical-layer algorithms__.

> **Dataset status:** U6G-WISE is under continued development. Data coverage, documentation, and examples may be expanded in subsequent releases.

## Highlights

- **Real-world U6G measurements:** Wireless data acquired from an actual transmission-and-reception platform, rather than generated solely by simulation. It is kind of real physical environment dataset for ingestion to get more accurate outcomes.
- **Three data modalities:** Wireless signals, camera images, and LiDAR point clouds, with alignment information provided for applicable acquisition batches.
- **Diverse indoor conditions:** Measurements from office rooms and a corridor, including line-of-sight (LoS), non-line-of-sight (NLoS), static, and moving conditions.
- **Lower-level wireless data:** Received frequency-domain OFDM symbols support research beyond channel-only datasets, including AI-based receiver processing.
- **Multiple wireless configurations:** Data are organized by acquisition batch and IMCS, with transmitter-side reference information provided separately.

## Dataset Organization

```text
U6G-WISE/
├── .gitignore
├── LICENSE
├── README.md
├── URL.txt
├── data/
│   ├── Indoor/
│   │   ├── Corridor/
│   │   │   └── .gitkeep
|   |   |   ├── LOS_moving/
|   |   |   ├── LOS_static/
|   |   |   ├── NLOS_static/
│   │   ├── Rm501/
│   │   │   └── .gitkeep
|   |   |   ├── LOS_moving/
|   |   |   ├── LOS_static/
|   |   |   ├── NLOS_static_A/
|   |   |   ├── NLOS_static_B/
|   |   |   ├── NLOS_static_C/
│   │   └── Rm502/
│   │       └── .gitkeep
|   |       ├── NLOS_static_A/
|   |       ├── NLOS_static_B/
|   |       ├── NLOS_static_C/
|   |       ├── NLOS_static_D/
│   └── Tx/
│       ├── IMCS07/
│       │   └── .gitkeep
│       ├── IMCS14/
│       │   └── .gitkeep
│       ├── IMCS16/
│       │   └── .gitkeep
│       ├── IMCS19/
│       │   └── .gitkeep
│       ├── IMCS29/
│       │   └── .gitkeep
│       └── IMCS36/
│           └── .gitkeep
├── docs/
│   ├── .gitkeep
│   └── dataset_structure_en.md
├── examples/
│   ├── multimodal/
│   │   ├── .gitkeep
│   │   ├── README_en.md
│   │   ├── extract_multimodal.py
│   │   └── validate_multimodal.py
│   └── wireless/
│       ├── .gitkeep
│       ├── README_en.md
│       ├── extract_wireless.py
│       └── validate_wireless.py
└── metadata/
    ├── acquisition_config.csv
    └── dataset_manifest.csv
```

| Path | Contents |
|---|---|
| `URL.txt` | Download URLs for the full dataset archives and additional release files |
| `data/Indoor/` | Directory layout for receive-side wireless measurements and, where available, aligned camera and LiDAR data |
| `data/Tx/` | Directory layout for transmitter-side reference data grouped by IMCS |
| `metadata/dataset_manifest.csv` | Inventory of dataset files and samples |
| `metadata/acquisition_config.csv` | Acquisition configurations associated with the released data |
| `docs/dataset_structure_en.md` | Documentation of the expected extracted dataset structure and file-naming rules |
| `examples/multimodal/` | Scripts and usage notes for extracting and validating multimodal samples |
| `examples/wireless/` | Scripts and usage notes for extracting and validating wireless samples |

The `.gitkeep` files preserve empty dataset directories in Git. Download the full dataset archives using `URL.txt`.

The release links in `URL.txt` also retain references to `README_en.md` and `README_zh.md`, plus documentation such as `docs/dataset_structure_zh.md`, even when those files are not tracked in the Git tree above.

For the expected extracted dataset layout and file-naming rules, see `docs/dataset_structure_en.md` (or `docs/dataset_structure_zh.md`).

### Receive-side data

Receive-side data are organized as:

`data/Indoor/<location>/<condition>/<YYYYMMDD_batchNN>/<modality>/`

Wireless measurements are further grouped by IMCS (for example, `wireless/IMCS_36/`). When the relevant modalities are available, a batch may also include `camera/`, `lidar/`, `alignment.csv`, and `alignment_summary.json`.

**Not every batch includes all three modalities.** Check the dataset manifest and batch-level alignment information before selecting samples for a multimodal task.

### Transmitter-side data

Transmitter-side reference files are stored separately under `data/Tx/IMCSxx/`. The `.mat` files contain `trBlk`, a `TBS × 8` binary `int8` matrix representing transport-block information bits **before UL-SCH encoding**, with one column per UE. 


## Getting Started

1. **Identify the data you need.** Review `metadata/dataset_manifest.csv` and `metadata/acquisition_config.csv` for the available batches, scenarios, and configurations.
2. **Read the data-format documentation.** Consult `docs/` to understand the structure and interpretation of the wireless and multimodal files.
3. **Use the provided examples.** Start with the scripts and instructions in `examples/` to load and inspect the selected files.
4. **Check availability and alignment.** For multimodal experiments, verify that the requested camera/LiDAR data and valid alignment records exist for the selected samples.


## Documentation, Citation, and Updates

Detailed format specifications and dataset notes are provided in `docs/`

**U6G-WISE is an evolving dataset to use.** For new data releases, documentation updates, and related research progress, please follow the official website of __Shanghai Academy of Networked Intelligence__ https://www.sani.ac.cn/.

**A Measured Dataset for ISAC based on 5G Air Inteface (OTA)** This measured ISAC signal dataset is constructed based on 5G air interface. This dataset uses a universal software radio peripheral to run the 5G New Radio (NR) physical layer protocol stack, in which the downlink demodulated reference signal is reused as the sensing signal to execute the data acquisition, including 2 scenarios and 2 sensing modes, totaling 8 groups of data. In each scenario and each sensing mode, channel information of 8 channels in continuous 30 seconds is provided containing both moving sensing target and background environment, and data corresponding to only background environment is also provided. [Follow here to get more details and Dataset download](https://www.scidb.cn/en/detail?dataSetId=4349c4b1f4ed4f2086d780ec3f73e40a)
