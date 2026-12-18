# Builds everything and copies the finished static site into ../docs (the folder GitHub Pages serves).
#   docs/index.html        kitchen screen
#   docs/phone.html        phone app
#   docs/maker/index.html  character maker
#   docs/characters/*.svg  the starting characters
import os, shutil, subprocess, sys
here=os.path.dirname(os.path.abspath(__file__)); os.chdir(here)
subprocess.run([sys.executable,'build.py'],check=True)
subprocess.run([sys.executable,'maker/build.py'],check=True)
out=os.path.join(here,'..','docs')
shutil.rmtree(out,ignore_errors=True); os.makedirs(os.path.join(out,'maker'))
for f in ['index.html','phone.html']: shutil.copy(f,out)
shutil.copy('maker/index.html',os.path.join(out,'maker'))
shutil.copytree('characters',os.path.join(out,'characters'))
shutil.copy('third_party/HUMATION-LICENSE.md',out)
open(os.path.join(out,'.nojekyll'),'w').close()   # serve files as-is, no Jekyll processing
print('site ready in', os.path.normpath(out))
