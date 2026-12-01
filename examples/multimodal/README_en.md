# Wireless examples

Extract Tx `trBlk` information bits or Rx `rxSigUserIn` frequency-domain samples, and validate MAT structure and values one file at a time.

Requirements: Python 3.9+, NumPy, SciPy. Run these commands from the downloaded U6G-WISE root, with `examples/` placed there.

```bash
python examples/wireless/extract_wireless.py "data/Tx/IMCS16/trBlk_8UE_1Tx_IMCS16_0001.mat" --kind tx --ue 0
python examples/wireless/extract_wireless.py "data/Indoor/Corridor/LOS/20261022_batch01/wireless/IMCS16/rxSig_4UE_1Tx2Rx_IMCS16_0001_20261022_133221_860.mat" --kind rx --ue 0 --rx-channel 0 --symbol 0 --subcarriers 0 16
python examples/wireless/validate_wireless.py "data/Tx/IMCS16" --kind tx --max-files 1
```

Extraction prints shape, dtype, and basic statistics. `--save result.npy` creates a new NumPy file without overwriting one. Validation prints PASS/WARN/FAIL per file and exits nonzero on FAIL. Use `--kind rx` for an Rx MAT or batch directory.

Indices are zero based; the subcarrier range is half open.