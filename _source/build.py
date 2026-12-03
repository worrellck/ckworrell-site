import re, os, json, shutil, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, 'artifact.html')
OUT = os.path.dirname(HERE)
DOMAIN = 'https://www.ckworrell.com'
s = open(SRC).read()
css = s[s.index('<style>')+7:s.index('</style>')]
header = s[s.index('<header class="site-header">'):s.index('</header>')+len('</header>')]
def main_of(k):
    a = s.index('<main class="view')
    a = s.index('id="view-%s"' % k)
    a = s.rindex('<main', 0, a)
    return s[a:s.index('</main>', a)+len('</main>')]
mains = {k: main_of(k) for k in ('home', 'about', 'sprinklr', 'integrate', 'project')}
footer = s[s.index('<template id="footer-tpl">')+len('<template id="footer-tpl">'):s.index('</template>')]

os.makedirs(OUT+'/assets', exist_ok=True)
css = css.replace('  .view{display:none}\n', '').replace('  .view.active{display:block;animation:viewIn .5s var(--ease)}\n', '  .view{display:block;animation:viewIn .5s var(--ease)}\n')
css = css.strip() + '\n  .sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0,0,0,0);white-space:nowrap;border:0}\n'
open(OUT+'/assets/site.css', 'w').write(css)

js = r'''(function(){
  // Rotating word (3s per word, 0.5s colour ease)
  var words = [['Maker.','#000000'],['Hiker.','#03b8e6'],['Price is Right Winner.','#6cdb8b'],['Builder.','#e25f37'],['Girl Dad.','#ff11b8'],['Photographer.','#606060']];
  var rot = document.getElementById('rotator');
  if (rot){ var wi = 0; setInterval(function(){ wi = (wi + 1) % words.length; rot.textContent = words[wi][0]; rot.style.color = words[wi][1]; }, 3000); }

  // Card hover states
  document.querySelectorAll('.hoverable').forEach(function(card){
    card.addEventListener('mouseenter', function(){ card.classList.add('is-hover'); });
    card.addEventListener('mouseleave', function(){ card.classList.remove('is-hover'); });
    card.addEventListener('focusin', function(){ card.classList.add('is-hover'); });
    card.addEventListener('focusout', function(){ card.classList.remove('is-hover'); });
  });

  // Scale card art when the column is narrower than 545px
  document.querySelectorAll('.feature .media:not(.plain)').forEach(function(m){
    var stage = document.createElement('div'); stage.className = 'stage';
    while (m.firstChild) stage.appendChild(m.firstChild);
    m.appendChild(stage);
  });
  function fitMedia(){
    document.querySelectorAll('.feature .media:not(.plain)').forEach(function(m){
      if (m.clientWidth) m.style.setProperty('--s', Math.min(1, m.clientWidth / 545));
    });
  }
  window.addEventListener('resize', fitMedia); fitMedia();

  // Scroll reveal
  var els = document.querySelectorAll('.reveal');
  if ('IntersectionObserver' in window){
    var io = new IntersectionObserver(function(es){ es.forEach(function(e){ if (e.isIntersecting){ e.target.classList.add('in'); io.unobserve(e.target); } }); }, {threshold: .12, rootMargin: '0px 0px -40px 0px'});
    els.forEach(function(el){ io.observe(el); });
  } else els.forEach(function(el){ el.classList.add('in'); });

  // /#work scrolls to Selected Work
  if (location.hash === '#work'){ var t = document.getElementById('work'); if (t) setTimeout(function(){ t.scrollIntoView({behavior:'smooth'}); }, 300); }
})();
'''
open(OUT+'/assets/site.js', 'w').write(js)

def fix_links(h):
    for a, b in [('#home', '/'), ('#about', '/about/'), ('#project', '/project/'), ('#sprinklr', '/sprinklr/'), ('#integrate', '/integrate/'), ('#work', '/#work')]:
        h = h.replace('href="%s"' % a, 'href="%s"' % b).replace(' data-href="%s"' % a, '')
    return h.replace('src="assets/', 'src="/assets/')

PERSON = {"@context": "https://schema.org", "@graph": [
    {"@type": "Person", "@id": DOMAIN+"/#person", "name": "C.K. Worrell", "alternateName": ["CK Worrell", "C. K. Worrell"],
     "url": DOMAIN+"/", "image": DOMAIN+"/assets/avatar.png", "jobTitle": "Design Leader",
     "description": "Design leader and product design strategist with 8+ years leading international remote design teams.",
     "sameAs": ["https://www.linkedin.com/in/c-k-worrell-9464244/"],
     "knowsAbout": ["Product Design", "Design Leadership", "User Experience", "Interaction Design", "Design Systems", "Design Research"]},
    {"@type": "WebSite", "@id": DOMAIN+"/#website", "url": DOMAIN+"/", "name": "C.K. Worrell", "publisher": {"@id": DOMAIN+"/#person"}}]}

pages = {
    'home': ('/', 'C.K. Worrell | Design Leader, Strategist & Product Design Portfolio',
             'C.K. Worrell is a design leader who has spent 8+ years leading international remote product design teams. Selected work for Phreesia, Olo, Oportun and Sprinklr.'),
    'about': ('/about/', 'About C.K. Worrell | Design Leader',
              'About C.K. Worrell: product design leader experienced across large tech companies, agencies and venture-backed start-ups. What I do, my tools, and a few things about me.'),
    'sprinklr': ('/sprinklr/', 'Next Generation Command Center | Sprinklr Case Study by C.K. Worrell',
                 'How C.K. Worrell and team reimagined the Sprinklr command center after the Postano acquisition, from paper prototypes to displays for brands like McDonald’s, Under Armour, Dell and DirecTV.'),
    'integrate': ('/integrate/', 'From an RFP Idea to a Platform Strategy | Integrate Case Study by C.K. Worrell',
                  'How C.K. Worrell led design on a 0→1 platform at Integrate that moved enterprise media buying out of email and Excel, from discovery reset to Release 1 in six months.'),
    'project': ('/project/', 'Phreesia Case Study (Under NDA) | C.K. Worrell',
                'Reimagining after-hours patient engagement with AI at Phreesia. This case study by C.K. Worrell is under NDA; contact C.K. for a copy.'),
}

def esc(t): return t.replace('&', '&amp;').replace('"', '&quot;')

def head(key, robots='index, follow', title=None):
    path, t, desc = pages[key]
    title = title or t
    url = DOMAIN + path
    ld = '\n<script type="application/ld+json">' + json.dumps(PERSON, ensure_ascii=False) + '</script>' if key == 'home' and robots.startswith('index') else ''
    return f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="author" content="C.K. Worrell">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="{'profile' if key in ('home', 'about') else 'article'}">
<meta property="og:site_name" content="C.K. Worrell">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{DOMAIN}/assets/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="I’m C.K. Design Leader, Strategist, Thinker.">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{esc(title)}">
<meta name="twitter:description" content="{esc(desc)}">
<meta name="twitter:image" content="{DOMAIN}/assets/og-image.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;900&family=Instrument+Sans:ital,wght@0,400;0,500;1,400&family=Instrument+Serif&display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/site.css">{ld}
</head>
<body>
'''

for key in pages:
    m = mains[key].replace('<!--FOOTER-->', footer.strip())
    if key == 'home':
        m = m.replace('<h2 class="selected reveal">', '<h2 class="selected reveal" id="work">')
        m = m.replace('<h1>I’m C.K.<br>', '<h1><span class="sr-only">C.K. Worrell: </span>I’m C.K.<br>')
    hdr = header
    if key == 'about':
        hdr = hdr.replace('data-route="about">', 'data-route="about" aria-current="page">')
    body = fix_links(hdr) + '\n\n' + fix_links(m) + '\n\n<script src="/assets/site.js" defer></script>\n</body>\n</html>\n'
    d = OUT if key == 'home' else OUT + '/' + key
    os.makedirs(d, exist_ok=True)
    open(d + '/index.html', 'w').write(head(key) + body)

open(OUT+'/404.html', 'w').write(head('home', robots='noindex', title='Page not found | C.K. Worrell') + fix_links(header) + '''

<main class="view" style="padding:120px 64px;min-height:60vh">
  <h1 style="font-weight:900;font-size:64px;line-height:1.1">Page not found</h1>
  <p style="margin-top:24px;font-size:20px"><a href="/" style="text-decoration:underline">Back to C.K. Worrell’s portfolio →</a></p>
</main>
</body>
</html>
''')

open(OUT+'/CNAME', 'w').write('www.ckworrell.com\n')
open(OUT+'/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
urls = ''.join(f'  <url><loc>{DOMAIN}{p}</loc><lastmod>{datetime.date.today().isoformat()}</lastmod><priority>{"1.0" if p == "/" else "0.8"}</priority></url>\n' for p, _, _ in pages.values())
open(OUT+'/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
print('done')
