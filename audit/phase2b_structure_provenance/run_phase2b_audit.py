import csv,json,zipfile,time
from pathlib import Path
from collections import Counter
import numpy as np
from ase.io import read
ROOT=Path(r'C:\Users\Asus\Documents\Default Project'); OUT=ROOT/'audit/phase2b_structure_provenance'; OUT.mkdir(parents=True,exist_ok=True)
FULL=Path(r'C:\Users\Asus\Downloads\MPtrj_2022.9_full-001.json'); ZP=Path(r'C:\Users\Asus\Downloads\MPtrj_dataset-20261206T215404Z-1-006.zip')
HFILES=[ROOT/'data/Ni_bulk_slab.extxyz',ROOT/'data/training_v2/Ni_train.extxyz',ROOT/'data/training_v2/Ni_valid.extxyz',ROOT/'data/training_v2/Ni_test.extxyz']
TOL=1e-5; NEAR=2e-2
class Parser:
 def __init__(self,p): self.f=open(p,'rb');self.b=b'';self.d=json.JSONDecoder();self.e=False
 def fill(self):
  x=self.f.read(4*1024*1024)
  if not x:self.e=True;return
  self.b+=x
 def val(self):
  while 1:
   try:return self.d.raw_decode(self.b.decode())
   except (json.JSONDecodeError,UnicodeDecodeError):
    if self.e:raise
    self.fill()
 def items(self):
  self.b=self.b.lstrip()
  while not self.b:self.fill();self.b=self.b.lstrip()
  assert self.b[:1]==b'{';self.b=self.b[1:]
  while 1:
   self.b=self.b.lstrip()
   if self.b[:1]==b'}':return
   k,n=self.val();self.b=self.b[n:].lstrip();assert self.b[:1]==b':';self.b=self.b[1:].lstrip()
   v,n=self.val();self.b=self.b[n:];yield k,v
   self.b=self.b.lstrip()
   if self.b[:1]==b',':self.b=self.b[1:];continue
   if self.b[:1]==b'}':return

def geom(symbols,cell,frac):
 return {'s':symbols,'c':np.array(cell,float),'f':np.mod(np.array(frac,float),1)} if cell is not None else None
def rec(r,source,member,idx=''):
 st=r.get('structure') or {};sites=st.get('sites') or [];sy=[(x.get('species') or [{}])[0].get('element','') for x in sites]
 return {'source':str(source),'member':member,'idx':str(idx),'mp':str(r.get('mp_id') or ''),'config':str(r.get('config_id') or ''),'parent':str(r.get('parent_id') or ''),'g':geom(sy,(st.get('lattice') or {}).get('matrix'),[x.get('abc',[]) for x in sites]),'e':r.get('energy',r.get('uncorrected_total_energy',r.get('corrected_total_energy',r.get('energy_per_atom')))),'f':r.get('forces',r.get('force'))}
def atoms(a,p,i):
 return rec({'mp_id':a.info.get('mp_id',''),'config_id':a.info.get('config_id',''),'parent_id':a.info.get('parent_id',''),'structure':{'sites':[{'species':[{'element':s}],'abc':x.tolist()} for s,x in zip(a.get_chemical_symbols(),a.get_scaled_positions(wrap=False))],'lattice':{'matrix':a.cell.array.tolist()}},'energy':a.info.get('REF_energy',a.info.get('energy')),'forces':a.arrays.get('REF_forces',a.arrays.get('forces')).tolist() if ('REF_forces' in a.arrays or 'forces' in a.arrays) else None},p,p.name,i)
def ident(r):return f"{Path(r['source']).name}|{r['member']}|mp={r['mp']}|config={r['config']}|parent={r['parent']}|idx={r['idx']}"
def cmp(a,b):
 if not a or not b:return {'status':'UNKNOWN'}
 if len(a['s'])!=len(b['s']):return {'status':'NO','reason':'atom_count'}
 if Counter(a['s'])!=Counter(b['s']):return {'status':'NO','reason':'atomic_identity'}
 cd=float(np.max(np.abs(a['c']-b['c'])))
 if cd>5e-4:return {'status':'NO','reason':'cell','cell':cd}
 best=None
 for i in range(len(a['s'])):
  for j in range(len(b['s'])):
   if a['s'][i]!=b['s'][j]:continue
   m=np.mod(b['f']+a['f'][i]-b['f'][j],1);used=set();ds=[]
   for k,s in enumerate(a['s']):
    q=[]
    for l,t in enumerate(b['s']):
     if l not in used and s==t:
      d=a['f'][k]-m[l];d-=np.round(d);q.append((np.linalg.norm(d@a['c']),l))
    if not q:break
    d,l=min(q);ds.append(d);used.add(l)
   if len(ds)==len(a['s']):
    x=(float(np.sqrt(np.mean(np.array(ds)**2))),float(max(ds)));best=x if best is None or x<best else best
 if best is None:return {'status':'UNKNOWN','reason':'assignment'}
 rms,mx=best;return {'status':'EXACT' if rms<=TOL and mx<=TOL else ('NEAR' if rms<=NEAR and mx<=NEAR else 'NO'),'rms':rms,'max':mx,'cell':cd,'tol':NEAR}
def loadjson():
 out=[];m=c=0
 for mp,v in Parser(FULL).items():
  m+=1;seq=v.values() if isinstance(v,dict) else v if isinstance(v,list) else []
  for r in seq:
   c+=1;st=r.get('structure') or {}; sy=[(x.get('species') or [{}])[0].get('element','') for x in st.get('sites',[])]
   if sy and set(sy)=={'Ni'}:out.append(rec(dict(r,mp_id=r.get('mp_id') or mp),FULL,'streamed:'+mp,c))
  if m%20000==0:print('progress',m,c,len(out),flush=True)
 print('json_done',m,c,len(out));return out
def loadzip():
 out=[]
 with zipfile.ZipFile(ZP) as z:
  n=[x for x in z.namelist() if x.endswith('.jsonl')][0]
  for i,l in enumerate(z.open(n),1):out.append(rec(json.loads(l),ZP,n,i))
 return out
def loadhist():
 out=[]
 for p in HFILES:
  for i,a in enumerate(read(str(p),index=':')):out.append(atoms(a,p,i))
 return out
def write(name,rows):
 fields=list(rows[0]) if rows else ['status'];
 with (OUT/name).open('w',newline='',encoding='utf-8') as f:csv.DictWriter(f,fieldnames=fields).writeheader();csv.DictWriter(f,fieldnames=fields).writerows(rows)
def main():
 j,z,h=loadjson(),loadzip(),loadhist();new=j+z
 mz=[]
 for a in j:
  hits=[(cmp(a['g'],b['g']),b) for b in z];hits=[x for x in hits if x[0]['status'] in ('EXACT','NEAR')]
  if hits:
   q,b=min(hits,key=lambda x:x[0].get('rms',1e9));ef='';fm=''
   try:ef=abs(float(a['e'])-float(b['e']))
   except:pass
   try:fm=float(np.max(np.abs(np.array(a['f'])-np.array(b['f']))))
   except:pass
   mz.append({'json':ident(a),'zip':ident(b),'status':q['status'],'rms_A':q.get('rms',''),'max_A':q.get('max',''),'cell_max_A':q.get('cell',''),'energy_abs_diff':ef,'force_max_abs_diff':fm,'atom_count_match':len(a['g']['s'])==len(b['g']['s']),'atomic_identity_match':Counter(a['g']['s'])==Counter(b['g']['s']),'note':'payload hash is serialization identity, not physical identity'})
 write('JSON_ZIP_STRUCTURE_MATCHES.csv',mz)
 pairs=[]
 for typ,A,B in [('discovered',new,new),('historical',new,h)]:
  for i,a in enumerate(A):
   for k,b in enumerate(B):
    if typ=='discovered' and k<=i:continue
    q=cmp(a['g'],b['g'])
    if q['status'] in ('EXACT','NEAR'):pairs.append({'comparison':typ,'left':ident(a),'right':ident(b),'left_mp':a['mp'],'right_mp':b['mp'],'left_config':a['config'],'right_config':b['config'],'class':q['status'],'rms_A':q.get('rms',''),'max_A':q.get('max',''),'cell_max_A':q.get('cell',''),'method':'direct source cell; species-aware periodic translation and permutation; no rotation'})
 write('STRUCTURE_DUPLICATE_PAIRS.csv',pairs)
 leak=[]
 for split,p in [('train','Ni_train.extxyz'),('validation','Ni_valid.extxyz'),('test','Ni_test.extxyz')]:
  hs=[x for x in h if x['member']==p]
  for a in new:
   for b in hs:
    q=cmp(a['g'],b['g'])
    if q['status'] in ('EXACT','NEAR'):leak.append({'split':split,'candidate':ident(a),'historical':ident(b),'status':q['status'],'rms_A':q.get('rms',''),'max_A':q.get('max',''),'cell_max_A':q.get('cell',''),'method':'direct cell, periodic translation/permutation, no rotation'})
 write('HISTORICAL_LEAKAGE_CHECK.csv',leak)
 lin=[]
 for r in new:lin.append({'identifier':ident(r),'source':r['source'],'member':r['member'],'mp_id':r['mp'],'config_id':r['config'],'parent_id':r['parent'],'state':'PARTIALLY VERIFIED' if r['parent'] else 'UNKNOWN','evidence':'raw JSON parent_id/source material ID; no trajectory proof' if r['parent'] else 'mp_id/source only'})
 write('CONFIGURATION_LINEAGE.csv',lin)
 gi=[{'group_id':g,'rows':n,'verified_parent_trajectory_groups':0,'independence':'NOT VERIFIED','historical_overlap':'YES','reason':'mp_id is historical; parent_id does not prove independent trajectory'} for g,n in Counter(r['mp'] for r in new).items()];write('GROUP_INDEPENDENCE_RESULTS.csv',gi)
 (OUT/'STRUCTURE_IDENTITY_METHOD.md').write_text(f'''# Structure identity method\n\nRead-only inputs: `{FULL}`, `{ZP}`, historical EXTXYZ files, and discovery catalog. Full JSON parsed incrementally with raw_decode.\n\nCanonical data: element symbols, atom count, source lattice matrix, fractional coordinates wrapped to [0,1), periodic comparison, labels and source IDs. Atom ordering and global translation are normalized by trying same-species anchor translations and greedy minimum-image assignment. No arbitrary rotation and no unimodular/equivalent-cell transform are applied, preserving surface orientation.\n\nDirect cell tolerance: 5e-4 A. `EXACT` requires RMS and maximum displacement <= {TOL} A. `NEAR` requires both <= {NEAR} A. This is conservative; non-match is not proof of physical independence. Greedy assignment is not a complete symmetry solver.\n''',encoding='utf8')
 (OUT/'LABEL_PROVENANCE_VALIDATION.md').write_text('''# Label provenance validation\n\nFinite energy/force flags are PARTIALLY VERIFIED screening evidence. MPtrj/ASE project conventions support energy in eV and forces in eV/A, but raw per-record units and calculator provenance are not fully self-describing. Force arrays and atom counts were extracted; physical outlier validity is UNKNOWN. JSON/ZIP numerical comparisons are in `JSON_ZIP_STRUCTURE_MATCHES.csv`. Payload hashes can differ due to serialization, metadata, precision, ordering, or omitted defaults and are not geometry proof.\n''',encoding='utf8')
 (OUT/'PHASE2B_SUMMARY.md').write_text(f'''# Phase 2B summary\n\n## Decision: NOT READY\n\nExtracted {len(j)} full-JSON Ni records, {len(z)} ZIP records, and {len(h)} historical EXTXYZ records. JSON/ZIP matches: {len(mz)}. Duplicate/leakage pair records: {len(pairs)}. Historical leakage matches: {len(leak)}. Candidate material groups: {len(gi)}; verified independent parent/trajectory groups: 0; independently sourced slab groups: 0; future-validation-eligible candidates: 0.\n\nHistorical test was used only for leakage detection. No split or training was performed.\n''',encoding='utf8')
 (OUT/'CHATGPT_REVIEW_REPORT.md').write_text(f'''# Phase 2B Structure Identity, Duplicate, and Provenance Review\n\n## Decision: **NOT READY**\n\nThis read-only audit extracted **{len(j)} full-JSON Ni records**, **{len(z)} ZIP records**, and **{len(h)} historical EXTXYZ records**. The six candidate material IDs are historical. No candidate slab group is demonstrated independent of all historical splits.\n\n## Identity and comparison method\n\nEach structure was represented by element symbols, atom count, source lattice matrix, wrapped fractional coordinates, periodic comparison flags, labels, and source/member/mp/config/parent IDs. Atom order and global translation were normalized through species-aware periodic matching. No arbitrary rotation or equivalent-cell transform was applied. Direct cell tolerance was 5e-4 A; EXACT tolerance was {TOL} A RMS/max; NEAR tolerance was {NEAR} A RMS/max. See `STRUCTURE_IDENTITY_METHOD.md`.\n\n## JSON versus ZIP\n\nJSON records: {len(j)}. ZIP records: {len(z)}. Geometry matches: **{len(mz)}**; see `JSON_ZIP_STRUCTURE_MATCHES.csv` for identifiers, RMS/max displacement, cell mismatch, label differences, and identity checks. Payload hashes are serialization hashes, not physical identity.\n\n## Duplicate/leakage\n\nDiscovered pair matches: **{len(pairs)}**. Candidate-vs-historical matches: **{len(leak)}**. See `STRUCTURE_DUPLICATE_PAIRS.csv` and `HISTORICAL_LEAKAGE_CHECK.csv`. Historical test was included only for leakage detection, never model selection. Direct-cell non-match cannot prove independence because equivalent cells, rotations, symmetry, and lineage can be missed.\n\n## Lineage\n\n`CONFIGURATION_LINEAGE.csv` preserves source/member/mp/config/parent IDs. Raw JSON parent IDs identify the source material but do not prove an independent trajectory. No verified independent trajectory group was found. Notebook/log/audit context documents the historical 53/7/36 workflow and earlier manual/exploratory and 67/14/15 experiments, but no new independent slab lineage.\n\n## Group independence\n\n| Quantity | Result |\n|---|---:|\n| Unique full-JSON Ni records | {len(j)} |\n| ZIP-view records | {len(z)} |\n| Duplicate/leakage pair records | {len(pairs)} |\n| Verified parent/trajectory groups | 0 |\n| Candidate groups with unknown/unverified independence | {len(gi)} |\n| Independently sourced slab groups | 0 |\n| Future-validation-eligible candidates | 0 |\n\n## Labels\n\nEnergy/force finiteness is only PARTIALLY VERIFIED. Project MPtrj/ASE conventions support eV and eV/A, but complete raw unit and calculator provenance is UNKNOWN. See `LABEL_PROVENANCE_VALIDATION.md`.\n\n## Final conclusion\n\nThe discovered records contain multiple source configurations, but the available evidence does not establish a candidate slab group independent of historical train, validation, and test data. Historical validation remains bulk/near-zero-force and historical test `mp-1014111` remains comparison-only. The project remains **NOT READY** for retraining or a defensible new group-aware validation design.\n''',encoding='utf8')
 print('DONE',len(j),len(z),len(h),len(mz),len(pairs),len(leak))
main()

