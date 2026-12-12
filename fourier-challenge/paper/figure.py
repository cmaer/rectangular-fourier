"""Rebuild figure using saved scans, from paper/."""
import csv
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.ticker as mt
import numpy as np
from pathlib import Path
def build():
    ps=[37,41,43,47,53,59,61,67]
    sq={int(s[0]):float(s[3])**2 for s in [l.split() for l in Path('../S/fast.txt').read_text().splitlines()]}
    rect={int(x['p']):float(x['min_nonidentity_ratio']) for suite in ('fresh','more')
          for x in csv.DictReader(open('../F/'+suite+'.csv')) if (x['m'],x['n'],x['j'])==('4','5','4')}
    plt.rcParams.update({'font.size':9,'font.family':'DejaVu Sans','pdf.fonttype':42,'axes.linewidth':0.6})
    fig,ax=plt.subplots(figsize=(6.28,1.65))
    fig.subplots_adjust(left=.085,right=.99,top=.80,bottom=.16)
    ix=np.arange(len(ps))
    ax.set_yscale('log'); ax.set_ylim(.003,28);ax.set_xlim(-.5,7.55)
    ax.axhspan(.003,1,color='#fff3ea')
    ax.axhline(1,color='#aa562b',lw=.8)
    for y in (.01,.1,10):ax.axhline(y,color='#ccd5db',lw=.5)
    ax.scatter(ix-.085,[sq[p] for p in ps],color='#1b334a',s=24,zorder=3,label='4 × 4')
    ax.scatter(ix+.085,[rect[p] for p in ps],color='#008476',s=21,marker='D',zorder=3,label='4 × 5')
    ax.annotate('0.00667',xy=(6.91,.00667),xytext=(6.52,.009),ha='right',va='center',fontsize=8,color='#823a18',
    arrowprops=dict(arrowstyle='-',color='#823a18',lw=.6))
    ax.text(.02,.17,'Below the interval value',fontsize=8,color='#823a18',transform=ax.transAxes)
    ax.text(0,1.13,'Order-four sum divided by its interval value',fontsize=9,fontweight='bold',color='#1b334a',transform=ax.transAxes)
    ax.legend(loc='lower right',bbox_to_anchor=(1,1.01),ncol=2,frameon=False,columnspacing=.8,handletextpad=.15,borderpad=0,fontsize=8.5)
    ax.set_xticks(ix,ps)
    ax.set_yticks([.01,.1,1,10],['0.01','0.1','1','10'])
    ax.yaxis.set_minor_locator(mt.NullLocator())
    ax.tick_params(length=0,labelsize=8.5,colors='#374d5d')
    for spine in ax.spines.values():spine.set_visible(False)
    fig.savefig('comparison.pdf',metadata={'CreationDate':None,'ModDate':None})
if __name__=='__main__':build()
