import base64
u=lambda f:'data:image/webp;base64,'+base64.b64encode(open(f,'rb').read()).decode()
U={'@IMG@':'gorsel.webp','@CUT@':'kul.webp','@SEG@':'segunda.webp','@KANAT@':'kanat.webp','@SON@':'sonido.webp','@GRIM@':'grim.webp','@ULQ@':'ulq.webp'}
s=open('sablon.html',encoding='utf8').read()
for k,f in U.items(): s=s.replace(k,u(f))
open('index.html','w',encoding='utf8').write(s)
