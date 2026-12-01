from math import cos, sin, pi
from itertools import product
title='A local lower bound tiles the plane'
subtitle='Q4284'
formula='One defect estimate on every tile'
alt='The green outline marks a unit square. A positive lower bound on the defect inside it transfers to adjacent squares by magnetic translation. The disk marks an interior region where the local limiting function is nonzero.'
notes=['The green outline marks a unit square. A', 'positive lower bound on the defect inside it', 'transfers to adjacent squares by magnetic', 'translation. The disk marks an interior region', 'where the local limiting function is nonzero.']
lines=[]
dots=[]
labels=[]
for i,j in product(range(-1,3),repeat=2):
    a=.59*(i-.5)
    b=.59*(j-.5)
    lines.append(("grid",[(a,-.885,0),(a,.885,0)]))
    lines.append(("grid",[(-.885,b,0),(.885,b,0)]))
q=[(-.295,-.295,0),(.295,-.295,0),(.295,.295,0),(-.295,.295,0),(-.295,-.295,0)]
lines.append(("curve",q))
for z, tag in [(0,"tangent"),(.5,"curve")]:
    circle=[(.19*cos(2*pi*i/36),.19*sin(2*pi*i/36),z) for i in range(37)]
    lines.append((tag,circle))
lines.append(("axis",[(0,0,0),(0,0,.5)]))
labels.extend([("Q",(0,0,0),-17,11),("U",(0,0,.5),9,-15)])
