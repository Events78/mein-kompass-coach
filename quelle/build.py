import re,sys
src=open('src.html',encoding='utf-8').read()
def build(mode):
    s=src
    keep,drop=('C','S') if mode=='coach' else ('S','C')
    s=re.sub(rf'<!--{drop}-->.*?<!--/{drop}-->','',s,flags=re.S)
    s=s.replace(f'<!--{keep}-->','').replace(f'<!--/{keep}-->','')
    s=s.replace('__MODE__',mode).replace('__TITLE__','Mein Kompass' if mode=='student' else 'Mein Kompass Coach')
    return s
out=sys.argv[1]
open(f'{out}/index.html','w',encoding='utf-8').write(build('student'))
open(f'{out}/coach.html','w',encoding='utf-8').write(build('coach'))
