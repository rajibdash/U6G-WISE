# Multimodal Timestamp Alignment

For acquisitions containing multiple modalities, U6G-WISE uses **approximate alignment based on wireless sample timestamps**. Each wireless sample is associated with the two adjacent RGB frames immediately before and after its timestamp, and the LiDAR point cloud with the nearest timestamp. A complete match follows **Wireless : Camera : LiDAR = 1 : 2 : 1**.

Within each acquisition batch, `alignment.csv` provides sample-level file associations, relative time differences, and validity flags; `alignment_summary.json` provides alignment statistics and the filtering thresholds applied to that batch. Users should follow the CSV mappings and validity flags to select complete multimodal samples. Time differences are defined as **sensor timestamp minus wireless timestamp**.

Matching is based on recorded timestamps. **Strict cross-device clock synchronization has not been independently verified**; reported timestamp differences should not be interpreted as validated physical synchronization errors.
