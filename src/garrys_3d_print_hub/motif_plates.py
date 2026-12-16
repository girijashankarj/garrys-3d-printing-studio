import json
import zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from .motifs import motif_masks
from .mesh import mask_to_mesh, write_ascii_stl

def generate_motif_plates(config, output):
    output=Path(output); output.mkdir(parents=True,exist_ok=True)
    plate=config['plate']; panel=config['panel']; masks=motif_masks()
    pw=int(panel['width_mm']); ph=int(panel['depth_mm'])
    cols=max(1,int((plate['width_mm']-2*plate['margin_mm']+plate['gap_mm'])//(pw+plate['gap_mm'])))
    rows=max(1,int((plate['depth_mm']-2*plate['margin_mm']+plate['gap_mm'])//(ph+plate['gap_mm'])))
    per=cols*rows; needed=int(plate.get('count',3))
    if per*needed<len(masks): raise ValueError('Not enough plate capacity for all motifs')
    for pi in range(needed):
        d=output/f'plate_{pi+1}'; d.mkdir(exist_ok=True); mesh={'vertices':[],'faces':[]}
        preview=Image.new('RGB',(int(plate['width_mm']*4),int(plate['depth_mm']*4)),(245,245,245)); draw=ImageDraw.Draw(preview); names=[]
        for slot,(name,m) in enumerate(masks[pi*per:(pi+1)*per]):
            col=slot%cols; row=slot//cols; ox=plate['margin_mm']+col*(pw+plate['gap_mm']); oy=plate['margin_mm']+row*(ph+plate['gap_mm'])
            part=mask_to_mesh(m,ox,oy,panel['thickness_mm']); base=len(mesh['vertices']); mesh['vertices']+=part['vertices']; mesh['faces'] += [tuple(base+i for i in f) for f in part['faces']]; names.append(name)
            img=Image.fromarray(np.where(m[...,None],np.array([45,85,130],dtype=np.uint8),np.array([240,240,240],dtype=np.uint8))).resize((pw*4,ph*4),Image.Resampling.NEAREST); preview.paste(img,(int(ox*4),int(oy*4))); draw.rectangle((int(ox*4),int(oy*4),int((ox+pw)*4),int((oy+ph)*4)),outline=(20,20,20),width=3)
        write_ascii_stl(d/f'plate_{pi+1}.stl',mesh); preview.save(d/f'plate_{pi+1}_preview.png')
        manifest={'model':'indian_rangoli_stencil','plate':pi+1,'dimensions_mm':[plate['width_mm'],plate['depth_mm'],panel['thickness_mm']],'motifs':names,'filament':config['filament'],'design':'clean vector motif library with perimeter frame and support bridges'}
        (d/'manifest.json').write_text(json.dumps(manifest,indent=2)); (d/'README.txt').write_text('Fresh Indian rangoli motif plate. Inspect the STL in Bambu Studio before printing.\n')
        with zipfile.ZipFile(output/f'plate_{pi+1}.zip','w',zipfile.ZIP_DEFLATED) as z:
            for f in d.iterdir(): z.write(f,f.name)
    return [output/f'plate_{i+1}.zip' for i in range(needed)]
