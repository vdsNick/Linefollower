import pickle, os
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
d=pickle.load(open('design.pkl','rb')); parts=d['parts']; tracks=d['tracks']; vias=d['vias']; holes=d['holes']
BW,BH=60.0,104.0
O='out'; os.makedirs(O,exist_ok=True)
PAD_D,VIA_D=1.8,0.9
# ---------- Gerber ----------
def gx(v): return int(round(v*1e6))
class G:
    def __init__(s,title): s.l=['%FSLAX46Y46*%','%MOMM*%','G04 '+title+'*%'.replace('%','')]; s.ap={}; s.cur=None
    def a(s,d):
        k=round(d,4)
        if k not in s.ap: s.ap[k]=10+len(s.ap); s.l.append('%%ADD%dC,%.4f*%%'%(s.ap[k],k))
        if s.cur!=s.ap[k]: s.l.append('D%d*'%s.ap[k]); s.cur=s.ap[k]
    def flash(s,x,y,dia): s.a(dia); s.l.append('X%dY%dD03*'%(gx(x),gx(BH-y)))
    def line(s,x1,y1,x2,y2,w): s.a(w); s.l.append('X%dY%dD02*'%(gx(x1),gx(BH-y1))); s.l.append('X%dY%dD01*'%(gx(x2),gx(BH-y2)))
    def save(s,fn): open(fn,'w').write('\n'.join(s.l[:3]+['%LPD*%']+s.l[3:]+['M02*'])+'\n')
def copper(L,fn):
    g=G('copper'); 
    # apertures eerst declareren door gebruik; tracks
    for (n,l,x1,y1,x2,y2,w) in tracks:
        if l==L: g.line(x1,y1,x2,y2,w)
    for p in parts:
        for (pn,x,y,n) in p['pads']: g.flash(x,y,PAD_D)
    for (n,x,y) in vias: g.flash(x,y,VIA_D)
    g.save(fn)
def mask(fn):
    g=G('soldermask')
    for p in parts:
        for (pn,x,y,n) in p['pads']: g.flash(x,y,PAD_D+0.1)
    g.save(fn)
copper(0,O+'/linefollower_planA-F_Cu.gtl'); copper(1,O+'/linefollower_planA-B_Cu.gbl')
mask(O+'/linefollower_planA-F_Mask.gts'); mask(O+'/linefollower_planA-B_Mask.gbs')
g=G('outline'); 
for (a,b,c,e) in [(0,0,BW,0),(BW,0,BW,BH),(BW,BH,0,BH),(0,BH,0,0)]: g.line(a,b,c,e,0.1)
g.save(O+'/linefollower_planA-Edge_Cuts.gko')
g=G('silkscreen')
for p in parts:
    if p['rect']:
        x0,y0,x1,y1=p['rect']
        for (a,b,c,e) in [(x0,y0,x1,y0),(x1,y0,x1,y1),(x1,y1,x0,y1),(x0,y1,x0,y0)]: g.line(a,b,c,e,0.15)
g.save(O+'/linefollower_planA-F_Silkscreen.gto')
# drill
pad=[(x,y) for p in parts for (_,x,y,_) in p['pads']]
def exc(fn,tools,plated):
    L=['M48','METRIC,TZ','; '+('PTH' if plated else 'NPTH')]
    for i,(dia,_) in enumerate(tools,1): L.append('T%dC%.3f'%(i,dia))
    L+=['%','G90','G05']
    for i,(dia,pts) in enumerate(tools,1):
        L.append('T%d'%i)
        for (x,y) in pts: L.append('X%.3fY%.3f'%(x,BH-y))
    L+=['T0','M30']; open(fn,'w').write('\n'.join(L)+'\n')
exc(O+'/linefollower_planA-PTH.drl',[(1.0,pad),(0.4,[(x,y) for (_,x,y) in vias])],True)
exc(O+'/linefollower_planA-NPTH.drl',[(3.2,holes)],False)
# ---------- preview ----------
CT,CB='#c0392b','#2166ac'
def draw(ax,L,title):
    col=CT if L==0 else CB
    ax.add_patch(Rectangle((0,0),BW,BH,fc='#14532d',ec='k',lw=1.2))
    for (n,l,x1,y1,x2,y2,w) in tracks:
        if l==L: ax.plot([x1,x2],[y1,y2],color='#e07b39' if L==0 else '#5b9bd5',lw=w*3.2,solid_capstyle='round')
    for (n,x,y) in vias: ax.add_patch(Circle((x,y),VIA_D/2,fc='#ddd',ec='k',lw=0.4))
    for p in parts:
        for (pn,x,y,n) in p['pads']:
            ax.add_patch(Circle((x,y),PAD_D/2,fc='#e8c547',ec='k',lw=0.3)); ax.add_patch(Circle((x,y),0.5,fc='#222',ec='none'))
    for (x,y) in holes: ax.add_patch(Circle((x,y),1.6,fc='w',ec='k',lw=0.6))
    if L==0:
        for p in parts:
            if p['rect']:
                x0,y0,x1,y1=p['rect']; ax.add_patch(Rectangle((x0,y0),x1-x0,y1-y0,fc='none',ec='white',lw=0.8))
                ax.text((x0+x1)/2,y0-0.6,p['label'],ha='center',va='bottom',fontsize=5.2,color='white')
            for (pn,x,y,n) in p['pads']:
                if p['ref']!='U1': ax.text(x,y+1.25,pn,ha='center',va='top',fontsize=3.4,color='white')
        for (pn,x,y,n) in [q for q in parts if q['ref']=='U1'][0]['pads']:
            if pn.split(':')[1] in('GND','VIN','D25','D26','D27','D33','TX2','RX2','3V3'):
                s=pn.split(':')[1]; ax.text(x+(-1.5 if pn[0]=='L' else 1.5),y,s,ha='right' if pn[0]=='L' else 'left',va='center',fontsize=3.6,color='white')
    ax.set_xlim(-2,BW+2); ax.set_ylim(BH+2,-2); ax.set_aspect('equal'); ax.set_title(title,fontsize=9); ax.axis('off')
fig,axs=plt.subplots(1,2,figsize=(11,9.6),dpi=170)
draw(axs[0],0,'Koper boven + silkscreen (gezien van boven)')
draw(axs[1],1,'Koper onder (hier gezien van boven, door de print heen)')
fig.suptitle('Line follower - draagprint plan A (60 x 104 mm, 2 lagen)',fontsize=11)
fig.tight_layout(); fig.savefig(O+'/pcb_planA.png'); fig.savefig(O+'/pcb_planA.pdf')
print('klaar')
