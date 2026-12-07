from __future__ import annotations
import argparse, json
from pathlib import Path
import sys
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT))
import pandas as pd
from src.data_loader import load_final_splits
from src.mace_inference import load_calculator, predict_structure
from src.force_metrics import evaluate_structures
from src.visualization import make_force_figure

def main():
    p=argparse.ArgumentParser()
    p.add_argument('--data-dir',default='data'); p.add_argument('--model',default='artifacts/Ni_bulk_slab_group_v2.model')
    p.add_argument('--output-dir',default='final_work/demonstrator/rendered'); p.add_argument('--vector-scale',type=float,default=.18)
    a=p.parse_args(); out=Path(a.output_dir); out.mkdir(parents=True,exist_ok=True)
    splits=load_final_splits(a.data_dir); calc=load_calculator(a.model)
    # Evaluate all historical test configurations; visualize fixed representatives from slab test and bulk validation.
    predictions=[]
    for split in ('test','valid'):
        for x in splits[split]:
            r=predict_structure(x,calc); r['_split']=split; predictions.append(r)
    rows=evaluate_structures(predictions)
    for r,row in zip(predictions,rows): row['split']=r['_split']
    pd.DataFrame(rows).to_csv(out/'all_evaluated_metrics.csv',index=False)
    # Fixed, documented representatives: first and middle historical slab entries,
    # plus the first bulk validation entry. No metric-based selection is used.
    reps=[]
    slab=[r for r in predictions if r['_split']=='test']
    bulk=[r for r in predictions if r['_split']=='valid']
    if slab: reps.append(slab[0])
    if len(slab)>1: reps.append(slab[len(slab)//2])
    if bulk: reps.append(bulk[0])
    html=[]
    for r in reps:
        cid=r['atoms'].info.get('config_id','unknown'); path=out/f'force_comparison_{cid}.html'
        fig=make_force_figure(r,a.vector_scale); fig.update_layout(title=f'{cid} ({r["_split"]}) — DFT red / MACE blue; scale={a.vector_scale} Å per (eV/Å)')
        fig.write_html(path,include_plotlyjs=True); html.append(str(path.resolve()))
    summary={'model':str(Path(a.model).resolve()),'evaluated_configurations':len(predictions),'historical_test_configurations':len(splits['test']),'validation_configurations':len(splits['valid']),'visualizations':html,'vector_scale_A_per_eV_A':a.vector_scale,'selection_policy':'fixed first/middle representatives; no metric-based selection; historical test comparison-only'}
    (out/'run_summary.json').write_text(json.dumps(summary,indent=2),encoding='utf-8')
    table=pd.DataFrame(rows).to_html(index=False,classes='metrics')
    (out/'index.html').write_text(f'''<!doctype html><html><head><meta charset="utf-8"><title>MACE-Ni demonstrator</title><style>body{{font-family:Arial;background:#111;color:#eee;padding:2em}}a{{color:#6db3ff}}table{{border-collapse:collapse;font-size:12px}}td,th{{border:1px solid #555;padding:4px}}</style></head><body><h1>MACE-Ni CPU demonstrator</h1><p>DFT vectors are red; MACE vectors are blue. Display scale: {a.vector_scale} Å per (eV/Å). Historical test is comparison-only.</p><h2>Representative configurations</h2><ul>{''.join(f'<li><a href="{Path(x).name}">{Path(x).stem}</a></li>' for x in html)}</ul><h2>All evaluated configurations (energy and force metrics)</h2>{table}</body></html>''',encoding='utf-8')
    (out/'RUN_GUIDE.md').write_text('''# HTML demonstrator run guide\n\nOpen `index.html` in a browser. It links fixed representatives from the historical slab test and bulk validation group and includes a summary table for all 43 evaluated configurations. Red vectors are DFT reference forces; blue vectors are MACE forces. The displayed vector scale is recorded in `run_summary.json` and changes visualization only. The historical test remains comparison-only.\n''',encoding='utf-8')
    print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
