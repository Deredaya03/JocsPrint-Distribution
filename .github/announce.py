"""Build a Discord announcement offline. Only --send reads the webhook."""
import hashlib, http.client, json, os, re, secrets, subprocess, sys, time
from pathlib import Path
from urllib.request import urlopen
from PIL import Image, ImageDraw, ImageFont

edition = sys.argv[1]
label, accent, platform = {
    'classic': ('Classic', '#45e5ac', 'WINDOWS   /   LEVILAMINA'),
    'independent': ('Independent', '#ba98ff', 'WINDOWS   /   AMML'),
    'link': ('Link', '#48d9ff', 'WEB   /   VISOR 3D')
}[edition]
def read(name):
    return Path(name).read_text(encoding='utf-8-sig').strip()

def public_notes(version):
    p=Path('.github/discord-notes.md')
    if not p.is_file():return ''
    title,_,body=read(p).partition('\n')
    return body.strip() if title.strip()=='# '+version else ''

def data():
    if edition == 'classic':
        info = json.loads(read('build-info.json'))
        version = info['packageVersion']
        notes = read('CHANGELOG.md').split('## '+version,1)[-1].split('\n## ',1)[0]
        url = 'https://github.com/Deredaya03/JocsPrint-Distribution/releases/tag/v'+version
        if os.getenv('GITHUB_EVENT_NAME') == 'release':
            release = json.loads(read(os.environ['GITHUB_EVENT_PATH']))['release']
            if release['tag_name'].lstrip('v') != version or not any(a['name'].endswith('.zip') and a['size'] for a in release['assets']):
                sys.exit('La version o el ZIP de la entrega no coincide.')
            notes = release.get('body') or notes
            url = release['html_url']
        return 'v'+version, 'Bedrock '+info['bedrock'], notes, '[Ver descarga y notas]('+url+')'
    if edition == 'independent':
        head = Path('channel.bin').read_bytes()[64:].decode('ascii')
        name, game, rev, digest = head.split('|')
        if name!='JP-INDEPENDENT' or game!='1.26.70.3' or not rev.isdecimal() or hashlib.sha256(Path('r'+rev+'.bin').read_bytes()).hexdigest()!=digest:
            sys.exit('El paquete no coincide con el canal.')
        notes = public_notes('r'+rev)
        return 'r'+rev, 'Bedrock 1.26.70.03', notes or 'Ya está disponible una nueva revisión del módulo independiente.', 'En **F10 → Avanzado** puedes buscar la actualización. Reinicia Minecraft después de la descarga.'
    version = re.search(r'/viewer\.js\?v=(\d+)',read('index.html'))[1]
    if os.getenv('GITHUB_EVENT_NAME')=='push':
        before=json.loads(read(os.environ['GITHUB_EVENT_PATH']))['before']
        old=subprocess.check_output(['git','show',before+':index.html'])
        if ('/viewer.js?v='+version+'"').encode() in old:
            sys.exit(0)
    notes = public_notes('v'+version)
    return 'v'+version, 'link.deredaya.com', notes or 'Actualizamos el visor de construcciones compartidas. Recarga la página para ver los cambios.', '[Abrir JocsPrint Link](https://link.deredaya.com/)'

def banner(version, subtitle):
    im=Image.new('RGB',(1200,400),'#091220')
    d=ImageDraw.Draw(im)
    rgb=bytes.fromhex(accent[1:])
    def shade(k):
        return tuple(int(x+(y-x)*k) for x,y in zip((9,18,32),rgb))
    for x in range(1200):
        d.line((x,0,x,400),fill=shade(.14*(x/1200)**2))
    for x in range(500,1700,80):
        for slope in [-.5,.5]:
            d.line((x,0,x+400/slope,400),fill=shade(.16))
    def text(x,y,s,size,color,limit=610):
        while True:
            font=ImageFont.truetype('arialbd.ttf' if os.name=='nt' else '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',size)
            if d.textlength(s,font=font)<=limit or size<=16:break
            size-=1
        d.text((x,y),s,font=font,fill=color,anchor='lm')
    d.rounded_rectangle((58,48,68,78),5,fill=accent)
    text(84,64,'JOCSPRINT    /    '+label.upper(),24,accent)
    text(54,171,version,108,'#f6f9ff',540)
    text(60,270,subtitle,35,'#dce9fa')
    text(60,339,platform,20,'#9bb2cb')
    def cube(i,j,k):
        x,y=924+55*(i-j),167+27*(i+j)-55*k
        a,b,c,e=(x-54,y),(x,y-26),(x+54,y),(x,y+26)
        d.polygon([a,b,c,e],fill=shade(.98))
        d.polygon([a,e,(x,y+80),(x-54,y+54)],fill=shade(.64))
        d.polygon([c,e,(x,y+80),(x+54,y+54)],fill=shade(.36))
    for k in range(3):
        for i in range(3):
            for j in range(3):
                if k==0 or k==1 and (i!=2 or j!=2) or k==2 and (i==0 or j==0):
                    cube(i,j,k)
    im.save('banner.png')

def post(payload):
    match=re.fullmatch(r'https://(?:canary\.|ptb\.)?discord\.com/api/(?:v\d+/)?webhooks/(\d+)/([\w.-]+)',os.environ.get('DISCORD_WEBHOOK_URL','').strip())
    if not match:sys.exit('Configura DISCORD_WEBHOOK_URL en los secretos de Actions.')
    boundary=secrets.token_hex(20)
    body=(f'--{boundary}\r\nContent-Disposition: form-data; name="payload_json"\r\nContent-Type: application/json\r\n\r\n'.encode()
          +json.dumps(payload).encode()+f'\r\n--{boundary}\r\nContent-Disposition: form-data; name="files[0]"; filename="banner.png"\r\nContent-Type: image/png\r\n\r\n'.encode()
          +Path('banner.png').read_bytes()+f'\r\n--{boundary}--\r\n'.encode())
    try:
        conn=http.client.HTTPSConnection('discord.com',timeout=25)
        conn.request('POST','/api/webhooks/'+'/'.join(match.groups())+'?wait=true',body,{'Content-Type':'multipart/form-data; boundary='+boundary})
        status=conn.getresponse().status
        conn.close()
    except Exception:
        sys.exit('Error de red. Comprueba Discord antes de repetir.')
    if status!=200:sys.exit(f'Discord HTTP {status}')

version,subtitle,notes,action=data()
banner(version,subtitle)
payload={'username':'JocsPrint · Deredaya','allowed_mentions':{'parse':[]},
         'attachments':[{'id':0,'filename':'banner.png'}],
         'embeds':[{'color':int(accent[1:],16),'title':f'JocsPrint {label} · {version}',
                    'description':notes.strip()[:1800]+'\n\n'+action,
                    'image':{'url':'attachment://banner.png'},
                    'footer':{'text':'Deredaya  •  '+platform.replace('   /   ',' · ')}}]}
Path('preview.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2),encoding='utf8')
if '--send' in sys.argv:
    if edition=='link':
        for _ in range(30):
            try:
                with urlopen('https://link.deredaya.com/',timeout=10) as r:
                    if r.read().decode().replace('\r\n','\n').strip()==read('index.html').replace('\r\n','\n') and urlopen('https://link.deredaya.com/viewer.js?'+version,timeout=10).read(1):
                        break
            except OSError:pass
            time.sleep(10)
        else:sys.exit('El visor publicado aún no coincide con la entrega.')
    post(payload)
