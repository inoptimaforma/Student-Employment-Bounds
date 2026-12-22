"""Reproduce aggregate calculations; no individual records required."""

def bounds(p,e,mono=False):
    return max(0,(p+e-1)/e,p if mono else 0), min(p,e)/e

def component(g,f,delta=3.4):
    return delta*(1-f[1]/g[0]),delta*(1-f[0]/g[1])

# Table 1: reported aggregate inputs (hours or percentages).
rows = [('Mean weekly hours',19.5,15.6),('21–30 hours',18,11),('Over 30 hours',17,10),('Over 20 hours',18+17,11+10),('Negative impact',41,39),('Positive impact',20,13),('No impact',39,48)]
for label,g,f in rows:
    print(f'{label}: {g:g}, {f:g}, difference {g-f:g}')
D=19.5-15.6
print('Crude gap:',D,'relative:',D/15.6,'heavy:',18+17-11-10,'negative:',41-39)
assert 41+20+39 == 39+13+48 == 100
results=[]
for gm,fm in [(False,False),(False,True),(True,True)]:
    g,f=bounds(.69,.63,gm),bounds(.08,.36,fm)
    lo,hi=component(g,f); results.append((lo,hi))
    print(gm,fm,'worker bounds',g,f,'component',lo,hi,'share',100*lo/D,100*hi/D,'standardised',19.5-hi,19.5-lo,'residual',D-hi,D-lo)
print('Implied older means:',[16.1+3.4/w for w in [.32/.63,.69,1]])
print('Rounding margins:',3.3*(1-(.085/.345)/((.675+.615-1)/.615)),3.5)
print('Rounding first-year only:',3.3*(1-(.085/.345)/((.675+.615-1)/.615)),3.5*(1-.075))
print('Rounding monotonicity:',3.3*(1-(.085/.345)/.675),3.5*(1-.075))
if __name__=='__main__':
    import matplotlib.pyplot as plt
    fig,ax=plt.subplots(figsize=(7,3.5))
    for y,(lo,hi) in zip([2,1,0],results):
        ax.plot([lo,hi],[y,y],marker='o',linewidth=3)
        for x in [lo,hi]: ax.annotate(f'{x:.2f}',(x,y),xytext=(0,10),textcoords='offset points',ha='center')
    ax.axvline(D,linestyle='--',color='black',label='Crude gap: 3.9 h')
    ax.set(yticks=[0,1,2],yticklabels=['Both cohorts','First-year only','Margins only'],xlim=(0,4.2),ylim=(-.65,2.55),xlabel='Hours per week')
    ax.legend(loc='lower left',frameon=False); fig.tight_layout()
    fig.savefig('figure1.pdf'); fig.savefig('figure1.png',dpi=300)
