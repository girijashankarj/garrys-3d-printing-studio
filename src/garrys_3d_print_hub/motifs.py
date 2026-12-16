from PIL import Image, ImageDraw
import numpy as np

S=4

def canvas():
    im=Image.new('L',(84*S,84*S),255)
    return im,ImageDraw.Draw(im)

def line(d,pts,w=2.5):
    d.line([(int(x*S),int(y*S)) for x,y in pts],fill=0,width=max(4,int(w*S)),joint='curve')
def ellipse(d,box,w=2.5):
    d.ellipse(tuple(int(v*S) for v in box),outline=0,width=max(4,int(w*S)))
def arc(d,box,a,b,w=2.5):
    d.arc(tuple(int(v*S) for v in box),a,b,fill=0,width=max(4,int(w*S)))
def bridge(d,pts,w=2.8):
    d.line([(int(x*S),int(y*S)) for x,y in pts],fill=255,width=max(4,int(w*S)))

def lotus():
    im,d=canvas(); ellipse(d,(18,20,66,69),1.8)
    for p in [[(42,42),(30,31),(25,20),(37,28),(42,42)],[(42,42),(54,31),(59,20),(47,28),(42,42)],[(42,46),(23,43),(15,35),(31,37),(42,46)],[(42,46),(61,43),(69,35),(53,37),(42,46)],[(42,49),(25,52),(18,61),(35,57),(42,49)],[(42,49),(59,52),(66,61),(49,57),(42,49)]]: line(d,p,2.2)
    bridge(d,[(42,37),(42,55)]); return im

def om():
    im,d=canvas(); arc(d,(22,27,55,61),80,285,3); line(d,[(47,31),(57,28),(65,33),(62,39),(51,42),(44,49),(48,55),(58,57)],3); arc(d,(37,47,64,69),180,350,2.6); line(d,[(57,22),(66,22)],2.5); bridge(d,[(42,27),(42,56)]); return im

def swastik():
    im,d=canvas(); ellipse(d,(19,19,65,65),1.8); line(d,[(42,25),(42,59)],5); line(d,[(25,42),(59,42)],5); line(d,[(42,25),(55,25),(55,31)],5); line(d,[(59,42),(59,55),(53,55)],5); line(d,[(42,59),(29,59),(29,53)],5); line(d,[(25,42),(25,29),(31,29)],5); return im

def diya():
    im,d=canvas(); line(d,[(24,49),(29,57),(55,57),(60,49),(24,49)],3); arc(d,(25,44,59,65),0,180,2.5); line(d,[(42,44),(36,34),(39,24),(43,17),(47,27),(45,36),(42,44)],3); line(d,[(39,33),(45,33)],2); bridge(d,[(31,52),(53,52)]); return im

def kalash():
    im,d=canvas(); line(d,[(35,29),(49,29),(51,37),(58,44),(54,58),(30,58),(26,44),(33,37),(35,29)],3); line(d,[(32,36),(52,36)],3); line(d,[(42,29),(42,18)],3); line(d,[(42,24),(34,17),(27,19),(36,27)],2.5); line(d,[(42,24),(50,17),(57,19),(48,27)],2.5); ellipse(d,(37,15,47,25),2.5); bridge(d,[(29,45),(55,45)]); return im

def footprints():
    im,d=canvas()
    for cx in (31,53):
        ellipse(d,(cx-7,30,cx+7,62),2.8)
        for dx,dy,r in [(-5,-5,2.2),(-2,-9,2.4),(2,-10,2.4),(5,-6,2.1)]: ellipse(d,(cx+dx-r,dy+28-r,cx+dx+r,dy+28+r),1.5)
    bridge(d,[(42,26),(42,64)],3); return im

def shankh():
    im,d=canvas(); line(d,[(25,55),(22,47),(27,37),(38,29),(53,28),(62,34),(61,46),(54,54),(42,59),(30,58),(25,55)],3); arc(d,(31,33,57,54),30,315,2.4); arc(d,(36,37,52,49),40,300,2.2); line(d,[(26,51),(39,48),(54,52)],2.4); bridge(d,[(25,55),(30,58)],3); return im

def ganesha():
    im,d=canvas(); ellipse(d,(27,25,57,57),2.6); line(d,[(34,29),(29,22),(24,21),(27,30)],2.5); line(d,[(50,29),(55,22),(60,21),(57,30)],2.5); line(d,[(39,42),(42,51),(48,53),(52,49),(48,45)],3); line(d,[(37,39),(32,43)],2.5); ellipse(d,(35,36,39,40),1.8); ellipse(d,(45,36,49,40),1.8); line(d,[(42,52),(42,62)],3); bridge(d,[(27,50),(57,50)],2.5); return im

def peacock():
    im,d=canvas(); ellipse(d,(34,42,52,61),3); line(d,[(42,44),(39,32),(44,25),(52,23)],3); ellipse(d,(49,20,56,27),2); line(d,[(48,30),(31,19),(23,22),(34,33)],2.5); line(d,[(48,32),(58,18),(66,23),(55,38)],2.5); line(d,[(45,33),(25,34),(18,29),(28,40)],2.5); line(d,[(45,35),(62,40),(67,47),(54,45)],2.5); line(d,[(38,58),(30,66)],2.5); line(d,[(46,58),(54,66)],2.5); bridge(d,[(42,42),(42,54)],2.5); return im

def elephant():
    im,d=canvas(); ellipse(d,(22,27,63,60),3); line(d,[(28,42),(18,47),(16,57),(22,61)],3); line(d,[(50,34),(59,30),(66,34),(61,41)],2.5); line(d,[(29,57),(29,66)],3); line(d,[(52,57),(52,66)],3); ellipse(d,(32,38,37,43),1.8); line(d,[(22,50),(30,51)],2); bridge(d,[(34,29),(51,29)],2.5); return im

def paisley():
    im,d=canvas(); line(d,[(50,17),(62,22),(66,34),(61,48),(49,60),(34,67),(22,62),(20,51),(25,42),(34,36),(45,34),(53,38),(54,46),(48,52),(39,53),(33,48)],3); arc(d,(31,31,57,57),20,300,2.4); line(d,[(45,21),(54,18),(60,18)],2.5); bridge(d,[(25,42),(31,45)],2.6); return im

def mandala():
    import math
    im,d=canvas(); ellipse(d,(17,17,67,67),2); ellipse(d,(27,27,57,57),2); ellipse(d,(36,36,48,48),2)
    for a in range(0,360,30):
        x1=42+25*math.cos(math.radians(a)); y1=42+25*math.sin(math.radians(a)); x2=42+9*math.cos(math.radians(a)); y2=42+9*math.sin(math.radians(a)); line(d,[(x1,y1),(x2,y2)],2)
    return im

MOTIFS=[('01_lotus',lotus),('02_om',om),('03_swastik',swastik),('04_diya',diya),('05_kalash',kalash),('06_lakshmi_footprints',footprints),('07_shankh',shankh),('08_ganesha',ganesha),('09_peacock',peacock),('10_elephant',elephant),('11_paisley',paisley),('12_mandala',mandala)]

def motif_masks():
    return [(name,np.asarray(fn().resize((84,84),Image.Resampling.LANCZOS))>128) for name,fn in MOTIFS]
