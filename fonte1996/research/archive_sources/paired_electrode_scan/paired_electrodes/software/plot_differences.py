"""Plot direct confined-to-remote differences at synchronized deciles."""
import argparse
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=argparse.ArgumentParser(description=__doc__);p.add_argument('analysis',type=Path);a=p.parse_args();d=pd.read_csv(a.analysis/'hv_synchronized_deciles.csv')
for col,label in [('N','Population'),('Qe_pC','Electronic charge'),('Qtot_pC','Eventual total charge'),('ratio','Charge ratio')]:
 fig,ax=plt.subplots(figsize=(8,4.7),layout='constrained')
 for k in range(1,10):
  q=d[d.stage==f'{k/10:.1f}g']; y=100*(q['conf_'+col]/q['free_'+col]-1)
  ax.plot(q.voltage_kV,y,'o-',ms=3,label=f'{k/10:.1f}g')
 ax.axhline(0,color='gray',lw=.8);ax.set(xlabel='Confined gas-gap voltage (kV)',ylabel=f'{label}: confined / remote − 1 (%)',title='Synchronized-time difference');ax.legend(loc='center left',bbox_to_anchor=(1,.5),fontsize=8);ax.grid(alpha=.22);fig.savefig(a.analysis/f'hv_difference_{col}.png',dpi=180);fig.savefig(a.analysis/f'hv_difference_{col}.svg');plt.close(fig)
