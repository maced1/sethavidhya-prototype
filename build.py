"""Builds the static pages: python3 build.py. Edit src/*.html for content, this file for the shared header and footer."""
import pathlib,re
R=pathlib.Path(__file__).parent
SITE='https://sethavidhya.com'
LINE='https://line.me/R/ti/p/%40Sethavidhya'
NAV=[('about','About'),('academics','Academics'),('beyond','Beyond the classroom'),('admissions','Admissions')]
def icon(d):return f'<svg class="i" viewBox="0 0 24 24" aria-hidden="true">{d}</svg>'
ICONS={
'ask':'<circle cx="12" cy="12" r="9"/><path d="M9.5 9.5a2.5 2.5 0 1 1 3.6 2.2c-.8.4-1.1 1-1.1 1.8M12 16.8v.1"/>',
'door':'<path d="M5 21V11a7 7 0 0 1 14 0v10M3 21h18M12 4v17M9.5 13.5v1M14.5 13.5v1"/>',
'chat':'<path d="M4 5h16v11H11l-5 4v-4H4z"/><path d="M8 9h8M8 12h5"/>',
'talk':'<path d="M3 4h11v8H8l-3 3v-3H3zM17 8h4v8h-2v3l-3-3h-5v-1"/>',
'globe':'<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3 3 3 15 0 18M12 3c-3 3-3 15 0 18"/>',
'small':'<circle cx="12" cy="7" r="3"/><circle cx="5" cy="10" r="2"/><circle cx="19" cy="10" r="2"/><path d="M6.5 20v-2a5.500 5.500 0 0 1 11 0v2M2 18v-1a3 3 0 0 1 3-3M22 18v-1a3 3 0 0 0-3-3"/>',
'award':'<circle cx="12" cy="9" r="6"/><path d="m8.500 14-1.500 7 5-3 5 3-1.500-7M12 6.500v5M9.500 9h5"/>',
'ball':'<path d="M9 18V5l11-2v13"/><circle cx="6.500" cy="18" r="2.500"/><circle cx="17.500" cy="16" r="2.500"/><path d="M9 9l11-2"/>'}
def page(name,title,desc,body):
  nav=''.join(f'<li><a href="{k}.html"{" aria-current=page" if k==name else ""}>{v}</a></li>' for k,v in NAV)
  body=re.sub(r'\{\{i:(\w+)\}\}',lambda m:icon(ICONS[m[1]]),body)
  hero,_,rest=body.partition('<!--main-->')
  return f'''<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<meta name="robots" content="noindex">
<meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:image" content="assets/img/og.jpg">
<link rel="icon" href="assets/img/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Karla:wght@400;700&family=Sorts+Mill+Goudy&display=swap">
<link rel="stylesheet" href="assets/style.css"></head><body>
<a class="skip" href="#main">Skip to content</a>
<div class="note">Design prototype. The school’s official site is <a href="{SITE}">sethavidhya.com</a></div>
<header class="site"><a class="brand" href="index.html"><img src="assets/img/crest-white.png" alt="" width="600" height="374">Sethavidhya School</a>
<button class="burger" aria-label="Menu" aria-expanded="false"><i></i><i></i><i></i></button>
<nav class="navs" aria-label="Main"><ul class="util"><li><a href="news.html">News and term dates</a></li><li><a href="admissions.html#contact">Contact</a></li><li><a href="{LINE}">LINE</a></li><li><a href="{SITE}/th/%e0%b8%ab%e0%b8%99%e0%b9%89%e0%b8%b2%e0%b9%81%e0%b8%a3%e0%b8%81/" lang="th">ไทย</a></li></ul>
<ul class="main">{nav}<li><a class="btn" href="admissions.html#visit">Book a visit</a></li></ul></nav></header>
{hero}<main id="main">{rest}</main>
<div class="float"><a href="admissions.html#contact">{icon(ICONS['ask'])}<span>Enquire</span></a><a href="admissions.html#visit">{icon(ICONS['door'])}<span>Visit</span></a><a href="{LINE}">{icon(ICONS['chat'])}<span>LINE</span></a></div>
<footer><div class="wrap"><div class="fgrid"><div><img src="assets/img/crest-white.png" alt="" width="600" height="374"><h3>Sethavidhya School</h3><p>39/1999 Hua Hin 102 Road, Nong Kae,<br>Hua Hin, Prachuap Khiri Khan 77110</p></div>
<div><h3>School</h3><ul><li><a href="about.html">About</a></li><li><a href="academics.html">Academics</a></li><li><a href="beyond.html">Beyond the classroom</a></li><li><a href="news.html">News and term dates</a></li></ul></div>
<div><h3>Joining</h3><ul><li><a href="admissions.html">Admissions</a></li><li><a href="admissions.html#visit">Book a visit</a></li><li><a href="about.html#questions">Questions parents ask</a></li></ul></div>
<div><h3>Talk to us</h3><ul><li><a href="tel:+66889593939">(+66) 88-959-3939</a></li><li><a href="mailto:admin@sethavidhya.com">admin@sethavidhya.com</a></li><li><a href="https://www.facebook.com/SethavidhyaSchoolhuahin">Facebook</a></li><li><a href="https://www.instagram.com/sethavidhyaschool/">Instagram</a></li></ul></div></div>
<p class="fine">Design prototype for review. Text and photos come from the school’s current website, <a href="{SITE}">sethavidhya.com</a>.</p></div></footer>
<script src="assets/site.js"></script></body></html>'''
SWEEP='<svg class="sweep" viewBox="0 0 1440 400" preserveAspectRatio="none" aria-hidden="true"><path d="M0 60C260 250 560 380 1440 388V400H0Z"/></svg>'
for f in sorted((R/'src').glob('*.html')):
  t,d,b=f.read_text().split('\n',2)
  b=re.sub(r'<hero img="(.*?)" alt="(.*?)" title="(.*?)">(.*?)</hero>',lambda m:f'<div class="hero inner"><div class="frame"><img src="assets/img/{m[1]}.webp" alt="{m[2]}">{SWEEP}<div class="say"><h1>{m[3]}</h1><p>{m[4]}</p></div></div></div><!--main-->',b,flags=re.S).replace('<sweep>',SWEEP)
  (R/f.name).write_text(page(f.stem,t,d,b));print(f.name)
