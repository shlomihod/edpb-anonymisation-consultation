import json,re
S='work'; R='.'
t=open(S+'/page/template.html').read(); js=open(S+'/page/app.js').read(); d=open(S+'/data.json').read(); F=json.load(open(S+'/facts.json'))
F['medianf']=f"{F['median']:,}"
for k,v in F.items(): t=t.replace('{{'+k+'}}',str(v))
assert '{{' not in t, re.findall(r'\{\{.*?\}\}',t)
d=d.replace('</','<\\/').replace('<!--','<\\!--')
t=t.replace('/*FONT*/',open(S+'/font/embed.css').read())
t=t.replace('/*DATA*/',d).replace('/*JS*/',js)
open(R+'/docs/index.html','w').write(t); print(len(t))
