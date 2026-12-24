from datetime import date,timezone,datetime
from pathlib import Path
import math
root=Path(__file__).resolve().parent
def header(day, dark=False):
    fraction=(day-date(day.year,1,1)).days/(date(day.year+1,1,1)-date(day.year,1,1)).days
    x=round(490+fraction*450,2)
    def ridge(i):
        pts=[]
        for a in range(340,1041,4):
            y=192+i*3-(124-i*2.4)*math.exp(-((a-730-i*3)/128)**2)-(78-i)*math.exp(-((a-960+i*2)/76)**2)
            y+=8*math.sin(a*.032+i*.09)+4*math.sin(a*.082+i*.14)+2*math.sin(a*.17+i*.1)
            pts.append(f'{a},{y:.1f}')
        return '<polyline points="'+' '.join(pts)+'" fill="none" stroke="currentColor" stroke-opacity="'+str(round(.88-i*.018,2))+'"/>'
    bg, lines, ink, sun = ('#292337','#b8a4de','#eee6d6','#a8cdb4') if dark else ('#eee6d6','#6b4487','#292337','#b8a4de')
    if dark:
        sky = f'<rect width="100%" height="100%" fill="{bg}"/>'
    else:
        sky = '<defs><linearGradient id="sky" x2="1" y2="0.45"><stop stop-color="#d6c9e8"/><stop offset=".7" stop-color="#e9dfd4"/><stop offset="1" stop-color="#eee6d6"/></linearGradient></defs><rect width="100%" height="100%" fill="url(#sky)"/>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="260" viewBox="0 0 1000 260">
<title>Zain M · {day:%d %b %Y} · {fraction:.0%} of the year elapsed</title>
<style>
svg{{color:{lines}}}.ink{{fill:{ink}}}.sun{{fill:{sun}}}
@media(prefers-reduced-motion:no-preference){{.halo{{animation:breathe 7s ease-in-out infinite alternate}}@keyframes breathe{{from{{opacity:.08}}to{{opacity:.36}}}}}}
</style>{sky}
<defs><linearGradient id="fade"><stop stop-color="white" stop-opacity="0"/><stop offset=".27" stop-color="white"/></linearGradient><mask id="m"><rect x="340" width="670" height="260" fill="url(#fade)"/></mask></defs>
<circle cx="848" cy="66" r="39" class="sun halo" opacity=".16"/><circle cx="848" cy="66" r="29" class="sun"/>
<g mask="url(#m)">{''.join(ridge(i) for i in range(35))}</g>
<text x="46" y="129" class="ink" font-family="Trebuchet MS,Arial,sans-serif" font-size="96" font-weight="700" letter-spacing="-5">Zain M</text>
<text x="51" y="171" font-family="monospace" font-size="24" fill="currentColor">@zainlikesrice</text>
<text x="51" y="230" class="ink" font-family="monospace" font-size="17" letter-spacing="2">{day:%Y}  /  {day:%d %b}  ·  YEAR {fraction:.0%}</text>
<path d="M490 224H940" stroke="currentColor" stroke-width="3" opacity=".45"/>
<path d="M490 224H{x}" stroke="currentColor" stroke-width="3"/><circle cx="{x}" cy="224" r="7" stroke="{ink}" stroke-width="2" class="sun"/>
</svg>'''

# From GitHub's monthly contribution summaries, restricted to Mines Formula.
# Include aggregate counts only. Update the period and alt text with each snapshot.
months = [('Sep',3,3,1),('Oct',21,11,2),('Nov',34,15,1),('Dec',6,7,3)]

def activity():
    out = ['''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 840 258" width="840" height="258" font-family="Calibri,Arial,sans-serif">
<title>Mines Formula contributions, September 1 to December 24, 2026</title>
<style>@media (prefers-reduced-motion:no-preference){.bar{transform-box:fill-box;transform-origin:left center;animation:sweep .75s ease-out both}@keyframes sweep{from{transform:scaleX(0)}to{transform:scaleX(1)}}}</style>
<rect width="840" height="258" rx="16" fill="#292337"/>''']
    def text(x,y,value,size=25,color='#eee6d6',weight=400,anchor='start'):
        out.append(f'<text x="{x}" y="{y}" font-family="{"Trebuchet MS,Arial,sans-serif" if size>=25 else "Calibri,Arial,sans-serif"}" font-size="{size}" fill="{color}" font-weight="{weight}" text-anchor="{anchor}">{value}</text>')
    for i,(label,color) in enumerate(zip(['Commits','PRs opened','PRs reviewed'],['#b8a4de','#a8cdb4','#eee6d6'])):
        x=280*i
        if i:
            out.append(f'<path d="M{x} 23v211" stroke="#635a6a"/>')
        values=[row[i+1] for row in months]
        text(x+26,60,sum(values),48,color,700)
        text(x+26,94,label,25,'#eee6d6',600)
        for j,(month,*_) in enumerate(months):
            y=129+34*j
            text(x+26,y,month,23)
            text(x+255,y,values[j],23,anchor='end')
            out.append(f'<rect x="{x+86}" y="{y-13}" width="127" height="9" rx="4" fill="#494156"/>')
            out.append(f'<rect class="bar" x="{x+86}" y="{y-13}" width="{127*values[j]/34:.2f}" height="9" rx="3" fill="{color}" style="animation-delay:{j*.09:.2f}s"/>')
    return ''.join(out)+'</svg>'

def draw(today):
    for name,svg in [('range.svg',header(today)),('night.svg',header(today,True)),('activity.svg',activity())]:
        (root/'assets'/name).write_text(svg,encoding='utf8')

if __name__=='__main__':
    draw(datetime.now(timezone.utc).date())
