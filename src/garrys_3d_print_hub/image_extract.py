import math
import numpy as np
from PIL import Image

def homography(src,dst):
    a=[]; b=[]
    for (x,y),(u,v) in zip(src,dst):
        a += [[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]]; b += [u,v]
    h=np.linalg.solve(np.asarray(a,float),np.asarray(b,float)); return np.array([[h[0],h[1],h[2]],[h[3],h[4],h[5]],[h[6],h[7],1.]])

def rectify(image, quad, size=128):
    h,w=image.shape[:2]; H=np.linalg.inv(homography(quad,[[0,0],[size-1,0],[size-1,size-1],[0,size-1]])); yy,xx=np.mgrid[0:size,0:size]; p=np.stack([xx.ravel(),yy.ravel(),np.ones(size*size)]); q=H@p; q/=q[2:3]; x=q[0].reshape(size,size); y=q[1].reshape(size,size); x0=np.floor(x).astype(int).clip(0,w-1); y0=np.floor(y).astype(int).clip(0,h-1); x1=(x0+1).clip(0,w-1); y1=(y0+1).clip(0,h-1); dx=x-x0; dy=y-y0; a=image[y0,x0].astype(float); b=image[y0,x1].astype(float); c=image[y1,x0].astype(float); d=image[y1,x1].astype(float); return (a*(1-dx[...,None])*(1-dy[...,None])+b*dx[...,None]*(1-dy[...,None])+c*(1-dx[...,None])*dy[...,None]+d*dx[...,None]*dy[...,None]).astype(np.uint8)

def grid_quads(width,height,count):
    cols=math.ceil(math.sqrt(count)); rows=math.ceil(count/cols); out=[]
    for i in range(count):
        c=i%cols; r=i//cols; x0=c*width/cols; x1=(c+1)*width/cols; y0=r*height/rows; y1=(r+1)*height/rows; out.append([(x0,y0),(x1,y0),(x1,y1),(x0,y1)])
    return out

def extract_mask(rectified, frame_px=8, threshold_percentile=35):
    n=rectified.shape[0]; k=max(4,n//24); border=np.concatenate([rectified[:k].reshape(-1,3),rectified[-k:].reshape(-1,3),rectified[:,:k].reshape(-1,3),rectified[:,-k:].reshape(-1,3)]); ref=np.median(border,axis=0); dist=np.linalg.norm(rectified.astype(float)-ref,axis=2); mask=dist<max(48.,np.percentile(dist,threshold_percentile)); mask[:frame_px,:]=mask[-frame_px:,:]=mask[:,:frame_px]=mask[:,-frame_px:]=True; p=np.pad(mask,1); return (p[:-2,:-2].astype(int)+p[:-2,1:-1]+p[:-2,2:]+p[1:-1,:-2]+p[1:-1,1:-1]+p[1:-1,2:]+p[2:,:-2]+p[2:,1:-1]+p[2:,2:])>=4
