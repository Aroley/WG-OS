# Builds the two prototype pages from src.html:
#   index.html  = shared kitchen screen (iPad, WG view only)
#   phone.html  = each flatmate's phone app (WG / Me toggle)
import base64
fav='data:image/svg+xml;base64,'+base64.b64encode(open('favicon.svg','rb').read()).decode()
src=open('src.html').read().replace('<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Unbounded:wght@700;900&display=swap" rel="stylesheet">','<style>'+open('fonts.css').read()+'</style>').replace('<link rel="preconnect" href="https://fonts.googleapis.com">\n','').replace('<title>','<link rel="icon" type="image/svg+xml" href="'+fav+'">\n<title>',1).replace('/*BASECSS*/',open('base.css').read()).replace('/*CHARS*/',open('chars.js').read()).replace('/*LOOKS*/',open('looks.js').read()).replace('/*PARTS*/',open('parts.js').read())
links='<p id="helpbar">'
sw='<style>#swl{position:fixed;left:12px;top:12px;z-index:9;font:700 13px "DM Sans",sans-serif;background:#111;color:#D4F24A;border-radius:999px;padding:8px 14px;text-decoration:none}</style>'
kiosk=src.replace('/*PHONECSS*/','').replace('/*WGV*/',"window.WGV='kiosk'").replace(links,sw+'<a id="swl" href="phone.html" target="_blank" rel="noopener">Open a flatmate’s phone ↗</a>'+links).replace('Prototype · WG/Me switch top-left · ','Kitchen screen · ')
phone=src.replace('/*PHONECSS*/',open('phone.css').read()).replace('/*WGV*/',"window.WGV='phone'").replace('<title>WG OS Prototype</title>','<title>WG OS Phone</title>').replace(links,sw+'<a id="swl" href="index.html" target="_blank" rel="noopener">Open the kitchen screen ↗</a>'+links).replace('Prototype · WG/Me switch top-left · ','Phone app · WG / Me toggle under the header · ')
open('index.html','w').write(kiosk); open('phone.html','w').write(phone); print(len(kiosk),len(phone))
