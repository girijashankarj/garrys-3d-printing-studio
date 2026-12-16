import math
import numpy as np

def add_box(mesh, x, y, s, z1, sides=True):
    base=len(mesh["vertices"]); mesh["vertices"] += [(x,y,0),(x+s,y,0),(x+s,y+s,0),(x,y+s,0),(x,y,z1),(x+s,y,z1),(x+s,y+s,z1),(x,y+s,z1)]
    faces=[(0,2,1),(0,3,2),(4,5,6),(4,6,7)]
    if sides: faces += [(0,1,5),(0,5,4),(1,2,6),(1,6,5),(2,3,7),(2,7,6),(3,0,4),(3,4,7)]
    mesh["faces"] += [tuple(base+i for i in f) for f in faces]

def write_ascii_stl(path, mesh):
    with open(path,"w",encoding="ascii") as f:
        f.write("solid garrys_3d_print_hub\n")
        for face in mesh["faces"]:
            a,b,c=[np.asarray(mesh["vertices"][i],float) for i in face]; n=np.cross(b-a,c-a); ln=np.linalg.norm(n); n=n/ln if ln else n
            f.write(" facet normal %.6g %.6g %.6g\n  outer loop\n"%tuple(n))
            for p in (a,b,c): f.write("   vertex %.6g %.6g %.6g\n"%tuple(p))
            f.write("  endloop\n endfacet\n")
        f.write("endsolid garrys_3d_print_hub\n")

def mask_to_mesh(mask, ox, oy, thickness):
    try:
        from skimage.measure import marching_cubes
        layers=max(2,int(round(float(thickness)*2)))
        volume=np.zeros((mask.shape[0]+2,mask.shape[1]+2,layers+2),dtype=np.uint8)
        volume[1:-1,1:-1,1:layers+1]=mask[:,:,None]
        verts,faces,_,_=marching_cubes(volume,0.5,spacing=(1.0,1.0,float(thickness)/layers))
        verts[:,0]+=oy-0.5; verts[:,1]+=ox-0.5; verts[:,2]-=float(thickness)/(2*layers)
        return {'vertices':[tuple(v) for v in verts],'faces':[tuple(f) for f in faces]}
    except ImportError:
        pass
    mesh={"vertices":[],"faces":[]}; h,w=mask.shape
    for y in range(h):
        for x in range(w):
            if mask[y,x]: add_box(mesh,ox+x,oy+y,1.0,thickness,True)
    return mesh
