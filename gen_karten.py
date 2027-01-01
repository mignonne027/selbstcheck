"""Erzeugt die Ressourcen-Karten (Variante C) für christina-pletzer.at/ressourcen.
Aufruf: python3 gen_karten.py  -> karte-*.html und vorschau-ressourcen.html"""
import re

src = open('index.html').read()
FONTS = '\n'.join(re.findall(r'@font-face\{[^}]*\}', src))
SERVE = 'https://377aa12b.sibforms.com/serve/'
DATENSCHUTZ = 'https://www.christina-pletzer.at/datenschutzerkl%C3%A4rung'

CSS = '''
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:transparent}
body{font-family:'Lato',Helvetica,sans-serif;color:#342861;-webkit-font-smoothing:antialiased}
.karte{border-radius:20px;padding:34px 36px;display:grid;grid-template-columns:168px minmax(0,1fr) 300px;gap:34px;align-items:center}
.lila{background:#f6f3fc;border:1px solid #e6def4}
.gruen{background:#eef5ec;border:1px solid #dcebd8}
.bild{width:168px;display:flex;justify-content:center}
.rund{width:168px;height:168px;border-radius:50%;overflow:hidden;background:#d9cff0}
.rund img{width:100%;height:100%;object-fit:cover;object-position:center 30%;display:block}
.blatt{width:142px;aspect-ratio:1/1.414;border-radius:8px;overflow:hidden;background:#fff;border:1px solid #e3dcef;box-shadow:0 10px 24px rgba(52,40,97,.13);transform:rotate(-2.5deg)}
.blatt img{width:100%;height:100%;object-fit:cover;object-position:top center;display:block}
.eyebrow{font-weight:700;font-size:12px;letter-spacing:.14em;color:#406f43;margin:0 0 10px}
h2{font-family:'Playfair Display',Georgia,serif;font-weight:500;font-size:28px;line-height:1.25;color:#342861;margin:0 0 14px}
h2 em{font-style:italic;color:#563399;background:linear-gradient(transparent 58%,#d9ead3 58%);padding:0 2px}
.gruen h2 em{background:linear-gradient(transparent 58%,#cfe3c8 58%)}
.txt{font-size:15.5px;line-height:1.65;margin:0 0 10px;color:#3f3566}
.txt:last-of-type{margin-bottom:0}
.blog{display:inline-block;margin-top:12px;font-weight:700;font-size:14.5px;color:#563399;text-decoration:none;border-bottom:1.5px solid #cfc3e4;padding-bottom:1px}
.blog:hover{border-color:#563399}
.form{background:#fff;border-radius:16px;padding:20px 20px 18px;border:1px solid #ece6f6}
.form label.l{display:block;font-weight:700;font-size:13px;color:#563399;margin:0 0 7px}
.input{width:100%;height:46px;border:1px solid #cfc3e4;border-radius:12px;padding:0 14px;font:inherit;font-size:15px;color:#342861;background:#fff;outline:none}
.input:focus{border-color:#563399;box-shadow:0 0 0 3px rgba(86,51,153,.14)}
.input::placeholder{color:#a79cc2}
.check{display:flex;gap:10px;align-items:flex-start;margin:12px 0 0;font-size:12.5px;line-height:1.5;color:#4a3f70;cursor:pointer}
.check input{width:17px;height:17px;margin:1px 0 0;flex:none;accent-color:#563399}
.btn{margin-top:14px;width:100%;height:48px;border:0;border-radius:999px;background:#563399;color:#fff;font:inherit;font-weight:700;font-size:15.5px;cursor:pointer;transition:background .2s}
.btn:hover{background:#482a82}.btn[disabled]{opacity:.7;cursor:wait}
.hinweis{font-size:11.5px;color:#7a6aa3;margin:10px 0 0;line-height:1.45}
.hinweis a{color:#563399}
.err{font-size:12.5px;color:#8a1f3d;margin:8px 0 0}
.err:empty{display:none}
.hidden{position:absolute;left:-9999px;width:1px;height:1px;opacity:0}
.ok{display:none;text-align:left}
.ok p{margin:0;font-size:15px;line-height:1.55}
.ok .t{font-family:'Playfair Display',Georgia,serif;font-size:20px;margin-bottom:6px;color:#563399}
.form.done .ok{display:block}.form.done form{display:none}
@media (max-width:760px){
 .karte{grid-template-columns:1fr;gap:16px;padding:22px 16px 18px;text-align:left;border-radius:18px}
 .bild{width:100%}
 .rund{width:112px;height:112px}
 .blatt{width:108px}
 .eyebrow{margin-bottom:8px}
 h2{font-size:23px;margin-bottom:10px}
 .txt{font-size:15px;line-height:1.6}
 .form{padding:16px 14px 14px}
 .check{font-size:12px}
}
'''

JS = r'''
document.querySelectorAll('.form').forEach(function(box){
  var f=box.querySelector('form'),err=box.querySelector('.err'),mail=box.querySelector('.input'),btn=box.querySelector('.btn'),label=btn.textContent;
  mail.addEventListener('input',function(){err.textContent=''});
  f.addEventListener('submit',function(e){
    e.preventDefault();
    if(!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(mail.value.trim())){err.textContent='Bitte gib eine gültige E-Mail-Adresse ein.';mail.focus();return}
    if(!f.getAttribute('action')){err.textContent='Vorschau – hier wird noch nichts gesendet.';return}
    btn.disabled=true;btn.textContent='Einen Moment …';
    var x=new XMLHttpRequest();x.open('POST',f.getAttribute('action')+'?isAjax=1');
    x.onload=function(){var r={};try{r=JSON.parse(x.responseText)}catch(_){}
      if(r.success){box.classList.add('done')}else{btn.disabled=false;btn.textContent=label;err.textContent='Das hat leider nicht geklappt. Bitte versuche es noch einmal.'}};
    x.onerror=function(){btn.disabled=false;btn.textContent=label;err.textContent='Keine Verbindung. Bitte versuche es noch einmal.'};
    x.send(new FormData(f));
  });
});
'''

def titel(t):
    return re.sub(r'\*(.+?)\*', r'<em>\1</em>', t)

def karte(k, vorschau=False):
    bild = (f'<div class="rund"><img src="{k["bild"]}" alt="{k["alt"]}"></div>' if k['form'] == 'rund'
            else f'<div class="blatt"><img src="{k["bild"]}" alt="{k["alt"]}"></div>')
    texte = ''.join(f'<p class="txt">{t}</p>' for t in k['texte'])
    blog = f'<a class="blog" href="{k["blog"][1]}" target="_top">{k["blog"][0]} →</a>' if k.get('blog') else ''
    action = '' if vorschau else f' action="{SERVE}{k["token"]}"'
    fid = k['id']
    return f'''<div class="karte {k['farbe']}">
  <div class="bild">{bild}</div>
  <div>
    <p class="eyebrow">{k['eyebrow']}</p>
    <h2>{titel(k['titel'])}</h2>
    {texte}{blog}
  </div>
  <div class="form">
    <form method="POST"{action} novalidate>
      <label class="l" for="m-{fid}">{k['label']}</label>
      <input class="input" type="email" id="m-{fid}" name="EMAIL" autocomplete="email" placeholder="Deine E-Mail-Adresse" required>
      <label class="check"><input type="checkbox" name="lists_25[]" value="23"><span>Ja, ich möchte auch den Newsletter der Praxis Pletzer mit Impulsen, Neuigkeiten und Angeboten erhalten (freiwillig, jederzeit abbestellbar).</span></label>
      <input type="text" name="email_address_check" value="" class="hidden" tabindex="-1" autocomplete="off" aria-hidden="true">
      <input type="hidden" name="locale" value="de">
      <button class="btn" type="submit">{k['button']}</button>
      <p class="err" aria-live="polite"></p>
      <p class="hinweis">Mehr dazu in der <a href="{DATENSCHUTZ}" target="_top">Datenschutzerklärung</a>.</p>
    </form>
    <div class="ok" role="status" aria-live="polite"><p class="t">Fast geschafft!</p><p>{k['ok']}</p></div>
  </div>
</div>'''

def seite(title, body, extra=''):
    return f'''<!DOCTYPE html>
<html lang="de"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="robots" content="noindex">
<style>{FONTS}{CSS}{extra}</style></head><body>
{body}
<script>{JS}</script>
</body></html>'''

PDF_OK = 'Bitte schau in dein Postfach und bestätige kurz deine E-Mail-Adresse. Danach bekommst du dein PDF.'
WIX = 'https://static.wixstatic.com/media/'
KARTEN = [
    dict(id='selbstcheck', farbe='lila', form='rund', bild='https://check.christina-pletzer.at/downloads/selbstcheck-schutzmodus.jpg',
         alt='Illustration: Frau aus Puzzleteilen, die sich selbst hält', eyebrow='SELBSTCHECK · 2 MINUTEN',
         titel='In welchem *Schutzmodus* ist dein Nervensystem?',
         texte=['Manchmal reagiert dein Körper schneller, als dein Kopf es verstehen kann. Mit acht kurzen Fragen findest du in etwa zwei Minuten heraus, welche Schutzreaktion dein Nervensystem gerade am meisten nutzt – und was ihm hilft, wieder mehr Sicherheit zu spüren. Kostenlos: Den Link bekommst du per Mail, deine Antworten im Selbstcheck werden nicht gespeichert. Ein Impuls zur Selbstwahrnehmung, keine Diagnose.'],
         label='Link per Mail', button='Link per Mail erhalten',
         ok='Bitte schau in dein Postfach und bestätige kurz deine E-Mail-Adresse. Danach bekommst du den Link zu deinem Selbstcheck.',
         token='MUIFAFFH4ogD7fPzLSWxOj8PFIOi3VOUYAVXvRl9n8BSBEbcB_Cr77kFRIYT_r6yFbiqRBfatqxKb3jgZmLzVveGebE5xwnGsLhqF0pgZxrxdSwxx5Agyk7aqmTK5FUJpddlA3Vt6YrvpCTtNC61N8uYmaMO4CgRU_rCBSyvFmFNhn_o1WFPoyNfQthSCFZTY8NgQDCBNFeLw8Dx',
         datei='karte-selbstcheck.html'),
    dict(id='drei-zustaende', farbe='gruen', form='blatt', bild='https://check.christina-pletzer.at/downloads/dein-nervensystem-drei-zustaende.png',
         alt='Vorschau: Dein Nervensystem – Drei Zustände', eyebrow='ÜBERSICHT · KOSTENLOSES PDF',
         titel='Dein Nervensystem: Drei *Zustände* verstehen',
         texte=['Viele Menschen spüren, dass sie „funktionieren“, aber innerlich oft angespannt, erschöpft oder überfordert sind. Die Polyvagal-Theorie hilft zu verstehen, warum das passiert – und welche Zustände unser Körper durchläuft, wenn er Sicherheit oder Gefahr wahrnimmt.',
                'In dieser Übersicht aus meinem Arbeitsbuch siehst du die drei Zustände deines Nervensystems auf einen Blick: Übererregung, Regulation und Untererregung. Du erfährst, woran du sie im Körper erkennst – und was dir in jedem dieser Zustände guttun kann.'],
         blog=('Zum Blogbeitrag: Wenn Reden allein nicht reicht', 'https://www.christina-pletzer.at/post/wenn-reden-allein-nicht-reicht-traumapsychologiesetzt-dort-an-wo-worte-an-ihre-grenzen-kommen'),
         label='Kostenlos als PDF', button='PDF per Mail erhalten', ok=PDF_OK,
         token='MUIFAOfKUZc1KpDH06Bjm2SC6P3QLB3gSFlAC2vTwcF1Rn4yhEvgsMYxUb0dNR1zqU_lvVP1aWla5iClJNbbjvPp70eq4YzA--h5921QF7bY-ayGVWeEjvVE4SwIZnkqELC1orxH06TRTzbwciz-QJyHvZXjzvdt7mAibuOsiCVAO0sQwXifBGLZ7VEs-RVmF3gI8WRFpN_CKnCJ',
         datei='karte-drei-zustaende.html'),
    dict(id='schutzreaktionen', farbe='lila', form='blatt', bild=WIX + '52f201_07c3048d9299420b9578643f368e5f9e~mv2.png/v1/fit/w_400,h_566,q_90/Schutzreaktionen.png',
         alt='Vorschau: Schutzreaktionen', eyebrow='ÜBERSICHT · KOSTENLOSES PDF',
         titel='*Schutzreaktionen*: Dein Nervensystem verstehen',
         texte=['Warum reagieren wir manchmal mit Wut, Rückzug, Erstarren oder dem Bedürfnis, es allen recht zu machen? Schutzreaktionen sind automatische Antworten deines Nervensystems auf wahrgenommene Gefahr.',
                'In dieser Übersicht lernst du die vier Schutzreaktionen kennen: Kampf (Fight), Flucht (Flight), Erstarren (Freeze) und Anpassen (Fawn).'],
         blog=('Zum Blogbeitrag: Was ist der Fawn Response?', 'https://www.christina-pletzer.at/post/immer-nett-immer-da-warum-es-so-schwerf%C3%A4llt-nein-zu-sagen'),
         label='Kostenlos als PDF', button='PDF per Mail erhalten', ok=PDF_OK,
         token='MUIFAEzilTTDdszKBL0mobpRUdBUwdNzJeBwS-fK81N_ViJUNvbDNiZMx2iR_Ukd1r_xWGW44oVwGCNhpmGTjy3JtG7NVBQvXypxQxb4cV65EpsTsfNDMoDQNoSxz3rF4ZxgJddXrxCPdx2Fp1P-0e9n_GZo4w1hP1do8ydLEMa9pRVyKzdXwzeqp2qr07FCnZYwni2-TfO53z4S',
         datei='karte-schutzreaktionen.html'),
    dict(id='toleranzfenster', farbe='gruen', form='blatt', bild=WIX + '52f201_4929f06da063407cbd201eeda6107397~mv2.png/v1/fit/w_400,h_566,q_90/Toleranzfenster.png',
         alt='Vorschau: Toleranzfenster', eyebrow='ILLUSTRATION · KOSTENLOSES PDF',
         titel='*Toleranzfenster*: Dein Nervensystem in Balance',
         texte=['Kennst du das Gefühl, dass dir plötzlich alles zu viel wird – oder du innerlich abschaltest? Das Toleranzfenster zeigt dir, in welchem Bereich du Anspannung und Gefühle erleben kannst, ohne überfordert zu sein.',
                'Die Illustration macht Über- und Untererregung anschaulich und gibt dir fünf alltagstaugliche Impulse, die dich dabei unterstützen können, wieder in deinen regulierbaren Bereich zurückzufinden.'],
         label='Kostenlos als PDF', button='PDF per Mail erhalten', ok=PDF_OK,
         token='MUIFAEjK_BpaN3tg9vsNugSPA7dKCNriY09_paHfFmDitwmlcPXjMBMqGqL3u2P8kYLPLv0sAZ3Mdvptq3vxHcAOI0Ro6BmMR6LbOnrQwI3oPuBiZeGpsDPqhVmpImilNTjJKFUJJ4UxMD_e8XPB2dvKhvfoVqlaS5RiDy15U9nByc7uyoFU8nqkRpvYQmrr8mtd7gEngYY5VorG',
         datei='karte-toleranzfenster.html'),
    dict(id='trauma-gehirn', farbe='lila', form='blatt', bild=WIX + '52f201_4b3b8994dac44ec6a48576e39f13cfc9~mv2.png/v1/fit/w_400,h_566,q_90/Trauma_und_Gehirn.png',
         alt='Vorschau: Trauma und Gehirn', eyebrow='ÜBERSICHT · KOSTENLOSES PDF',
         titel='Trauma und Gehirn: Verstehen, was in dir *passiert*',
         texte=['Warum kann eine vergangene Erfahrung im Hier und Jetzt noch so präsent sein? Diese Übersicht zeigt dir anschaulich, wie Stress und Trauma im Gehirn, im Körper und im Alltag nachwirken können.',
                'Du findest darin fünf sanfte Impulse zur Regulation und eine Übung, mit der du dich über deine Sinne im Hier und Jetzt orientieren kannst.'],
         label='Kostenlos als PDF', button='PDF per Mail erhalten', ok=PDF_OK,
         token='MUIFALncvNevGpUu1uJZ9pbt56fV_CC_HSMJmrxRNH6HZlaiRhRPDmrtq-kAzlArilCAp38A04hRCfeucbtLQqzP-8YoiTei_-S4gq7BgYn7f0rFtd58Jwp_7U3LiL5lRWQEcA8CYlwz9oxHZNRt21p3oxb7LoZU8fGMCz6HZ5sLBw11Aoy4Ob7O-e6vxfHAbOSWYjqxULaRPs8Z',
         datei='karte-trauma-gehirn.html'),
]

import sys
nur_vorschau = '--vorschau' in sys.argv
if not nur_vorschau:
    for k in KARTEN[1:]:
        open(k['datei'], 'w').write(seite(k['titel'].replace('*', ''), karte(k)))
body = '<div style="max-width:980px;margin:0 auto;padding:28px 0;display:flex;flex-direction:column;gap:32px">' + \
       '\n'.join(karte(k, vorschau=True) for k in KARTEN) + '</div>'
open('vorschau-ressourcen.html', 'w').write(seite('Vorschau: Ressourcen-Karten', body, 'body{background:#fff}'))
print('ok')
