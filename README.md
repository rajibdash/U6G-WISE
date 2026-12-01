# U6G-WISE

The current repo contains a Real-World Multimodal Dataset for Wireless AI Research in the Upper 6 GHz Band (U6G) case.

**A Real-World Multimodal Dataset for Wireless AI Research in the Upper 6 GHz Band**

U6G-WISE (Wireless, Imaging, and Spatial Sensing of Environments) is an open dataset collected in real indoor environments in the upper 6 GHz (U6G) band. It brings together wireless measurements, camera images, and LiDAR point clouds to support research on wireless AI using real-world data.

The current dataset contains **more than 44,000 valid data samples**, covering **over 20 combinations of indoor scenarios and wireless configurations**. Rather than providing only derived channel representations, U6G-WISE also makes lower-level **received OFDM symbol data** available, enabling researchers to __investigate a broader range of physical-layer algorithms__.

> **Dataset status:** U6G-WISE is under continued development. Data coverage, documentation, and examples may be expanded in subsequent releases.

## Highlights

- **Real-world U6G measurements:** Wireless data acquired from an actual transmission-and-reception platform, rather than generated solely by simulation.
- **Three data modalities:** Wireless signals, camera images, and LiDAR point clouds, with alignment information provided for applicable acquisition batches.
- **Diverse indoor conditions:** Measurements from office rooms and a corridor, including line-of-sight (LoS), non-line-of-sight (NLoS), static, and moving conditions.
- **Lower-level wireless data:** Received frequency-domain OFDM symbols support research beyond channel-only datasets, including AI-based receiver processing.
- **Multiple wireless configurations:** Data are organized by acquisition batch and IMCS, with transmitter-side reference information provided separately.

## Dataset Organization

```text

U6G-WISE/
├── README_en.md
├── metadata/
│   ├── dataset_manifest.csv
│   └── acquisition_config.csv
├── docs/
├── examples/
    ├── multimodal/
    ├── wireless/
└── data/
    ├── Indoor/
    │   ├── Corridor/
    │   ├── Rm501/
    │   └── Rm502/
    └── Tx/
        ├── IMCS07/
        ├── IMCS14/
        ├── IMCS16/
        ├── IMCS19/
        ├── IMCS29/
        └── IMCS36/

```

| Path | Contents |
|---|---|
| `data/Indoor/` | Receive-side wireless measurements and, where available, aligned camera and LiDAR data; organized by physical location, scenario condition, and acquisition batch |
| `data/Tx/` | Transmitter-side reference data grouped by IMCS |
| `metadata/dataset_manifest.csv` | Inventory of dataset files and samples |
| `metadata/acquisition_config.csv` | Acquisition configurations associated with the released data |
| `docs/` | Detailed documentation of dataset structure, wireless signal formats, frame structure, and multimodal alignment |
| `examples/` | Example code for loading, validating, and processing the data |

For a detailed directory tree and file-naming rules, see `docs/dataset_structure_en.md` (or `docs/dataset_structure_zh.md`).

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
