import base64, pathlib, re
S='/tmp/claude-0/-home-claude/fac88148-91b7-57ea-8b82-901971d5ec2b/scratchpad'
F=pathlib.Path(S)/'fonts'
def b64(p): return base64.b64encode(pathlib.Path(p).read_bytes()).decode()
FACES=[('Big Shoulders Display','normal','100 900','BigShouldersDisplay.ttf'),('Hanken Grotesk','normal','100 900','HankenGrotesk.ttf'),
 ('Noto Serif','italic','100 900','NotoSerif-Italic.ttf'),('Noto Serif SC','normal','600','sc-sub.ttf'),('Noto Naskh Arabic','normal','400 700','NotoNaskhArabic.ttf')]
def css():
    return ''.join(f"@font-face{{font-family:'{n}';font-style:{s};font-weight:{w};src:url(data:font/ttf;base64,{b64(F/f)}) format('truetype')}}" for n,s,w,f in FACES)
M='/home/claude/src-media/'
POOL=[M+'src-action.jpg',M+'src-celebrate.jpg',M+'src-trophy.jpg',M+'src-firstteam.jpg']
def setup(page):
    page.route(re.compile(r'https://fonts\.(googleapis|gstatic)\.com/.*'), lambda r: r.fulfill(status=200, content_type='text/css', body=''))
    def cdn(r):
        u=r.request.url
        f=M+'src-action.jpg' if 'photo_2025-12-17_18-19-42' in u else POOL[hash(u.split('?')[0])%len(POOL)]
        r.fulfill(status=200, content_type='image/jpeg', body=pathlib.Path(f).read_bytes())
    page.route(re.compile(r'https://images\.squarespace-cdn\.com/.*'), cdn)
def fonts(page):
    page.add_style_tag(content=css())
    page.evaluate("document.fonts.ready")
