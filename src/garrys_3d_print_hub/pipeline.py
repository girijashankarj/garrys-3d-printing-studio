import json, math, shutil, zipfile
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from .image_extract import rectify, extract_mask, grid_quads
from .mesh import mask_to_mesh, write_ascii_stl

def generate(image_path, config, output):
    output=Path(output); output.mkdir(parents=True,exist_ok=True); image=np.asarray(Image.open(image_path).convert('RGB')); panel=config["panel"]; plate=config["plate"]; extraction=config.get("extraction",{}); count=int(panel.get("source_count",1)); quads=extraction.get("source_quads") or grid_quads(image.shape[1],image.shape[0],count); pw=int(round(panel["width_mm"])); ph=int(round(panel.get("depth_mm",pw))); needed=int(plate.get("count",math.ceil(count/4))); per=math.ceil(count/needed); cols=max(1,math.floor((plate["width_mm"]-2*plate["margin_mm"]+plate["gap_mm"])/(pw+plate["gap_mm"]))); rows=max(1,math.floor((plate["depth_mm"]-2*plate["margin_mm"]+plate["gap_mm"])/(ph+plate["gap_mm"])))
    if cols*rows<per: raise ValueError(f"{per} panels do not fit; reduce panel size/gap or increase plate count")
    masks=[]
    for q in quads[:count]:
        m=extract_mask(rectify(image,q,128),int(extraction.get("frame_mm",8)),float(extraction.get("threshold_percentile",35))); m=np.asarray(Image.fromarray((m*255).astype(np.uint8)).resize((pw,ph),Image.Resampling.LANCZOS))>128; masks.append(m)
    for plate_no in range(needed):
        d=output/f"plate_{plate_no+1}"; d.mkdir(exist_ok=True); mesh={"vertices":[],"faces":[]}; preview=Image.new("RGB",(int(plate["width_mm"]*4),int(plate["depth_mm"]*4)),(245,245,245)); draw=ImageDraw.Draw(preview); names=[]
        for slot,m in enumerate(masks[plate_no*per:(plate_no+1)*per]):
            col=slot%cols; row=slot//cols; ox=plate["margin_mm"]+col*(pw+plate["gap_mm"]); oy=plate["margin_mm"]+row*(ph+plate["gap_mm"]); mesh2=mask_to_mesh(m,ox,oy,panel["thickness_mm"]); base=len(mesh["vertices"]); mesh["vertices"]+=mesh2["vertices"]; mesh["faces"] += [tuple(base+i for i in f) for f in mesh2["faces"]]; names.append(f"panel_{plate_no*per+slot+1:02d}"); panel_img=Image.fromarray(np.where(m[...,None],np.array([35,90,150],dtype=np.uint8),np.array([235,235,235],dtype=np.uint8))).resize((pw*4,ph*4),Image.Resampling.NEAREST); preview.paste(panel_img,(int(ox*4),int(oy*4))); draw.rectangle((ox*4,oy*4,(ox+pw)*4,(oy+ph)*4),outline=(40,40,40),width=3)
        stl=d/f"plate_{plate_no+1}.stl"; write_ascii_stl(stl,mesh); preview.save(d/f"plate_{plate_no+1}_preview.png"); manifest={"model":config.get("model","stencil"),"printer":config.get("printer"),"plate":plate_no+1,"plate_dimensions_mm":[plate["width_mm"],plate["depth_mm"],plate["height_mm"]],"panels":names,"filament":config.get("filament",{}),"source_image":str(image_path),"source_geometry":"photo/grid-derived; verify before production"}; (d/"manifest.json").write_text(json.dumps(manifest,indent=2)); (d/"README.txt").write_text(f"Plate {plate_no+1}\n\nInspect the STL in your slicer before printing. Image-derived geometry is approximate.\n")
        with zipfile.ZipFile(output/f"plate_{plate_no+1}.zip","w",zipfile.ZIP_DEFLATED) as z:
            for f in d.iterdir(): z.write(f,f.name)
    return [output/f"plate_{i+1}.zip" for i in range(needed)]
