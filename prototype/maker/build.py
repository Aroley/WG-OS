# Builds maker/index.html: run from prototype/ with  python3 maker/build.py
s=open('maker/src.html').read().replace('/*FONTS*/',open('fonts.css').read()).replace('/*PARTS*/',open('parts.js').read())
open('maker/index.html','w').write(s);print(len(s))
