from pathlib import Path
import json,sys,re
repos=sum(json.load(sys.stdin),[])
preferred=['BookWise','Nutri-FitTrack','Real-Estate-']
repos.sort(key=lambda r:(-r['stargazers_count'],preferred.index(r['name']) if r['name'] in preferred else 3,r['name']))
values=dict(stars=sum(r['stargazers_count'] for r in repos),repos=len(repos))
for name in ['hero','id-dashboard']:
 p=Path(name+'.svg')
 s=p.read_text()
 def replace(k,v):
  global s
  s=re.sub(f'<!--{k}-->.*?<!--/{k}-->',lambda m:f'<!--{k}-->{v}<!--/{k}-->',s)
 for k,n in values.items():
  if name=='hero':replace(k,n)
  else:
   block=s.split(f'<!--{k}-->')[1].split(f'<!--/{k}-->')[0]
   it=iter(range(11))
   replace(k,re.sub(r'>[0-9]+</text>',lambda m:f'>{round(n*next(it)/10)}</text>',block))
 if name=='id-dashboard':
  for i,r in enumerate(repos[:3]):
   v=r['stargazers_count']
   w=round(250*v/max(1,repos[0]['stargazers_count']))
   label=r['name']
   replace('name'+str(i),label if len(label)<=24 else label[:23]+'…')
   replace('v'+str(i),v)
   replace('bar'+str(i),f'<rect x="656" y="{237+i*41}" width="{w}" height="11" rx="5" fill="#22d3ee"/>')
 p.write_text(s)
