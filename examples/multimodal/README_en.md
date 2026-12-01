# Multimodal examples

Use a batch's existing `alignment.csv` to locate one `sample_id`'s Wireless sample, bracketing Camera frames, and LiDAR cloud. Validate index, timestamps, and files with that batch's `alignment_summary.json` thresholds.

Requirements: Python 3.9+, NumPy, SciPy, Pillow. Run these commands from the downloaded U6G-WISE root, with `examples/` placed there.

```bash
python examples/multimodal/extract_multimodal.py "data/Indoor/Corridor/LOS/20261022_batch01" 000001 --modalities camera lidar
python examples/multimodal/validate_multimodal.py "data/Indoor/Corridor/LOS/20261022_batch01" --sample-id 000001
```

Extraction prints JSON with timestamps, signed millisecond differences, validity flags, file paths, and read information. Incomplete records are identified. Validation prints PASS/WARN/FAIL; omit `--sample-id` to process the batch record by record. An incomplete pairing consistent with the index is WARN; an error is FAIL.


