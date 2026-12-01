#!/usr/bin/env python3
"""Stream per-file Tx/Rx MAT checks without decoding PUSCH."""
import argparse
import re
from pathlib import Path
import numpy as np
from scipy.io import loadmat


def check(path, kind):
    issues=[]
    if not path.is_file(): return 'FAIL', ['missing file']
    key='trBlk' if kind=='tx' else 'rxSigUserIn'
    try:
        data=loadmat(path, variable_names=[key])
        if key not in data: return 'FAIL', [f'missing {key}']
        x=data[key]
        if kind=='tx':
            if x.ndim!=2 or x.shape[1]!=8: issues.append('expected [bits,8 UE slots]')
            if x.dtype!=np.int8: issues.append(f'expected int8, got {x.dtype}')
            if x.size and not np.isin(x,[0,1]).all(): issues.append('values outside {0,1}')
        else:
            if x.shape!=(2,1664,28,8): issues.append(f'unexpected Rx shape {x.shape}')
            if x.dtype!=np.complex64: issues.append(f'expected complex64, got {x.dtype}')
        if not x.size: issues.append('empty array')
        elif not np.isfinite(x).all(): issues.append('NaN or Inf')
        elif not np.any(x): issues.append('entire array is zero')
        if issues: return 'FAIL', issues
        warn=[]
        if kind=='rx':
            inactive=[i for i in range(x.shape[-1]) if not np.any(x[...,i])]
            if inactive: warn.append(f'zero UE slots {inactive} (may be inactive)')
        return ('WARN' if warn else 'PASS'), warn
    except (OSError, ValueError, NotImplementedError) as e: return 'FAIL',[f'unreadable MAT: {e}']


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('path',type=Path,help='single MAT, IMCS directory, batch directory, or data tree')
    p.add_argument('--kind',choices=('tx','rx'),required=True)
    p.add_argument('--max-files',type=int,help='optional limit for a quick scan')
    a=p.parse_args()
    paths=[a.path] if a.path.is_file() or not a.path.exists() else sorted(a.path.rglob('*.mat'))
    if a.max_files is not None:
        if a.max_files<1: p.error('--max-files must be positive')
        paths=paths[:a.max_files]
    if not paths: p.exit(2,'FAIL: no MAT files found\n')
    counts={'PASS':0,'WARN':0,'FAIL':0}; numbers={}
    for path in paths:
        status,notes=check(path,a.kind)
        match=re.search(r'_(\d{4})_\d{8}_\d{6}_\d{3}\.mat$',path.name) if a.kind=='rx' else re.search(r'_(\d{4})\.mat$',path.name)
        if match:
            group=path.parent
            number=int(match.group(1)); key=(group,number)
            if key in numbers:
                status='WARN' if status=='PASS' else status
                notes.append(f'duplicate file number {number}')
            numbers[key]=path
        else:
            status='WARN' if status=='PASS' else status
            notes.append('filename number not recognized')
        counts[status]+=1
        print(f'{status} {path}' + (': '+ '; '.join(notes) if notes else ''))
    print('SUMMARY '+' '.join(f'{k}={v}' for k,v in counts.items()))
    raise SystemExit(1 if counts['FAIL'] else 0)


if __name__=='__main__': main()
