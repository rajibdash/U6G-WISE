#!/usr/bin/env python3
"""Extract stored U6G-WISE transport-block bits or frequency-domain Rx values."""
import argparse
from pathlib import Path
import numpy as np
from scipy.io import loadmat


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('mat', type=Path, help='Tx or Rx .mat file')
    p.add_argument('--kind', choices=('tx', 'rx'), required=True)
    p.add_argument('--ue', type=int, default=0, help='zero-based UE slot (0..7)')
    p.add_argument('--rx-channel', type=int, help='zero-based Rx channel (Rx only)')
    p.add_argument('--symbol', type=int, help='zero-based OFDM symbol (Rx only)')
    p.add_argument('--subcarriers', nargs=2, type=int, metavar=('START', 'STOP'), help='zero-based half-open range (Rx only)')
    p.add_argument('--save', type=Path, help='new .npy output; existing file is never overwritten')
    a = p.parse_args()
    try:
        if not a.mat.is_file(): raise ValueError(f'file not found: {a.mat}')
        if a.kind == 'tx' and (a.rx_channel is not None or a.symbol is not None or a.subcarriers):
            raise ValueError('Rx selectors cannot be used with Tx')
        key = 'trBlk' if a.kind == 'tx' else 'rxSigUserIn'
        values = loadmat(a.mat, variable_names=[key])
        if key not in values: raise ValueError(f'missing variable {key}')
        x = values[key]
        expected_ndim = 2 if a.kind == 'tx' else 4
        if x.ndim != expected_ndim: raise ValueError(f'{key} expected {expected_ndim} dimensions; got {x.shape}')
        if not 0 <= a.ue < x.shape[-1]: raise ValueError(f'UE slot out of range: 0..{x.shape[-1]-1}')
        if a.kind == 'tx':
            out = x[:, a.ue]
            print('semantic: uncoded transport-block information bits, not an OFDM waveform')
        else:
            if a.rx_channel is not None and not 0 <= a.rx_channel < x.shape[0]: raise ValueError('Rx channel out of range')
            if a.symbol is not None and not 0 <= a.symbol < x.shape[2]: raise ValueError('OFDM symbol out of range')
            start, stop = a.subcarriers or (0, x.shape[1])
            if not 0 <= start < stop <= x.shape[1]: raise ValueError('invalid half-open subcarrier range')
            out = x[:, start:stop, :, a.ue]
            if a.rx_channel is not None: out = out[a.rx_channel]
            if a.symbol is not None: out = out[..., a.symbol]
        print(f'variable={key} source_shape={x.shape} extracted_shape={out.shape} dtype={out.dtype}')
        print(f'finite={np.isfinite(out).all()} nonzero={np.count_nonzero(out)}/{out.size}')
        if a.kind == 'tx': print(f'ones={np.count_nonzero(out)} zeros={out.size-np.count_nonzero(out)}')
        else: print(f'abs_min={np.abs(out).min():.6g} abs_max={np.abs(out).max():.6g} abs_mean={np.abs(out).mean():.6g}')
        if a.save:
            with a.save.open('xb') as f: np.save(f, out)
            print(f'saved={a.save}')
    except (OSError, ValueError, KeyError, NotImplementedError) as e:
        p.exit(2, f'FAIL: {e}\n')


if __name__ == '__main__': main()
