import re, json, subprocess
PDF = '/Users/anim21/Documents/Viva Prep/KU_Complete.pdf'
BIN = '/opt/homebrew/bin/'
text = subprocess.check_output([BIN+'pdftotext','-layout','-enc','UTF-8',PDF,'-']).decode('utf-8')
items = []
stop = {'with','from','theory','theories','other','under','between','their'}
for n, page in enumerate(text.split(chr(12)), 1):
    L = [x.strip() for x in page.splitlines()]
    d = next((i for i,x in enumerate(L) if x.startswith('Definition:')), None)
    if d is None: continue
    def find(key):
        return next(i for i,x in enumerate(L) if x.startswith(key))
    b, g, v = find('Bangladesh:'), find('Global:'), find('Viva:')
    title = [x for x in L[:d] if x][-1]
    end = d
    while end < b-1 and not L[end].endswith('.'): end += 1
    def join(a, z):
        return ' '.join(x for x in L[a:z] if x)
    q = v
    while q < len(L)-1 and not L[q].endswith(('?','.')): q += 1
    f = next((i for i in range(q+1,len(L)) if 'KU Review' in L[i] or L[i].startswith('Afif Ibn')), len(L))
    df = join(d, end+1)[11:].strip()
    clue = df
    for w in re.findall('[A-Za-z]{4,}', title):
        if w.lower() not in stop:
            clue = re.sub('(?i)(?<![A-Za-z])'+w+'[a-z]*', '_____', clue)
    part = sum(1 for s in (3,28,46,62,77,95) if s <= n)
    items.append(dict(id=n, p=part, t=title, d=df, c=clue, bd=join(b,g)[11:].strip(), gl=join(g,v)[7:].strip(), q=join(v,q+1)[5:].strip(), a=join(q+1,f)))
    subprocess.check_call([BIN+'pdftoppm','-jpeg','-jpegopt','quality=82','-scale-to-x','1100','-scale-to-y','-1','-f',str(n),'-l',str(n),'-singlefile',PDF,'s/'+str(n)])
open('data.js','w',encoding='utf-8').write('const D='+json.dumps(items, ensure_ascii=False)+';')
print(len(items), 'items; empty fields:', [i['id'] for i in items if not all(i[k] for k in ('t','d','bd','gl','q','a'))])
print('long:', [i['id'] for i in items if len(i['d'])>260 or len(i['a'])>300 or len(i['t'])>70])
for i in items[::25]: print(i['t'], '|', i['c'], '|', i['a'])
