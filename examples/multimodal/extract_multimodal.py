#!/usr/bin/env python3
"""Read an existing U6G-WISE alignment record and selected modality files."""
import argparse
import csv
import json
from pathlib import Path
from PIL import Image
from scipy.io import loadmat


def resolve(batch, value, subdir):
    if not value: return None
    rel=Path(value.replace('\\','/'))
    if rel.is_absolute() or '..' in rel.parts: raise ValueError(f'unsafe indexed path: {value}')
    return batch/rel if rel.parts[0].lower()==subdir or subdir=='wireless' else batch/subdir/rel


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('batch',type=Path,help='acquisition batch containing alignment.csv')
    p.add_argument('sample_id',help='sample_id from alignment.csv, e.g. 000001')
    p.add_argument('--modalities',nargs='+',choices=('wireless','camera','lidar'),default=['wireless','camera','lidar'])
    a=p.parse_args()
    try:
        with (a.batch/'alignment.csv').open(encoding='utf-8-sig',newline='') as f:
            rows=[r for r in csv.DictReader(f) if r['sample_id']==a.sample_id]
        if len(rows)!=1: raise ValueError(f'sample_id {a.sample_id}: found {len(rows)} records')
        r=rows[0]; report={'sample_id':a.sample_id,'alignment_status':r.get('alignment_status','UNVERIFIED'),
            'timestamps':{k:r.get(k,'') for k in ('csi_timestamp','camera_prev_timestamp','camera_next_timestamp','lidar_timestamp')},
            'dt_ms':{k:r.get(k,'') for k in ('dt_camera_prev_ms','dt_camera_next_ms','dt_lidar_ms')},
            'validity':{k:r.get(k,'') for k in ('wireless_valid','camera_valid','lidar_valid','multimodal_valid')}}
        files={}
        for modality,keys in [('wireless',['wireless_file']),('camera',['camera_prev_file','camera_next_file']),('lidar',['lidar_file'])]:
            if modality not in a.modalities: continue
            for key in keys:
                q=resolve(a.batch,r.get(key,''),modality)
                if q is None: files[key]={'status':'missing in alignment record'};continue
                item={'path':str(q),'exists':q.is_file()}
                if q.is_file():
                    try:
                        if modality=='wireless':
                            x=loadmat(q,variable_names=['rxSigUserIn'])['rxSigUserIn'];item.update(shape=list(x.shape),dtype=str(x.dtype))
                        elif modality=='camera':
                            with Image.open(q) as im: im.load();item.update(format=im.format,mode=im.mode,size=im.size)
                        else:
                            with q.open('rb') as f:
                                header=[]
                                while True:
                                    line=f.readline()
                                    if not line: raise ValueError('PCD DATA header missing')
                                    s=line.decode('ascii').strip();header.append(s)
                                    if s.startswith('DATA '): break
                            item['pcd_header']={k:v for k,v in (s.split(' ',1) for s in header if ' ' in s and not s.startswith('#')) if k in ('POINTS','FIELDS','DATA')}
                    except (OSError,ValueError,KeyError,UnicodeError) as e: item['read_error']=str(e)
                files[key]=item
        report['files']=files
        if r.get('multimodal_valid')!='True': report['notice']='known incomplete pairing in alignment record; inspect validity flags'
        print(json.dumps(report,ensure_ascii=False,indent=2))
    except (OSError,ValueError,KeyError) as e: p.exit(2,f'FAIL: {e}\n')


if __name__=='__main__': main()
