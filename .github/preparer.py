"""Contrôle le mod, puis prépare l'archive (sortie/), le numéro (version.txt) et les notes (notes.txt)."""
import os,re,sys,zipfile,xml.etree.ElementTree as ET
mod,nom=os.environ['MOD'],os.environ['ZIP']
def stop(m):sys.exit('::error::'+m)
def fichiers(d):return sorted(os.path.join(r,f).replace(os.sep,'/') for r,_,l in os.walk(d) for f in l)
def zipper(cible,paires):
    with zipfile.ZipFile(cible,'w',zipfile.ZIP_DEFLATED) as z:
        for f,n in paires:z.writestr(zipfile.ZipInfo(n,(2026,1,1,0,0,0)),open(f,'rb').read(),zipfile.ZIP_DEFLATED)
l=fichiers(mod)
if not l:stop('Dossier du mod introuvable : '+mod)
for f in l:
    if f.upper().endswith(('.EXML','.MXML')):
        try:ET.parse(f)
        except ET.ParseError as e:stop(f+' est mal formé : '+str(e))
if '\n@author Clément Gagnot' not in open(mod+'/nmsMCM_infos.txt',encoding='utf-8-sig').read().replace('\r',''):stop('La ligne « @author » manque dans nmsMCM_infos.txt.')
m=re.search(r'^## (.+?)\s*$(.*?)(?=^## |\Z)',open('NOUVEAUTES.md',encoding='utf-8').read(),re.M|re.S)
if not m or not re.fullmatch(r'\d+\.\d+\.\d+',m[1]):stop('NOUVEAUTES.md doit commencer par un titre comme « ## 1.0.0 ».')
if not m[2].strip():stop('Il manque les nouveautés de la version '+m[1]+'.')
open('version.txt','w').write(m[1]);open('notes.txt','w',encoding='utf-8').write(m[2].strip()+'\n')
os.makedirs('sortie',exist_ok=True)
zipper('sortie/'+nom+'.zip',[(f,f) for f in l])
if os.path.isdir('Load first'):zipper('sortie/'+nom+'-Load-first.zip',[(f,os.path.basename(f)) for f in fichiers('Load first')])
print('Version',m[1],':',len(l),'fichiers')
