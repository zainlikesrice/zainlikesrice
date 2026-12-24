"""Refresh the public profile using only aggregate GitHub contribution counts."""
from datetime import date, datetime, timezone, timedelta
from pathlib import Path
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo
import json, os, re
from render import header

ROOT = Path(__file__).resolve().parent
# Signed-in account audit through Dec 23 UTC. Never collect repository names.
BASE = {date(2026,9,1):(3,3,1), date(2026,10,1):(21,11,2),
        date(2026,11,1):(34,15,1), date(2026,12,1):(6,7,3)}
FIRST = date(2026,12,24)
FIELDS = ('totalCommitContributions','totalPullRequestContributions','totalPullRequestReviewContributions')

def graphql(query, variables):
    token = os.environ.get('FORMULA_READ_TOKEN') or os.environ['GH_TOKEN']
    req = Request('https://api.github.com/graphql',
        data=json.dumps(dict(query=query,variables=variables)).encode(),
        headers={'Authorization':'Bearer '+token,'Content-Type':'application/json','User-Agent':'formula-profile'})
    with urlopen(req,timeout=35) as response:
        result = json.load(response)
    if result.get('errors') or not result.get('data'):
        raise RuntimeError('GitHub rejected the aggregate query. Check permissions or rate limits.')
    return result['data']

def collect(day, fetch=graphql):
    if day < FIRST:
        raise ValueError('Date precedes the verified snapshot')
    org = fetch('query { organization(login:"Mines-Formula"){id} }',{})['organization']['id']
    rows = BASE.copy()
    start = FIRST
    while start <= day:
        month = start.replace(day=1)
        nxt = (month + timedelta(days=32)).replace(day=1)
        end = min(day, nxt-timedelta(days=1))
        query = '''query($org:ID!, $from:DateTime!, $to:DateTime!){
          user(login:"zainlikesrice"){
            contributionsCollection(organizationID:$org, from:$from, to:$to){
              totalCommitContributions totalPullRequestContributions totalPullRequestReviewContributions
            }
          }
        }'''
        data = fetch(query,{'org':org,'from':start.isoformat()+'T00:00:00Z',
                          'to':end.isoformat()+'T23:59:59Z'})['user']['contributionsCollection']
        counts = [data[k] for k in FIELDS]
        if not all(type(v) is int and v>=0 for v in counts):
            raise ValueError('Missing contribution data')
        rows[month] = tuple(a+b for a,b in zip(rows.get(month,(0,0,0)),counts))
        start = nxt
    return rows

def graphic(day, rows, mobile, extra):
    w = 440 if mobile else 850
    h = 456 if mobile else 395
    totals = tuple(map(sum,zip(*rows.values())))
    parts=[f'''<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}">
<title>Mines Formula contributions since September 2026, updated {day:%b %d, %Y}</title>
<defs>
<linearGradient id="sky" x2="1" y2="0.3"><stop stop-color="#eee6d6"/><stop offset="1" stop-color="#b8a4de"/></linearGradient>
<pattern id="flag" width="18" height="18" patternUnits="userSpaceOnUse"><path d="M0 0h9v9H0zM9 9h9v9H9z" fill="#292337"/></pattern>
<path id="lap" pathLength="100" d="M12 67L76 12Q86 4 101 11L150 35Q159 40 169 34L207 10C225 -1 243 12 230 29L182 85Q173 95 160 86L124 58Q114 50 102 56L42 91Q3 109 8 77Z"/>
</defs>
<style>@media(prefers-reduced-motion:no-preference){{.runner{{animation:lap 12s linear infinite}}@keyframes lap{{to{{stroke-dashoffset:-100}}}}}} </style>
<rect width="100%" height="100%" rx="18" fill="#292337"/>
<path d="M0 18Q0 0 18 0H{w-18}Q{w} 0 {w} 18V118H0Z" fill="url(#sky)"/>
<g transform="translate({w-(145 if mobile else 284)} {30 if mobile else 7}) scale({.55 if mobile else 1})" stroke-linejoin="round" fill="none">
<use href="#lap" stroke="#292337" stroke-width="11"/><use href="#lap" stroke="#eee6d6" stroke-width="1" stroke-dasharray="1 1.2"/><use href="#lap" class="runner" stroke="#a8cdb4" stroke-width="7" stroke-dasharray="5 95" stroke-linecap="round"/>
</g>''']
    def label(x,y,txt,size,color='#eee6d6',weight=400,anchor='start'):
        parts.append(f'<text x="{x}" y="{y}" font-family="Trebuchet MS,Arial,sans-serif" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{txt}</text>')
    ink='#292337'
    x=16 if mobile else 28
    parts.append(f'<rect x="{x}" y="18" width="36" height="18" transform="skewX(-10)" fill="url(#flag)"/>')
    label(x+44,33,'FORMULA SAE',15,ink,700)
    label(x,73,'Mines Formula',32 if mobile else 41,ink,700)
    label(x,101,'Since Sep 2026  /  Updated '+day.strftime('%b %d, %Y'),14 if mobile else 20,ink)
    recent=list(rows.items())[-4:]
    colors=['#c9b6eb','#a8cdb4','#eee6d6']
    if mobile:
        for j,(d,_) in enumerate(recent):
            label(187+64*j,153,d.strftime('%b'),16,'#d6c9e8',400,'middle')
    peak=max(max(values) for _,values in recent)
    for i,(total,name,color) in enumerate(zip(totals,['Commits','PRs opened','PRs reviewed'],colors)):
        if mobile:
            y=191+78*i
            label(17,y,total,31,color,700)
            label(17,y+24,name,17)
            for j,(_,values) in enumerate(recent):
                cx=187+64*j
                v=values[i]
                label(cx,y+5,v,21,color,700,'middle')
                parts.append(f'<rect x="{cx-23}" y="{y+18}" width="{46*v/peak:.2f}" height="5" fill="{color}" rx="2"/>')
        else:
            left=28+i*277
            label(left,173,total,43,color,700)
            label(left,203,name,22,'#eee6d6',700)
            for j,(d,values) in enumerate(recent):
                y=240+31*j
                label(left,y,d.strftime('%b'),19)
                label(left+234,y,values[i],19,color,700,'end')
                parts.append(f'<path d="M{left+55} {y-7}h140" stroke="#494156" stroke-width="8"/><path d="M{left+55} {y-7}h{140*values[i]/peak:.2f}" stroke="{color}" stroke-width="8"/>')
    scope='Includes accessible private activity' if extra else 'Public updates since Dec 24, 2026'
    if mobile:
        label(17,411,'Totals since Sep 2026 · Last four months shown',16)
        label(17,435,scope,16,'#d6c9e8')
    else:
        label(28,372,'Last four months shown    /    '+scope,17,'#d6c9e8')
    return ''.join(parts)+'</svg>'

def build(day,rows,extra):
    totals=tuple(map(sum,zip(*rows.values())))
    summary=f'Mines Formula since Sep 2026 · Updated {day:%b %d, %Y} · {totals[0]} commits · {totals[1]} PRs opened · {totals[2]} PRs reviewed'
    md=(ROOT/'README.md').read_text(encoding='utf8')
    version = f'{day:%Y%m%d}-' + '-'.join(map(str, totals))
    block=f'''<picture>
  <source media="(max-width: 700px)" srcset="https://raw.githubusercontent.com/zainlikesrice/zainlikesrice/refs/heads/main/assets/period-small.svg?v={version}">
  <img src="https://raw.githubusercontent.com/zainlikesrice/zainlikesrice/refs/heads/main/assets/period.svg?v={version}" width="100%" alt="{summary}">
</picture>

'''
    md,n=re.subn(r'<picture>\s*<source [^>]*period-small\.svg(?:\?v=[0-9-]+)?">.*?(?=<details>)',block,md,flags=re.S)
    if n!=1: raise ValueError('Expected one statistics section')
    note='Includes accessible private activity.' if extra else 'Includes verified team activity through Dec 23, 2026 and public team contributions since then.'
    md,n=re.subn(r'\*\*Mines Formula [^\n]*\*\*.*?(?=</details>)',f'**{summary}**\n\n{note}\n\n',md,flags=re.S)
    if n!=1: raise ValueError('Expected one text summary')
    return {'README.md':md,'assets/period.svg':graphic(day,rows,False,extra),
            'assets/period-small.svg':graphic(day,rows,True,extra),
            'assets/range.svg':header(day),'assets/night.svg':header(day,True)}

if __name__=='__main__':
    now=datetime.now(timezone.utc)
    today=now.astimezone(ZoneInfo('America/Denver')).date()
    rows=collect(now.date())
    for name,content in build(today,rows,bool(os.getenv('FORMULA_READ_TOKEN'))).items():
        (ROOT/name).write_text(content,encoding='utf8')

