#!/usr/bin/env python3
"""Validate recorded timestamp pairing and referenced files; not hardware clock sync."""
import argparse
import csv
import json
import math
import struct
import re
from datetime import datetime
from pathlib import Path
from PIL import Image
from scipy.io import loadmat


def resolve(batch,value,subdir):
    if not value:return None
    rel=Path(value.replace('\\','/'))
    if rel.is_absolute() or '..' in rel.parts:raise ValueError(f'unsafe indexed path {value}')
    return batch/rel if rel.parts[0].lower()==subdir or subdir=='wireless' else batch/subdir/rel


def pcd_points(path):
    with path.open('rb') as f:
        fields={}
        while True:
            line=f.readline()
            if not line:raise ValueError('PCD DATA header missing')
            s=line.decode('ascii').strip()
            if s and not s.startswith('#'):
                key,_,value=s.partition(' ');fields[key]=value
            if s.startswith('DATA '):break
        n=int(fields['POINTS'])
        if n<=0:raise ValueError('PCD has no points')
        names=fields['FIELDS'].split();sizes=list(map(int,fields['SIZE'].split()));types=fields['TYPE'].split()
        counts=list(map(int,fields.get('COUNT',' '.join(['1']*len(names))).split()))
        if not {'x','y','z'}<=set(names):raise ValueError('PCD lacks xyz')
        stride=sum(s*c for s,c in zip(sizes,counts))
        fmt=fields['DATA']
        if fmt=='binary':
            data=f.read(stride*n)
            if len(data)!=stride*n:raise ValueError('truncated binary PCD')
            offsets={};offset=0
            for name,size,count in zip(names,sizes,counts):offsets[name]=offset;offset+=size*count
            xyzfmt={name:('<f' if sizes[names.index(name)]==4 else '<d') for name in ('x','y','z')}
            if any(types[names.index(name)]!='F' or sizes[names.index(name)] not in (4,8) for name in ('x','y','z')):raise ValueError('unsupported xyz PCD encoding')
            if not any(all(math.isfinite(struct.unpack_from(xyzfmt[k],data,i*stride+offsets[k])[0]) for k in ('x','y','z')) for i in range(n)):
                raise ValueError('PCD has no finite xyz point')
        elif fmt=='ascii':
            if not any(all(math.isfinite(float(row.split()[names.index(k)])) for k in ('x','y','z')) for row in (line.decode('ascii') for line in f) if row.strip()):
                raise ValueError('PCD has no finite xyz point')
        else:raise ValueError(f'unsupported PCD DATA {fmt}')
        return n


def validate(batch,r,thresholds):
    fail=[];warn=[];paths={}
    for key,sub in [('wireless_file','wireless'),('camera_prev_file','camera'),('camera_next_file','camera'),('lidar_file','lidar')]:
        try:paths[key]=resolve(batch,r.get(key,''),sub)
        except ValueError as e:fail.append(str(e));paths[key]=None
        q=paths[key]
        if q and not q.is_file():
            relevant='wireless_valid' if sub=='wireless' else 'camera_valid' if sub=='camera' else 'lidar_valid'
            (fail if r.get(relevant,'True')=='True' else warn).append(f'{key} file missing: {q}')
    for key in ('camera_prev_file','camera_next_file'):
        q=paths[key]
        if q and q.is_file():
            try:
                with Image.open(q) as im:im.load()
            except (OSError,ValueError) as e:fail.append(f'{key} image unreadable: {e}')
    q=paths['lidar_file']
    if q and q.is_file():
        try:pcd_points(q)
        except (OSError,ValueError,KeyError,UnicodeError) as e:fail.append(f'lidar unreadable: {e}')
    q=paths['wireless_file']
    if q and q.is_file():
        try:loadmat(q,variable_names=['rxSigUserIn'])['rxSigUserIn']
        except (OSError,ValueError,KeyError,NotImplementedError) as e:fail.append(f'wireless unreadable: {e}')
    try:
        t=datetime.fromisoformat(r['csi_timestamp'])
        def dt(key,field):
            if not r.get(key):return None
            actual=(datetime.fromisoformat(r[key])-t).total_seconds()*1000
            if r.get(field) and not math.isclose(actual,float(r[field]),abs_tol=.01):fail.append(f'{field} differs from timestamps')
            return actual
        prev=dt('camera_prev_timestamp','dt_camera_prev_ms');nxt=dt('camera_next_timestamp','dt_camera_next_ms');lidar=dt('lidar_timestamp','dt_lidar_ms')
        camera_ok=bool(paths['camera_prev_file'] and paths['camera_next_file'] and paths['camera_prev_file'].is_file() and paths['camera_next_file'].is_file() and prev is not None and nxt is not None and -thresholds['camera_each_side']<=prev<=0<=nxt<=thresholds['camera_each_side'] and r.get('camera_adjacent','True')=='True')
        lidar_ok=bool(paths['lidar_file'] and paths['lidar_file'].is_file() and lidar is not None and abs(lidar)<=thresholds['lidar_nearest'])
        wireless_ok=bool(paths['wireless_file'] and paths['wireless_file'].is_file())
        if prev is not None and nxt is not None and prev>nxt:fail.append('camera frame order reversed')
        for key,actual in [('camera_valid',camera_ok),('lidar_valid',lidar_ok),('multimodal_valid',camera_ok and lidar_ok and wireless_ok)]:
            if r.get(key) not in ('True','False'):fail.append(f'{key} invalid flag')
            elif (r[key]=='True')!=actual:fail.append(f'{key} inconsistent with timestamps/record')
        if 'wireless_valid' in r and (r['wireless_valid']=='True')!=wireless_ok:fail.append('wireless_valid inconsistent')
        if not camera_ok or not lidar_ok or not wireless_ok:warn.append('known incomplete pairing')
        match=re.search(r'_(\d{4})_\d{8}_\d{6}_\d{3}\.mat$',r.get('wireless_file',''))
        if match and int(match.group(1))!=int(r['original_wireless_index']):fail.append('original_wireless_index differs from wireless filename')
        if r.get('target_wireless_index') and int(r['target_wireless_index'])!=int(r['sample_id']):fail.append('target_wireless_index differs from sample_id')
        if paths['camera_prev_file'] and paths['camera_prev_file']==paths['camera_next_file']:fail.append('camera frames are identical')
    except (ValueError,KeyError) as e:fail.append(f'timestamp/threshold error: {e}')
    return ('FAIL' if fail else 'WARN' if warn else 'PASS'),fail+warn


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('batch',type=Path,help='batch containing alignment.csv and alignment_summary.json')
    p.add_argument('--sample-id',help='one sample_id; omit to stream entire batch')
    a=p.parse_args()
    try:
        summary=json.loads((a.batch/'alignment_summary.json').read_text(encoding='utf-8'))
        thresholds=summary['thresholds_ms']
        with (a.batch/'alignment.csv').open(encoding='utf-8-sig',newline='') as f:
            counts={'PASS':0,'WARN':0,'FAIL':0};seen=set();found=False
            for rownum,r in enumerate(csv.DictReader(f),start=1):
                sid=r.get('sample_id','');number=r.get('original_wireless_index','')
                if a.sample_id and sid!=a.sample_id:continue
                found=True;status,notes=validate(a.batch,r,thresholds)
                if not sid or sid in seen or not number.isdigit() or (sid.isdigit() and int(sid)!=rownum):
                    status='FAIL';notes.append('sample_id or original index inconsistency')
                seen.add(sid);counts[status]+=1
                print(f'{status} sample_id={sid} original_wireless_index={number}'+(': '+'; '.join(notes) if notes else ''))
            if not found:p.exit(2,f'FAIL: sample_id not found: {a.sample_id}\n')
            print('SUMMARY '+' '.join(f'{k}={v}' for k,v in counts.items()))
            raise SystemExit(1 if counts['FAIL'] else 0)
    except (OSError,KeyError,ValueError) as e:p.exit(2,f'FAIL: {e}\n')


if __name__=='__main__':main()
