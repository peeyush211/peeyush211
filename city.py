"""Each week of GitHub activity lights a firefly near the tracks."""
import json,urllib.request,os,math
from pathlib import Path
def render(weeks):"""Each week of GitHub acti"""Each week of GitHub activity lights a firefly near the tracks."""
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

from datetime import date

def railway(weeks):
    step = min(17, 889/max(1,len(weeks)-1))
    parts = ['''<rect width="1000" height="244" rx="20" fill="#fff1dc"/>
    <text x="30" y="37" fill="#453127" font-family="Georgia,serif" font-weight="bold" font-size="25">Contribution Express</text>''']
    def label(x,y,words,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="#664a39" font-family="sans-serif" font-size="15">{words}</text>')
    stops=[(-24,134)]
    total=0
    last_month=-100
    for i,week in enumerate(weeks):
        x=66+i*step
        hits=[]
        for d in week['contributionDays']:
            day=date.fromisoformat(d['date'])
            y=84+17*((day.weekday()+1)%7)
            if day.day==1 and x-last_month>49:
                label(x-5,65,day.strftime('%b'))
                last_month=x
            n=d['contributionCount']
            total+=n
            if n: hits.append((x,y))
            color=d.get('color','#41aa61') if n else '#eadfce'
            parts.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{color}"><title>{day} · {n}</title></rect>')
        stops.extend(sorted(hits,reverse=bool(hits and abs(stops[-1][1]-max(hits)[1]) < abs(stops[-1][1]-min(hits)[1]))))
    label(967,35,f'{total} contributions  ·  {len(stops)-1} active days','end')
    for i,k in enumerate(['Mon','Wed','Fri']): label(19,106+i*34,k)
    label(32,229,'peeyush211')
    label(966,229,'Past year','end')
    stops.append((1100,134))
    route='M'+' L'.join(f'{x},{y}' for x,y in stops)
    length=sum(math.dist(a,b) for a,b in zip(stops,stops[1:]))
    parts.append('<clipPath id="track"><rect x="53" y="67" width="920" height="137"/></clipPath><g clip-path="url(#track)">')
    parts.append(f'<path d="{route}" stroke="#724424" stroke-width="2" stroke-dasharray="3 5" opacity=".42" fill="none"/>')
    for i in (2,1,0):
        body = ('<path d="M-10 6V-10H1V-4H5V-10H9V-4H11V6Z" fill="#ba4026"/><rect x="-12" y="-12" width="15" height="3" rx="1" fill="#402c2a"/><path d="M4 -10h6v-3H4Z" fill="#402c2a"/><circle cx="10" cy="0" r="2" fill="#fff9a9"/><rect x="-7" y="-8" width="5" height="6" fill="#ffe4a2"/>' if not i else
                '<rect x="-10" y="-7" width="20" height="13" rx="2" fill="#b95932"/><path d="M-11 -7H11" stroke="#422e2a" stroke-width="3"/><path d="M-7 -1h5m3 0h5" stroke="#ffe998" stroke-width="5"/>')
        parts.append(f'<g transform="translate(0 0)"><g><animateMotion path="{route}" rotate="auto" dur="{length/96:.4f}s" begin="{-3+i*24/96}s" repeatCount="indefinite"/><g transform="translate(0 0)">{body}<path stroke="#30252b" stroke-width="3" d="M-11 5H11"/><circle cx="-6" cy="7" r="3" fill="#30252b"/><circle cx="6" cy="7" r="3" fill="#30252b"/></g></g></g>')
    return ''.join(parts)+'</g>'

def update(weeks):
    scene=render(weeks).split('<!--railway-->')[0].removesuffix('</svg>')
    scene=scene.replace('viewBox="0 0 1000 500"','viewBox="0 0 1000 760"')
    return scene+'<!--railway--><g transform="translate(0 516)">'+railway(weeks)+'</g></svg>'

if __name__ == '__main__':
    query = 'query { user(login:"peeyush211"){ contributionsCollection { contributionCalendar { weeks { contributionDays { date color contributionCount } } } } } }'
    req = urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':query}).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        data=json.load(response)
    if data.get('errors'):
        raise RuntimeError(data['errors'])
    weeks=data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    Path('city.svg').write_text(update(weeks),encoding='utf8')
vity lights a firefly near the tracks."""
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

from datetime import date

def railway(weeks):
    step = min(17, 889/max(1,len(weeks)-1))
    parts = ['''<rect width="1000" height="244" rx="20" fill="#fff1dc"/>
    <text x="30" y="37" fill="#453127" font-family="Georgia,serif" font-weight="bold" font-size="25">Contribution Express</text>''']
    def label(x,y,words,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" fill="#664a39" font-family="sans-serif" font-size="15">{words}</text>')
    stops=[(-24,134)]
    total=0
    last_month=-100
    for i,week in enumerate(weeks):
        x=66+i*step
        hits=[]
        for d in week['contributionDays']:
            day=date.fromisoformat(d['date'])
            y=84+17*((day.weekday()+1)%7)
            if day.day==1 and x-last_month>49:
                label(x-5,65,day.strftime('%b'))
                last_month=x
            n=d['contributionCount']
            total+=n
            if n: hits.append((x,y))
            color=d.get('color','#41aa61') if n else '#eadfce'
            parts.append(f'<rect x="{x-7}" y="{y-7}" width="14" height="14" rx="3" fill="{color}"><title>{day} · {n}</title></rect>')
        stops.extend(sorted(hits,reverse=bool(hits and abs(stops[-1][1]-max(hits)[1]) < abs(stops[-1][1]-min(hits)[1]))))
    label(967,35,f'{total} contributions  ·  {len(stops)-1} active days','end')
    for i,k in enumerate(['Mon','Wed','Fri']): label(19,106+i*34,k)
    label(32,229,'peeyush211')
    label(966,229,'Past year','end')
    stops.append((1100,134))
    route='M'+' L'.join(f'{x},{y}' for x,y in stops)
    length=sum(math.dist(a,b) for a,b in zip(stops,stops[1:]))
    parts.append('<clipPath id="track"><rect x="53" y="67" width="920" height="137"/></clipPath><g clip-path="url(#track)">')
    parts.append(f'<path d="{route}" stroke="#724424" stroke-width="2" stroke-dasharray="3 5" opacity=".42" fill="none"/>')
    for i in (2,1,0):
        body = ('<path d="M-10 6V-10H1V-4H5V-10H9V-4H11V6Z" fill="#ba4026"/><rect x="-12" y="-12" width="15" height="3" rx="1" fill="#402c2a"/><path d="M4 -10h6v-3H4Z" fill="#402c2a"/><circle cx="10" cy="0" r="2" fill="#fff9a9"/><rect x="-7" y="-8" width="5" height="6" fill="#ffe4a2"/>' if not i else
                '<rect x="-10" y="-7" width="20" height="13" rx="2" fill="#b95932"/><path d="M-11 -7H11" stroke="#422e2a" stroke-width="3"/><path d="M-7 -1h5m3 0h5" stroke="#ffe998" stroke-width="5"/>')
        parts.append(f'<g transform="translate(0 0)"><g><animateMotion path="{route}" rotate="auto" dur="{length/96:.4f}s" begin="{-3+i*24/96}s" repeatCount="indefinite"/><g transform="translate(0 0)">{body}<path stroke="#30252b" stroke-width="3" d="M-11 5H11"/><circle cx="-6" cy="7" r="3" fill="#30252b"/><circle cx="6" cy="7" r="3" fill="#30252b"/></g></g></g>')
    return ''.join(parts)+'</g>'

def update(weeks):
    scene=render(weeks).split('<!--railway-->')[0].removesuffix('</svg>')
    scene=scene.replace('viewBox="0 0 1000 500"','viewBox="0 0 1000 760"')
    return scene+'<!--railway--><g transform="translate(0 516)">'+railway(weeks)+'</g></svg>'

if __name__ == '__main__':
    query = 'query { user(login:"peeyush211"){ contributionsCollection { contributionCalendar { weeks { contributionDays { date color contributionCount } } } } } }'
    req = urllib.request.Request('https://api.github.com/graphql',json.dumps({'query':query}).encode(),{'Authorization':'Bearer '+os.environ['GH_TOKEN'],'Content-Type':'application/json'})
    with urllib.request.urlopen(req,timeout=30) as response:
        data=json.load(response)
    if data.get('errors'):
        raise RuntimeError(data['errors'])
    weeks=data['data']['user']['contributionsCollection']['contributionCalendar']['weeks']
    Path('city.svg').write_text(update(weeks),encoding='utf8')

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
