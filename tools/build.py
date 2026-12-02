import json,sys
d=json.load(open(sys.argv[1])); a=open(sys.argv[2]).read(); out=sys.argv[3]
import pathlib; t=open(pathlib.Path(__file__).with_name('template.html')).read()
t=t.replace('__TITLE__',d['title']).replace('__SUBJECT__',d['subject']).replace('__DATE__',d['date'])
t=t.replace('__DATA__',json.dumps(d,ensure_ascii=False)).replace('__AUDIO__',a)
open(out,'w').write(t); print(len(t))
