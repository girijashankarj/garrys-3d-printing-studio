import argparse, json
from pathlib import Path
from .pipeline import generate
from .motif_plates import generate_motif_plates
from .validation import validate_stl

def interactive():
    image=input("Image path: ").strip(); model=input("Model type [stencil]: ").strip() or "stencil"; width=float(input("Plate width mm [180]: ") or 180); depth=float(input("Plate depth mm [180]: ") or 180); count=int(input("Number of stencils [12]: ") or 12); plates=int(input("Number of plates [3]: ") or 3); material=input("Filament material [PETG]: ").strip() or "PETG"; color=input("Filament color [black]: ").strip() or "black"; workflow=input("Color workflow [single]: ").strip() or "single"; config={"model":model,"printer":"Bambu Lab A1 Mini","plate":{"width_mm":width,"depth_mm":depth,"height_mm":180,"count":plates,"margin_mm":4,"gap_mm":4},"panel":{"width_mm":(width-12)/2,"depth_mm":(depth-12)/2,"thickness_mm":2.4,"source_count":count},"filament":{"material":material,"color":color,"workflow":workflow,"nozzle_mm":0.4,"layer_height_mm":0.2},"extraction":{"mode":"grid","frame_mm":8,"threshold_percentile":35}}; return image,config

def main():
    p=argparse.ArgumentParser(prog="garrys-3d-print-hub"); sub=p.add_subparsers(dest="command",required=True); i=sub.add_parser("interactive"); g=sub.add_parser("generate"); g.add_argument("--image",required=True); g.add_argument("--config",required=True); g.add_argument("--output",default="output"); m=sub.add_parser("motifs"); m.add_argument("--config",required=True); m.add_argument("--output",default="output"); v=sub.add_parser("validate"); v.add_argument("--stl",required=True); args=p.parse_args()
    if args.command=="interactive": image,config=interactive(); out=input("Output directory [output]: ").strip() or "output"; print([str(x) for x in generate(image,config,out)])
    elif args.command=="generate": print([str(x) for x in generate(args.image,json.loads(Path(args.config).read_text()),args.output)])
    elif args.command=="motifs": print([str(x) for x in generate_motif_plates(json.loads(Path(args.config).read_text()),args.output)])
    else: print(json.dumps(validate_stl(args.stl),indent=2))
