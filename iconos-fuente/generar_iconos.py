import random, subprocess, os
OUT='/home/claude/iconos'
def mix(h,o,t):
    a=[int(h[i:i+2],16) for i in (1,3,5)]; b=[int(o[i:i+2],16) for i in (1,3,5)]
    return '#%02x%02x%02x'%tuple(round(x+(y-x)*t) for x,y in zip(a,b))
def pinos(seed):
    r=random.Random(seed); d='M0 512 V470 '; x=0
    while x<512:
        w=r.randint(14,24); h=r.randint(26,52); base=468+r.randint(-4,6)
        d+='L%d %d L%d %d L%d %d '%(x,base,x+w/2,base-h,x+w,base); x+=w-r.randint(2,6)
    return d+'L512 470 V512 Z'
def nevado(bg,seed):
    top=mix(bg,'#ffffff',.34); low=mix(bg,'#ffffff',.14); mid=mix(bg,'#ffffff',.07); near=mix(bg,'#000000',.4)
    return f'''<defs><linearGradient id="monte" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{top}"/><stop offset="1" stop-color="{low}"/></linearGradient></defs>
<path fill="url(#monte)" d="M0 512V424C70 414 130 398 190 376S268 326 306 288L330 258 346 270 362 246 378 264 394 250 412 266 430 256C452 280 478 310 512 328V512Z"/>
<path fill="#f4f8fb" d="M296 300C312 286 322 272 330 258L346 270 362 246 378 264 394 250 412 266 430 256C442 270 454 284 470 300 458 298 450 304 440 296 432 306 422 294 412 304 402 292 392 304 382 292 372 304 362 292 352 304 342 294 332 306 322 296 312 306Z"/>
<path fill="{mid}" d="M0 512V440C90 428 150 446 240 436S400 414 512 430V512Z"/>
<path fill="{near}" d="{pinos(seed)}"/>'''
def glifo(app,ac):
    if app=='portada': return f'''
<path d="M334 104A44 44 0 1 0 366 172 36 36 0 1 1 334 104Z" fill="#ffe7a8" opacity=".9"/>
<path d="M156 250L256 160 356 250" fill="none" stroke="{ac}" stroke-width="26" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M184 236L256 172 328 236V330A10 10 0 0 1 318 340H194A10 10 0 0 1 184 330Z" fill="{ac}"/>
<rect x="232" y="276" width="44" height="64" rx="8" fill="#0b1220"/>
<rect x="290" y="252" width="28" height="28" rx="5" fill="#fff3c9"/>
<rect x="196" y="252" width="28" height="28" rx="5" fill="#fff3c9"/>'''
    if app=='cielo': return f'''
<circle cx="306" cy="170" r="92" fill="#ffd36b" opacity=".18"/>
<circle cx="306" cy="170" r="62" fill="#ffd36b"/>
<g fill="url(#nube)"><circle cx="206" cy="256" r="56"/><circle cx="280" cy="222" r="74"/><circle cx="350" cy="262" r="50"/><rect x="150" y="256" width="250" height="62" rx="31"/></g>'''
    if app=='tinaco': return f'''
<defs><clipPath id="cuerpo"><rect x="160" y="160" width="192" height="176" rx="54"/></clipPath></defs>
<path d="M172 186Q256 104 340 186Z" fill="#cfe6ef"/>
<rect x="222" y="118" width="68" height="22" rx="9" fill="#e6f3f8"/>
<rect x="160" y="160" width="192" height="176" rx="54" fill="#e6f3f8"/>
<g clip-path="url(#cuerpo)"><path d="M150 236q25-14 50 0t50 0 50 0 50 0 50 0V350H150Z" fill="{ac}"/>
<path d="M150 252q25-10 50 0t50 0 50 0 50 0 50 0V350H150Z" fill="{mix(ac,'#000000',.18)}" opacity=".5"/></g>
<g stroke="#0b2a36" stroke-opacity=".28" stroke-width="6" stroke-linecap="round"><path d="M166 206H346M164 298H348"/></g>
<rect x="160" y="160" width="192" height="176" rx="54" fill="none" stroke="#ffffff" stroke-opacity=".6" stroke-width="5"/>'''
    if app=='huerto': return f'''
<path d="M256 286C256 252 254 222 256 196" fill="none" stroke="{ac}" stroke-width="14" stroke-linecap="round"/>
<path d="M252 232C212 238 176 212 166 170 208 160 246 184 252 232Z" fill="{mix(ac,'#ffffff',.25)}"/>
<path d="M260 204C270 156 312 128 360 132 358 180 314 210 260 204Z" fill="{ac}"/>
<path d="M248 226C222 214 200 196 184 176M266 198C292 182 316 164 342 146" stroke="{mix(ac,'#000000',.35)}" stroke-width="4" stroke-linecap="round" fill="none"/>
<rect x="160" y="280" width="192" height="20" rx="8" fill="#4a3220"/>
<rect x="148" y="292" width="216" height="48" rx="8" fill="#8a5f38"/>
<path d="M148 316H364" stroke="#6b4628" stroke-width="4"/>'''
    if app=='calendario':
        hojas=''
        for ang,L in [(-80,46),(-54,70),(-27,92),(0,116),(27,92),(54,70),(80,46)]:
            hojas+=f'<path transform="translate(256 304) rotate({ang})" d="M0 0C-13 -{L*.35} -11 -{L*.78} 0 -{L}C11 -{L*.78} 13 -{L*.35} 0 0Z"/>'
        return f'''
<rect x="148" y="112" width="216" height="226" rx="28" fill="{mix('#07120d','#ffffff',.06)}" stroke="{ac}" stroke-width="12"/>
<path d="M148 160V140A28 28 0 0 1 176 112H336A28 28 0 0 1 364 140V160Z" fill="{ac}"/>
<rect x="194" y="88" width="16" height="44" rx="8" fill="#d6f5e2"/><rect x="302" y="88" width="16" height="44" rx="8" fill="#d6f5e2"/>
<g fill="{ac}">{hojas}</g>
<path d="M256 300V326" stroke="{ac}" stroke-width="8" stroke-linecap="round"/>'''
APPS={'portada':('#0b1220','#f2b544',1),'cielo':('#0a1e30','#62c0f0',2),'tinaco':('#0b2a36','#4db8e0',3),'huerto':('#1d2a14','#9acd5a',4),'calendario':('#07120d','#62d891',5)}
def svg(app,maskable):
    bg,ac,seed=APPS[app]
    g=glifo(app,ac)
    k=.7 if maskable else .84
    g=f'<g transform="translate(236 200) scale({k}) translate(-256 -226)">{g}</g>'
    clip='' if maskable else '<clipPath id="r"><rect width="512" height="512" rx="112"/></clipPath>'
    return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 512 512"><defs>{clip}
<radialGradient id="fondo" cx=".5" cy=".38" r=".7"><stop offset="0" stop-color="{mix(bg,'#ffffff',.14)}"/><stop offset="1" stop-color="{bg}"/></radialGradient>
<radialGradient id="halo" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{ac}" stop-opacity=".22"/><stop offset="1" stop-color="{ac}" stop-opacity="0"/></radialGradient>
<linearGradient id="nube" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#bfe6fb"/><stop offset="1" stop-color="#62c0f0"/></linearGradient></defs>
<g {'' if maskable else 'clip-path="url(#r)"'}><rect width="512" height="512" fill="url(#fondo)"/>
<circle cx="256" cy="226" r="190" fill="url(#halo)"/>{nevado(bg,seed)}{g}</g></svg>'''
for app in APPS:
    for m in (False,True):
        p=f'{OUT}/{app}{"-maskable" if m else ""}.svg'; open(p,'w').write(svg(app,m))
        subprocess.run(['rsvg-convert','-w','512','-h','512',p,'-o',p[:-4]+'-512.png'],check=True)
        if not m: subprocess.run(['rsvg-convert','-w','192','-h','192',p,'-o',p[:-4]+'-192.png'],check=True)
print('ok')
