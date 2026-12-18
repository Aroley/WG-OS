# Builds parts.js from the Humation asset package (MIT, see third_party/HUMATION-LICENSE.md)
import json,re,sys,os
HM=sys.argv[1]
m=json.load(open(os.path.join(HM,'manifest.json')))
off={l['id']:(l['offset']['x'],l['offset']['y']) for l in m['layerSlots']}
def rnd(x): return re.sub(r'-?\d+\.\d{3,}',lambda q:('%.2f'%float(q.group())).rstrip('0').rstrip('.'),x)
out={};order={}
for p in m['parts']:
    L=p['layers'][0];src=open(os.path.join(HM,L['svgPath'])).read()
    root=re.search(r'<svg([^>]*)>',src);inner=src[root.end():src.rindex('</svg>')]
    attrs=re.sub(r'\s(width|height|viewBox|xmlns(:\w+)?)="[^"]*"','',root.group(1)).strip()
    inner=re.sub(r'\s+',' ',rnd(inner)).replace('> <','><').strip()
    x,y=off[L['layerSlot']]
    g='<g transform="translate(%s %s)"%s>%s</g>'%(x,y,(' '+attrs) if attrs else '',inner)
    out[p['id']]={'s':p['selectionSlot'],'n':p['name'],'g':g}
    order.setdefault(p['selectionSlot'],[]).append(p['id'])
open('parts.js','w').write('/* Humation 1 parts, MIT licence, (c) 2026 Humation contributors. https://github.com/humation-labs/humation */\nconst HP='+json.dumps(out,separators=(',',':'),ensure_ascii=False)+';const HPO='+json.dumps(order)+';')
print(len(open('parts.js').read()), {k:len(v) for k,v in order.items()})
