"""Each week of GitHub activity lights a firefly near the tracks."""
import json,urllib.request,os,math
from pathlib import Path
def render(weeks):
    a,b=Path('city.svg').read_text().split('<!--start-->')
    tail=b.split('<!--end-->')[1]
    counts=[sum(d['contributionCount'] for d in w['contributionDays']) for w in weeks]
    peak=max([1]+counts)
    dots=[]
    for i,n in enumerate(counts):
        if not n: continue
        r=1+1.9*math.sqrt(n/peak)
        dots.append(f'<circle cx="{20+i*14}" cy="{345+i*53%142}" r="{r:.2f}" fill="#fff398"><animate attributeName="opacity" values=".05;1;.05" dur="{3+i%6}s" repeatCount="indefinite"/><animateTransform attributeName="transform" type="translate" values="0 0;8 -16;0 0" dur="{5+i%7}s" repeatCount="indefinite"/></circle>')
    return a+'<!--start-->'+''.join(dots)+'<!--end-->'+tail
if __name__ == '__main__':
    query = 'query { user(login:"peeyush211"){ contributionsCollection { contributionCalendar { weeks { contributionDays { date contributionCount } } } } } }'
    req = urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':query}).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        data=json.load(response)
    if data.get('errors'):
        raise RuntimeError(data['errors'])
    weeks=data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    Path('city.svg').write_text(render(weeks),encoding='utf8')
