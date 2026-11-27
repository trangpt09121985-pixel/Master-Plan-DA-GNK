# Ghép dữ liệu, font, logo vào template -> index.html (một tệp tự chứa)
import json, base64, os, sys
H = os.path.dirname(os.path.abspath(__file__))
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(H, '..', 'index.html')
def b64(p): return base64.b64encode(open(os.path.join(H, 'assets', p), 'rb').read()).decode()
LAT = 'U+0000-00FF,U+0131,U+0152-0153,U+02BB-02BC,U+02C6,U+02DA,U+02DC,U+0304,U+0308,U+0329,U+2000-206F,U+20AC,U+2122,U+2191,U+2193,U+2212,U+2215,U+FEFF,U+FFFD'
VI = 'U+0102-0103,U+0110-0111,U+0128-0129,U+0168-0169,U+01A0-01A1,U+01AF-01B0,U+0300-0301,U+0303-0304,U+0308-0309,U+0323,U+0329,U+1EA0-1EF9,U+20AB'
css = []
for w in (400, 600, 700):
    for sub, rng in (('latin', LAT), ('vietnamese', VI)):
        css.append("@font-face{font-family:'Inter';font-style:normal;font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}" % (w, b64('inter-%s-%d-normal.woff2' % (sub, w)), rng))
for w in (600, 700):
    css.append("@font-face{font-family:'Sora';font-style:normal;font-weight:%d;font-display:swap;src:url(data:font/woff2;base64,%s) format('woff2');unicode-range:%s}" % (w, b64('sora-latin-%d-normal.woff2' % w), LAT))
data = json.load(open(os.path.join(H, 'data_v2.json')))
js = json.dumps(data, ensure_ascii=False, indent=1).replace('</', '<\\/')
t = open(os.path.join(H, 'template.html'), encoding='utf-8').read()
t = t.replace('/*__FONTS__*/', '/* Font Inter, Sora – SIL Open Font License 1.1 (nhúng, không tải ngoài) */\n' + '\n'.join(css))
t = t.replace('__LOGO__', 'data:image/webp;base64,' + b64('logo.webp'))
t = t.replace('/*__DATA__*/', 'const DATA = ' + js + ';')
pass
open(OUT, 'w', encoding='utf-8').write(t)
print(OUT, round(len(t.encode()) / 1024), 'KB')
