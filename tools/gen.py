import hashlib, os, shutil, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from figs import LATENCY, SDR, FIRE, FIRE_LEGEND, VR

EMAIL = 'jackdrcvermaak@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/jack-vermaak/'
GITHUB = 'https://github.com/JackVermaak'
EIGHTA = 'https://www.8a.nu/user/jack-vermaak/bouldering'
EXT = 'target="_blank" rel="noopener"'
# Fonts are self-hosted in site/fonts and declared at the top of styles.css. The two used above the fold are preloaded.
FONTS = ('<link rel="preload" href="/fonts/plex-sans-400.woff2" as="font" type="font/woff2" crossorigin>'
         '<link rel="preload" href="/fonts/source-serif-4.woff2" as="font" type="font/woff2" crossorigin>')
REPOS = {'Pico MixPad': 'https://github.com/JackVermaak/pico-mixpad',
         'Pico Latency Tester': 'https://github.com/JackVermaak/pico-latency-tester',
         'O-Grader': 'https://github.com/JackVermaak/ograder',
         'Friction Forecast': 'https://github.com/JackVermaak/friction-forecast',
         'Forest fire spread simulation': 'https://github.com/JackVermaak/ForestFireSpreadSim',
         'Morning phone lock': 'https://github.com/JackVermaak/morning-lock',
         'Battleships': 'https://github.com/JackVermaak/Battleships',
         'Virtual reality card game': 'https://github.com/JackVermaak/MagicMayhem'}

def url(path):
    """Root-absolute, extension-free URLs (Cloudflare Pages serves about.html at /about), so links never redirect
    and assets load the same from every page."""
    if path.startswith('/'):
        return path
    if path.startswith('http') or path.endswith('.pdf'):
        return path if path.startswith('http') else '/' + path
    path = path[:-5] if path.endswith('.html') else path
    return '/' if path == 'index' else '/' + path

def version(name):
    """Short content hash, so browsers can cache styles.css and site.js for a year and still get every change."""
    return hashlib.sha1(open(os.path.join(HERE, '..', 'site', name), 'rb').read()).hexdigest()[:8]
THEME_BOOT = "<script>try{var t=localStorage.getItem('theme');if(t==='dark'||t==='light')document.documentElement.setAttribute('data-theme',t)}catch(e){}</script>"

SUN = '<svg class="sun" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><circle cx="12" cy="12" r="4.2"/><path d="M12 2.5v2.2M12 19.3v2.2M4.6 4.6l1.6 1.6M17.8 17.8l1.6 1.6M2.5 12h2.2M19.3 12h2.2M4.6 19.4l1.6-1.6M17.8 6.2l1.6-1.6"/></svg>'
MOON = '<svg class="moon" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round" aria-hidden="true"><path d="M20 14.5A8 8 0 0 1 9.5 4a8 8 0 1 0 10.5 10.5z"/></svg>'
BARS = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>'

BASE = 'https://jackvermaak.com'
# Link-preview card for LinkedIn, WhatsApp and the like. Rendered from tools/og.html, see the README.
OG_IMAGE = BASE + '/og.png'

def head(title, desc, root, path=None):
    """<head> contents. `path` is the page's file (e.g. 'projects/mixpad.html'); None for pages
    that should not be indexed, such as the 404 page."""
    if path is None:
        meta = '<meta name="robots" content="noindex">\n'
    else:
        canon = BASE + url(path)
        meta = (f'<link rel="canonical" href="{canon}">\n'
                f'<meta property="og:url" content="{canon}">\n')
    return f'''<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title}</title>
<meta name="description" content="{desc}">
{meta}<meta property="og:type" content="website">
<meta property="og:site_name" content="Jack Vermaak">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="{OG_IMAGE}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Jack Vermaak: engineering student, software, hardware and electronics">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
{THEME_BOOT}
<link rel="stylesheet" href="/styles.css?v={version('styles.css')}">
{FONTS}
<script src="/site.js?v={version('site.js')}" defer></script>'''

def header(root, cur):
    def a(name, href):
        cu = ' aria-current="page"' if name == cur else ''
        return f'<a href="{url(href)}"{cu}>{name}</a>'
    nav = a('Home', 'index.html') + a('Projects', 'projects.html') + a('About', 'about.html') + a('Contact', 'contact.html') + f'<a href="/Jack_Vermaak_CV.pdf" {EXT}>CV &#8599;</a>'
    return (f'<header class="site-header"><div class="wrap"><a class="wordmark" href="/">Jack Vermaak</a>'
            f'<div class="header-right"><nav class="site-nav" aria-label="Main">{nav}</nav>'
            f'<button class="icon-btn theme-toggle" type="button" aria-label="Switch theme">{SUN}{MOON}</button>'
            f'<button class="icon-btn menu-toggle" type="button" aria-label="Open menu" aria-expanded="false">{BARS}</button></div></div></header>')

def footer(root):
    return (f'<footer class="site-footer"><div class="wrap"><span>&copy; <span id="year">2026</span> Jack Vermaak &middot; NRW, Germany</span>'
            f'<nav aria-label="Elsewhere"><a class="ig" href="{INSTAGRAM}" {EXT} aria-label="Instagram, @jack_vermaak">{CAMERA}<span>@jack_vermaak</span></a><a href="{LINKEDIN}" {EXT}>LinkedIn &#8599;</a><a href="{GITHUB}" {EXT}>GitHub &#8599;</a><a href="{EIGHTA}" {EXT} aria-label="8a.nu, my bouldering logbook">8a.nu &#8599;</a><a href="/Jack_Vermaak_CV.pdf" {EXT}>CV &#8599;</a></nav>'
            f'</div></footer>')

def page(path, title, desc, cur, main, indexed=True):
    root = '/'  # root-absolute links; see url()
    return dict(path=path, indexed=indexed, headhtml=head(title, desc, root, path if indexed else None),
                body=header(root, cur) + '\n<main>\n' + main(root) + '\n</main>\n' + footer(root))

INSTAGRAM = 'https://www.instagram.com/jack_vermaak/'
CAMERA = '<span class="ico ig-ico" aria-hidden="true"></span>'
IG_POSTS = ['https://www.instagram.com/p/De9qyoEiBQq/', 'https://www.instagram.com/p/Deb5K3tDCui/', 'https://www.instagram.com/p/DeMMiuXERHr/']
NATHAN = 'https://www.instagram.com/nathanphillipsclimbing/'

# slug/link, year, kind, title, one-liner, stack
PROJECTS = [
 ('projects/mixpad.html', '2026', 'Personal', 'Pico MixPad',
  'A USB controller that sets Windows volume per application, with its own firmware, desktop app and case.',
  'RP2350 &middot; CircuitPython &middot; Rust'),
 ('projects/latency-tester.html', '2026', 'Personal', 'Pico Latency Tester',
  'A device that measures the delay between a mouse click and the screen changing.',
  'RP2350 &middot; C++ &middot; TinyUSB'),
 ('projects/hydrogen-excavator.html', '2025/26', 'University', 'Hydrogen-powered excavator',
  'Battery system and control platform for an excavator converted to run from a hydrogen fuel cell.',
  '48 V LiFePO4 &middot; Raspberry Pi &middot; CAN'),
 ('projects/sdr-receiver.html', '2025/26', 'University', 'Software-defined radio receiver',
  'A MATLAB receiver that decodes corrupted radio recordings back into text.',
  'MATLAB &middot; 4-PAM &middot; DSP'),
 ('projects/fire-simulation.html', '2025', 'University', 'Forest fire spread simulation',
  'A Python wildfire model with wind, firebreaks and a Monte Carlo forecast.',
  'Python &middot; NumPy &middot; Matplotlib'),
 ('projects/vr-card-game.html', '2024', 'University', 'Virtual reality card game',
  'A VR card duel in Unity where you pick up and play cards against a computer opponent.',
  'Unity &middot; C# &middot; Oculus XR'),
 ('projects/battleships.html', '2024', 'University', 'Battleships',
  'Multiplayer Battleships over TCP, played in the terminal, rebuilt since the course with computer players and tests.',
  'Python &middot; asyncio &middot; TCP'),
 ('projects/graveshift.html', '2026', 'Personal', 'Graveshift',
  'An agent pipeline that plans, writes, tests and reviews code overnight on my own PC, using only local AI models.',
  'llama.cpp &middot; Qwen &middot; gpt-oss &middot; Bash'),
 ('/ograder/', '2026', 'Personal', 'O-Grader',
  'Shows Adam Ondra\'s ascents on his O-grade scale, using scraped ascent data, with an estimator for any grade.',
  'Cloudflare Workers &middot; scraped data'),
 ('/frictionforecast/', '2026', 'Personal', 'Friction Forecast',
  'A 7-day bouldering conditions forecast for 15 areas in seven countries: good, okay, bad or wet, with the best session window each day.',
  'JavaScript &middot; Open-Meteo'),
 ('https://synapse.nrw', 'Ongoing', 'Work', 'synapse.nrw',
  'The website for the Synapse student space at my university. I built it and maintain it.',
  'TYPO3 v13 &middot; PHP &middot; Git'),
]

DISPLAY = ['Graveshift', 'synapse.nrw', 'Friction Forecast', 'O-Grader', 'Pico MixPad', 'Pico Latency Tester', 'Hydrogen-powered excavator',
           'Software-defined radio receiver', 'Forest fire spread simulation', 'Battleships', 'Virtual reality card game']
SORTED = sorted(PROJECTS, key=lambda p: DISPLAY.index(p[3]))
FEATURED = [p for p in PROJECTS if p[3] in ('Pico MixPad', 'Pico Latency Tester', 'Hydrogen-powered excavator')]

def card(root, p):
    link, year, kind, title, short, stack = p
    ext = link.startswith('http')
    live = ext or link.startswith('/')
    attrs = f' {EXT}' if live else ''
    go = (f'Visit {link.split("//")[1]} &#8599;' if ext else f'Open the {title} &#8599;') if live else 'Read the write-up &rarr;'
    code = f'<a class="card-code" href="{REPOS[title]}" {EXT} aria-label="{title} code on GitHub">GitHub &#8599;</a>' if title in REPOS else ''
    return (f'<li class="card" data-kind="{kind.lower()}"><a class="card-main" href="{url(link)}"{attrs}>'
            f'<span class="card-top"><span class="label">{kind}</span><span class="label">{year}</span></span>'
            f'<h3>{title}</h3><p>{short}</p><span class="stack">{stack}</span><span class="go">{go}</span></a>{code}</li>')

BENCH = [
 ('In progress and planned', [
   ('Steam balance finder', 'In progress', 'A site that finds CS2 skins on third-party markets that sell for more on the Steam market, after Steam\'s 15% fee.'),
   ('Homelab', 'In progress', 'An old PC turned Linux server for self-hosting, Docker and network services.'),
   ('Finger strength trainer', 'Planned', 'A training app for finger-strength tests. It starts with my WH-C06 crane scale over Bluetooth, then moves to a cheap crane scale rebuilt with a Raspberry Pi Pico 2 W and a fast load-cell amplifier. It runs my own protocols (max hangs, one-arm lifts, repeaters and critical force), detects reps automatically and tracks progress over time. The Pico version reads force more than 80 times a second, fast enough to measure rate of force development, a feature commercial alternatives charge over &euro;100 for.'),
   ('Pico MixPad v2', 'Planned', 'A custom circuit board with hot-swap key sockets in place of the hand wiring.'),
   ('CS2 second-screen companion', 'Planned', 'A second-screen site for CS2 that automatically shows the key smoke lineups and minimap callouts for your current map and side.'),
 ]),
 ('Parked', [
   ('Morning phone lock', 'On hold', 'An app that gives you 20 minutes of phone time in the morning, then locks the phone to a few apps until you finish set tasks. It is complete but not currently in use.'),
   ('Home NAS', 'On hold', 'Network storage for the homelab, on hold while storage prices remain high.'),
   ('Pocket reference assistant', 'On hold', 'A pocket-sized offline device that answers short spoken questions from open knowledge bases.'),
   ('Boulder Bounty', 'Shelved', f'A site where climbers put bounties on boulder projects they want to see sent. The idea came from <a href="{NATHAN}" {EXT}>Nathan Phillips</a>, a pro climber from the UK.'),
   ('SkinVault', 'Shelved', 'A CS2-skin-backed token and website, built with a friend. Shelved after a CS2 update in October 2025 caused the skin market to collapse.'),
 ]),
]

def bench():
    out = []
    for title, items in BENCH:
        lis = ''.join(f'<li><div class="bench-row"><strong>{n}</strong><span class="label">{s}</span></div><p>{d}'
                      + (f' <a href="{REPOS[n]}" {EXT}>Code on GitHub &#8599;</a>' if n in REPOS else '') + '</p></li>' for n, s, d in items)
        out.append(f'<div class="bench-card"><h3>{title}</h3><ul>{lis}</ul></div>')
    return '<div class="bench">' + ''.join(out) + '</div>'

EXPERIENCE = [
 ('Apr 2026 &ndash; now', 'Student Assistant, TransRegINT', 'Hochschule Rhein-Waal &middot; Kamp-Lintfort',
  'Python tools for a regional energy project, one using the Google Places API, that found more than 500 companies in the region and collected their public contact details. Also compiled German energy prices from 2016 to 2026 and built an internal site for comparing them; the data was used in the project\'s talks and presentations.'),
 ('Sep 2025 &ndash; now', 'Web Developer, Synapse student space', 'Hochschule Rhein-Waal &middot; Kamp-Lintfort',
  f'Built and maintain <a href="https://synapse.nrw" {EXT}>synapse.nrw</a> on TYPO3 v13 as its only developer: the site students use to find Synapse\'s tutoring, IT support and events, with a daily schedule, monthly calendar, event archive, FAQ and contact form. Wrote a TYPO3 extension that applies the designer\'s brand guide across the site. Updates go out over SSH with Composer and Git.'),
 ('Oct &ndash; Dec 2024', 'Reverse Logistics Associate', 'Amazon fulfilment centre, via GI Group &middot; Germany',
  'Processed customer returns in Amazon\'s internal systems. Offered a nine-month extension at the end of the three-month placement.'),
 ('Feb 2020 &ndash; Aug 2022', 'Functional Analyst / ERP Consultant', 'Virtual Resource &middot; Cape Town',
  'Implemented and supported Workday HR and finance for three multinational clients. Gathered requirements with client teams, wrote functional documentation, wrote and ran test cases for rollouts and releases, and fixed data integration and reporting issues.'),
]

def timeline(with_text):
    out = []
    for when, role, where, what in EXPERIENCE:
        w = f'<p class="what">{what}</p>' if with_text else ''
        out.append(f'<li><span class="when">{when}</span><div><h3>{role}</h3><p class="where">{where}</p>{w}</div></li>')
    return '<ol class="timeline">' + ''.join(out) + '</ol>'

def copyline(id_):
    return f'<span class="copyline"><span class="addr" id="{id_}">{EMAIL}</span><button type="button" data-copy="{id_}">Copy</button></span>'

def home(root):
    cards = ''.join(card(root, p) for p in FEATURED)
    tiles = ''.join(f'<li><a href="{u}" {EXT} aria-label="Instagram post {i + 1} by @jack_vermaak"><span class="ph label">Post {i + 1}</span><img src="/photos/ig-{i + 1}.jpg" alt="" width="720" height="720" loading="lazy" decoding="async" onerror="this.remove()"></a></li>' for i, u in enumerate(IG_POSTS))
    return f'''<section class="wrap hero hero-solo">
<div>
<p class="label">Infotronic Systems Engineering student</p>
<h1>Jack Vermaak</h1>
<p class="intro">I am studying engineering at Hochschule Rhein-Waal in Germany. My main interests are software, hardware and electronics, particularly where the three meet. Outside of my studies, I am an avid boulderer and have been climbing for over 12 years.</p>
<div class="actions"><a class="btn primary" href="/projects">See my projects</a><a class="btn" href="/Jack_Vermaak_CV.pdf" {EXT}>Read my CV &#8599;</a></div>
</div>
</section>
<section class="wrap section">
<div class="section-head"><h2>Featured projects</h2><a class="more" href="/projects">All {len(PROJECTS)} projects &rarr;</a></div>
<ul class="cards three">{cards}</ul>
</section>
<section class="wrap section">
<div class="section-head"><h2>Recent posts</h2><a class="more ig" href="{INSTAGRAM}" {EXT}>{CAMERA}<span>@jack_vermaak</span></a></div>
<ul class="photos">{tiles}</ul>
</section>
<section class="wrap section contact-band">
<div><h2>Get in touch</h2><p>Email is the quickest way to reach me.</p></div>
{copyline('email-home')}
</section>'''

def projects(root):
    rows = ''.join(card(root, p) for p in SORTED)
    kinds = ['Personal', 'University', 'Work']
    chips = f'<button class="chip" type="button" data-filter="all" aria-pressed="true">All<span class="n">{len(PROJECTS)}</span></button>' + ''.join(
        f'<button class="chip" type="button" data-filter="{k.lower()}" aria-pressed="false">{k}<span class="n">{sum(1 for p in PROJECTS if p[2] == k)}</span></button>' for k in kinds)
    return f'''<section class="wrap page-intro"><p class="crumbs">Projects</p><h1>My projects</h1>
<p class="lede">Personal, university and work projects across embedded systems, electronics, signal processing and the web.</p></section>
<section class="wrap" style="padding-block: 0 56px">
<div class="filters" role="group" aria-label="Filter projects">{chips}</div>
<ul class="cards">{rows}</ul>
</section>
<section class="wrap section" style="padding-bottom: 72px">
<div class="section-head"><h2>On the bench</h2></div>
{bench()}
</section>'''

def about(root):
    glance = [
        ('Based in', 'NRW, Germany'),
        ('From', 'South Africa'),
        ('Studying', 'B.Sc. Infotronic Systems Engineering, Hochschule Rhein-Waal'),
        ('Looking for', 'A 20-week embedded or software internship from March 2027, in Cape Town or remote'),
        ('Climbing', f'12+ years, up to V11 (8A). Logbook on <a href="{EIGHTA}" {EXT}>8a.nu &#8599;</a>'),
        ('Links', f'<a href="/Jack_Vermaak_CV.pdf" {EXT}>CV &#8599;</a> &middot; <a href="{GITHUB}" {EXT}>GitHub &#8599;</a> &middot; <a href="{LINKEDIN}" {EXT}>LinkedIn &#8599;</a>'),
    ]
    rows = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in glance)
    return f'''<section class="wrap article about-article">
<div class="about-main"><div class="page-intro"><p class="crumbs">About</p><h1>About me</h1>
<p class="lede">Engineering student, former ERP consultant and long-time boulderer.</p></div>
<div class="prose">
<p>I am Jack Vermaak, an Infotronic Systems Engineering student at Hochschule Rhein-Waal in Germany. The degree combines electronics, computer engineering and software.</p>
<p>My main interest is where hardware and software meet: what runs on a microcontroller, what runs on a computer, and how the two communicate. Recent projects include a USB audio controller, a click-to-screen latency tester, a software radio receiver and the electrical system for a hydrogen-powered excavator. On the software side, I have built a 7-day bouldering conditions forecast and a site that shows Adam Ondra's ascents on his own grading scale. Most recently, I have been building Graveshift: a pipeline in which local AI models plan, write, test and review code on my PC while I sleep.</p>
<p>I grew up in South Africa and spent two and a half years in Cape Town as a Workday ERP consultant before moving to Germany to study. That work taught me to gather requirements from clients, document processes, test changes carefully and resolve data problems.</p>
<p>Outside of study and work, I have been bouldering for over 12 years, with several outdoor problems up to V11 (8A). My ascents are logged on <a href="{EIGHTA}" {EXT}>8a.nu &#8599;</a>.</p>
</div></div>
<aside class="spec" aria-label="About me at a glance">{img('about-portrait.jpg', 'Jack at night in Rocklands, in the Cederberg, lit by a headlamp on his cap and a second lamp clipped to his shirt', 720, 900, lazy=False)}<div class="spec-head"><span class="label">At a glance</span></div><dl>{rows}</dl></aside>
</section>
<section class="wrap section" id="experience">
<div class="section-head"><h2>Experience</h2><a class="more" href="/Jack_Vermaak_CV.pdf" {EXT}>Full CV &#8599;</a></div>
{timeline(True)}
</section>
<section class="wrap section">
<div class="section-head"><h2>Education</h2></div>
<ol class="timeline"><li><span class="when">Sep 2022 &ndash; present</span><div><h3>B.Sc. Infotronic Systems Engineering</h3><p class="where">Hochschule Rhein-Waal &middot; Kamp-Lintfort &middot; Taught in English</p>
<p class="what">Strongest modules: Machine Learning (top grade in the class), Communication Systems (2nd of 18), Physics (5th of 35), Computer Networks (5th of 38), Higher Mathematics 2 (8th of 57) and Computer Science (10th of 64).</p></div></li></ol>
</section>
<section class="wrap section" style="padding-bottom: 72px">
<div class="section-head"><h2>Tools I use</h2></div>
<dl class="skills">
<div><dt>Languages</dt><dd>Python, C++, Rust, JavaScript, C#, Java, PHP, HTML/CSS</dd></div>
<div><dt>Embedded</dt><dd>Raspberry Pi Pico 2 (RP2350), Arduino, Raspberry Pi, CircuitPython, TinyUSB, USB HID, I2C, CAN bus</dd></div>
<div><dt>Web and servers</dt><dd>TYPO3, Composer, Cloudflare Workers and Pages, Linux, SSH, networking (TCP/IP, DNS, HTTP)</dd></div>
<div><dt>Tools</dt><dd>Git, GitHub Actions, pytest, NUnit, NumPy, MATLAB, Simulink, OpenSCAD, Claude Code, Workday, Excel</dd></div>
<div><dt>Spoken</dt><dd>English (native), German (B2 reading, A2 speaking)</dd></div>
</dl>
</section>'''

def contact(root):
    return f'''<section class="wrap page-intro"><p class="crumbs">Contact</p><h1>Get in touch</h1>
<p class="lede">Please email me about projects, internships or anything on this site. I usually reply within two working days.</p></section>
<section class="wrap" style="padding-block: 0 80px">
<div class="contact-list">
<div><span class="label">Email</span>{copyline('email')}</div>
<div><span class="label">Instagram</span><a class="ig" href="{INSTAGRAM}" {EXT}>{CAMERA}<span>@jack_vermaak &#8599;</span></a></div>
<div><span class="label">LinkedIn</span><a href="{LINKEDIN}" {EXT}>linkedin.com/in/jack-vermaak &#8599;</a></div>
<div><span class="label">GitHub</span><a href="{GITHUB}" {EXT}>github.com/JackVermaak &#8599;</a></div>
<div><span class="label">CV</span><a href="/Jack_Vermaak_CV.pdf" {EXT}>View the PDF &#8599;</a></div>
<div><span class="label">Location</span><span>NRW, Germany</span></div>
</div>
</section>'''

ORDER = [(p[0], p[3]) for p in PROJECTS if not p[0].startswith('http')]

def proj(root, i, lede, facts, body, links=()):
    link, year, kind, title, short, stack = PROJECTS[i]
    f = ''.join(f'<div><dt>{k}</dt><dd>{v}</dd></div>' for k, v in facts)
    lk = ''.join(f'<p><a href="{u}" {EXT}>{t} &#8599;</a></p>' for t, u in links)
    prev = ORDER[i - 1] if i > 0 else None
    nxt = ORDER[i + 1] if i < len(ORDER) - 1 else None
    pg = (f'<a class="prev" href="{url(prev[0])}"><span class="label">&larr; Previous</span><strong>{prev[1]}</strong></a>' if prev else '<span></span>') + \
         (f'<a class="next" href="{url(nxt[0])}"><span class="label">Next &rarr;</span><strong>{nxt[1]}</strong></a>' if nxt else '<span></span>')
    return f'''<section class="wrap page-intro"><p class="crumbs"><a href="/projects">Projects</a> / {kind} / {year}</p>
<h1>{title}</h1><p class="lede">{lede}</p></section>
<section class="wrap article">
<div class="prose">{body}{lk}</div>
<aside class="spec" aria-label="Project details"><div class="spec-head"><span class="label">Spec sheet</span></div><dl>{f}</dl></aside>
</section>
<nav class="wrap pager" aria-label="More projects">{pg}</nav>'''

def img(src, alt, w, h, lazy=True):
    """A photo from site/photos with its size set, so the page does not jump while it loads."""
    ld = ' loading="lazy"' if lazy else ''
    return f'<img src="/photos/{src}" alt="{alt}" width="{w}" height="{h}"{ld} decoding="async">'

def mixpad(root):
    body = f'''<figure class="photo-pair">{img('mixpad-muted.jpg', 'The finished Pico MixPad: the screen lists app volumes with a MIC MUTED banner, the red light is on, with five knobs and eight coloured keys', 664, 800, lazy=False)}<video src="/photos/mixpad-knob.mp4" poster="/photos/mixpad-knob-poster.jpg" width="720" height="720" autoplay muted loop playsinline aria-label="Turning an app knob changes that app's volume bar on the screen"></video><figcaption>The finished pad with the microphone muted, and an app knob changing Discord's volume on the screen.</figcaption></figure>
<p>I wanted a quicker way to balance game, voice chat and music than opening the Windows volume mixer, so I built a controller for it. It has a main volume knob, four knobs for individual apps, eight mechanical keys and a small screen that shows what each knob controls. Pressing any knob mutes it, and one key mutes the microphone.</p>
<h2>How it works</h2>
<p>The pad connects over USB and appears as a keyboard, a media controller and a serial port at the same time, so the main volume knob and media keys work on any computer with nothing installed. A desktop app on the PC adds per-app control through the Windows audio API and communicates with the pad over a simple text protocol I designed. It is written in Rust and ships as a single small <code>.exe</code> with no install: it sits in the notification area, and clicking its icon opens a settings page for every key, knob and the screen. It replaced my first version in Python, which is still in the repository.</p>
<p>The firmware is written in CircuitPython, and the Pico's programmable I/O reads the knobs in hardware so no steps are missed. The knobs send how far they were turned rather than a fixed position, so changing a volume in Windows never fights the hardware. Both desktop apps have unit tests that run without the pad attached (15 for the Rust app, 22 for the Python one), and every push to GitHub also builds the Windows program.</p>
<h3>Serial messages</h3>
<div class="table-scroll"><table><thead><tr><th>From</th><th>Message</th><th>Meaning</th></tr></thead><tbody>
<tr><td>PC</td><td><code>?</code></td><td>Is a pad connected?</td></tr>
<tr><td>Pad</td><td><code>HELLO MACROPAD</code></td><td>Yes, with its version</td></tr>
<tr><td>Pad</td><td><code>E ch delta</code></td><td>A knob was turned</td></tr>
<tr><td>Pad</td><td><code>P ch</code></td><td>A knob was pressed</td></tr>
<tr><td>PC</td><td><code>V ch vol muted label</code></td><td>What to show for a knob</td></tr>
<tr><td>PC</td><td><code>MIC 1|0</code></td><td>Mic state, for the light</td></tr>
</tbody></table></div>
<p>The PC repeats the full state every second. If the pad receives nothing for five seconds, it continues as a plain volume controller.</p>
<h2>Build</h2>
<p>The case is a 3D-printed plate and tray, generated from one parametric OpenSCAD file. The switches and knobs are hand-wired with jumper leads that plug onto the Pico's header pins, so nothing is soldered to the Pico itself and it can be reused on the planned circuit board.</p>
<figure class="photo-pair">{img('mixpad-plate.jpg', 'The printed top plate with eight purple MX switches, five rotary encoders, the screen and both LEDs fitted, before keycaps and knobs', 655, 800)}{img('mixpad-wiring.jpg', 'The underside of the plate: every switch and encoder wired with coloured jumper leads to the Pico in the tray', 800, 661)}<figcaption>Left: switches, encoders, screen and LEDs in the printed plate. Right: the hand wiring underneath.</figcaption></figure>
<h2>Next steps</h2>
<p>A custom circuit board with hot-swap key sockets instead of hand wiring.</p>'''
    facts = [('Year', '2026'), ('Type', 'Personal project'), ('MCU', 'Raspberry Pi Pico 2 (RP2350)'), ('Inputs', '5 rotary encoders, 8 Cherry MX keys'), ('Display', 'SSD1306 OLED'), ('Software', 'CircuitPython, Rust, Python'), ('Case', 'Parametric, OpenSCAD')]
    return proj(root, 0, 'A USB controller for setting Windows volume per application.', facts, body, [('Code on GitHub', REPOS['Pico MixPad'])])

def latency(root):
    body = f'''<figure class="photo-pair">{img('latency-running.jpg', 'The tester mid-run: its screen shows sample 22 of 100 and the last result, 20.3 ms', 800, 788, lazy=False)}{img('latency-sensor.jpg', 'The light sensor board on its three-wire lead, which goes in a black cup held against the monitor', 800, 800, lazy=False)}<figcaption>The tester during a run, and the light sensor that sits against the monitor in a black printed cup.</figcaption></figure>
<p>This device measures the time between a mouse click and the screen actually changing. That delay includes the USB connection, the operating system, the game, the graphics card and the monitor, which makes it a useful way to compare game and display settings. It also confirms that a device such as the MixPad does not add any delay.</p>
<h2>How it works</h2>
<ol>
<li>Read the screen's brightness and noise with a light sensor held against the monitor.</li>
<li>Send a click as a 1000 Hz USB mouse and start a microsecond timer.</li>
<li>Stop the timer when the brightness moves past a threshold set from the measured noise.</li>
</ol>
<figure>{LATENCY}<figcaption>One measurement: the timer starts with the click and stops when the screen's brightness crosses a threshold.</figcaption></figure>
<p>Each run takes 100 measurements with random pauses in between, so the clicks never line up with the monitor's refresh. The device shows the average and spread on its display, and a Python script can log every measurement to a CSV file.</p>
<h2>Why C++</h2>
<p>I first planned to use CircuitPython, but its source code showed that it only reports USB input every 8 milliseconds. That would have added up to 8 ms of error to every measurement, so I wrote the firmware in C++ with TinyUSB, which reports every millisecond.</p>
<h2>Results</h2>
<p>I measured the Windows desktop on a 1080p 240 Hz monitor with an RTX 5070 Ti, using a full-screen window that turns white on each click. Three identical runs at 240 Hz gave the same median to within 0.1 ms, so the tester itself is consistent.</p>
<figure><img src="/photos/latency-refresh.png" alt="Chart of click-to-photon latency at 60, 144 and 240 Hz: medians of 62.2, 28.4 and 18.3 ms" width="1600" height="510" loading="lazy" decoding="async"><figcaption>200 clicks at each refresh rate. Dots are single clicks, the line is the 5th to 95th percentile and the large dot is the median.</figcaption></figure>
<div class="table-scroll"><table><thead><tr><th>Refresh rate</th><th>Median</th><th>5th&ndash;95th percentile</th></tr></thead><tbody>
<tr><td>60 Hz</td><td><strong>62.2 ms</strong></td><td>54.6&ndash;70.2 ms</td></tr>
<tr><td>144 Hz</td><td><strong>28.4 ms</strong></td><td>25.2&ndash;31.7 ms</td></tr>
<tr><td>240 Hz</td><td><strong>18.3 ms</strong></td><td>16.1&ndash;21.6 ms</td></tr>
</tbody></table></div>
<p>Going from 60 Hz to 240 Hz cut the delay by 71 %. The results fit about 3.8 ms plus 3.5 refresh periods, because the Windows desktop draws in whole frames, so the refresh rate matters more than raw speed suggests. The spread at each rate is about one refresh period, which is what clicks landing at random points in the refresh cycle would give.</p>'''
    facts = [('Year', '2026'), ('Type', 'Personal project'), ('MCU', 'Raspberry Pi Pico 2 W'), ('Sensor', 'ALS-PT19 light sensor'), ('USB rate', '1000 Hz'), ('Samples', '100 per run'), ('Software', 'C++, TinyUSB, Python')]
    return proj(root, 1, 'A small device that measures the delay between a mouse click and the screen changing.', facts, body, [('Code on GitHub', REPOS['Pico Latency Tester'])])

def excavator(root):
    body = '''<figure>
<p class="chain-label">Power</p>
<ul class="chain"><li>Hydrogen tank</li><li>Fuel cell</li><li>Boost converter</li><li class="hi">48 V battery + BMS</li><li>Motor controller</li><li>Hydraulics</li></ul>
<p class="chain-label">Control</p>
<ul class="chain"><li>5 V supply</li><li class="hi">Raspberry Pi</li><li class="hi">Arduinos</li><li>CAN bus</li></ul>
<figcaption>How the excavator is powered and controlled. The highlighted parts are the ones my group worked on.</figcaption>
</figure>
<p>A university project across two campuses to take a plug-in electric excavator that had been unused for about ten years and make it run without a mains connection. A hydrogen fuel cell charges a 48 V LiFePO4 battery, and the battery drives the motor that powers the hydraulics.</p>
<p>I was one of four students in the electrical engineering group during the design phase. We chose the battery, a separate battery management system and the voltage converters, and designed the control platform: a Raspberry Pi coordinating several Arduinos that talk to the excavator's parts over CAN bus.</p>
<h2>Keeping it safe</h2>
<p>The Raspberry Pi is not designed for safety-critical work, so the shutdown logic runs on the Arduinos. If the Pi crashes or loses contact, they can still switch the system off on their own. We also chose to monitor the hydraulics rather than control them from software.</p>
<h2>Outcome</h2>
<p>The team built the excavator during a five-day Makeathon in February 2026, and it ran successfully. I also helped design the project poster and presented the project at the university.</p>'''
    facts = [('Year', '2025/26'), ('Type', 'University team project'), ('My part', 'Battery system and control design'), ('Battery', '48 V LiFePO4, 5.1 kWh'), ('Control', 'Raspberry Pi, Arduinos, CAN bus'), ('Grade', '1.3')]
    return proj(root, 2, 'Converting an old electric excavator to run on a battery charged by a hydrogen fuel cell.', facts, body)

def sdr(root):
    body = f'''<figure>{SDR}<figcaption>The signal uses four amplitude levels, so each symbol carries two bits.</figcaption></figure>
<p>A project for my Communication Systems course. We were given three recorded radio signals, each damaged in different ways, and had to write a receiver in MATLAB that turned them back into readable text. Mine decoded all three.</p>
<h2>How it works</h2>
<p>The receiver works in stages. It filters out interference, locks onto the carrier, finds the right moment to sample each symbol, corrects for distortion with an adaptive equaliser, and finds where each block of data starts. Some stages started from the course textbook's example code, which I adapted and combined with my own.</p>
<h2>A difficult bug</h2>
<p>The decoded text alternated between correct and unreadable on every other block. The stage that locks onto the carrier can lock on upside down, which flips every symbol. I fixed it by checking each block against its known header and flipping it back when needed.</p>'''
    facts = [('Year', '2025/26'), ('Type', 'University project'), ('Modulation', '4-PAM, 2 bits per symbol'), ('Built with', 'MATLAB'), ('Result', '3 of 3 recordings decoded'), ('Grade', '2.3, second of 18')]
    return proj(root, 3, 'A MATLAB receiver that decodes corrupted radio recordings back into text.', facts, body)

def fire(root):
    body = f'''<figure>{FIRE}{FIRE_LEGEND}<figcaption>A run of the same rules, drawn in your browser. The fire started near the top with the wind blowing down, and the bare strip is a firebreak.</figcaption></figure>
<p>A project for a modelling and simulation course. The forest is a 50 by 50 grid of trees and empty ground. Each step, a tree next to a fire has a chance of catching, burning trees burn out, and wind makes the fire more likely to spread in one direction.</p>
<p>You can start a fire by clicking a tree, switch wind and a firebreak on and off, and run a forecast that simulates 50 possible futures to show where the fire is most likely to reach.</p>
<h2>Improvements since the course</h2>
<p>The forecast now shows the chance of each cell burning across all runs, an optional random seed makes runs repeatable, and the default wind direction matches the controls.</p>
<p>The step function now updates the whole grid at once with NumPy array operations instead of looping over every cell in Python. That made it about 130 times faster on the 50 by 50 grid and about 360 times faster on a 200 by 200 grid, so larger forests stay interactive. The model is now separate from the Matplotlib interface and covered by seeded pytest tests, for example that a fire cannot cross a full-width firebreak without wind.</p>'''
    facts = [('Year', '2025'), ('Type', 'Individual university project'), ('Model', 'Stochastic cellular automaton'), ('Grid', '50 &times; 50 cells'), ('Forecast', '50 Monte Carlo runs'), ('Built with', 'Python, NumPy, Matplotlib, pytest'), ('Grade', '2.0')]
    return proj(root, 4, 'A Python model of how a wildfire spreads, with wind and firebreaks.', facts, body, [('Code on GitHub', REPOS['Forest fire spread simulation'])])

def vr(root):
    body = f'''<figure>{VR}<figcaption>The spell cards: each element beats one of the others and loses to the third.</figcaption></figure>
<p>A team project for the Innovative Technologies course. Four of us built Magic Mayhem, a card duel game in virtual reality, with Unity and Oculus XR. You stand at a table, physically pick up cards and play them against a computer opponent.</p>
<p>The project got a 1.3, the highest grade in the class.</p>
<h2>Improvements since the course</h2>
<p>The game logic was one large script that also spawned cards, played sounds and updated the score. The rules (elements, the deck, rounds and scoring) are now a separate C# library with no Unity code, covered by 15 NUnit tests. The tests run in Unity and also on GitHub Actions, without a Unity licence.</p>
<p>Several bugs are fixed. A card released anywhere was played if it had touched the table spot earlier, a played card could be picked up and played again, and a tied match ended with an error message. The computer is now dealt its own hand like the player, a tie goes to extra rounds, and each round says why it was won or lost.</p>'''
    facts = [('Year', 'Summer 2024'), ('Type', 'University team project'), ('Team', '4 students'), ('Built with', 'Unity (C#), Oculus XR'), ('Grade', '1.3, highest in the class')]
    return proj(root, 5, 'A card duel you play with your hands in VR.', facts, body, [('Code on GitHub', REPOS['Virtual reality card game'])])

# A turn as the game prints it, generated with the Battleships code (game.render and side_by_side).
BATTLESHIPS_TURN = '''Bot Bea fires at Jack, C1: HIT.
Your fleet                  2: Bot Ada, 4 ships left
   A B C D E F G H I J         A B C D E F G H I J
 1 A X X A A . . . . .       1 . . . . . . . . . .
 2 . . . . . . . . . .       2 . . . . . . X . . .
 3 C C C . . . . . . .       3 . . o . . . . . . .
 4 D D . . . . B B B B       4 . . . . . . . . . .
 5 . . . . . . . . . .       5 . . . . . . . . . .
 6 . . . o . . . . . .       6 . . # # # . . . . .
 7 . . . . . . . . . .       7 . . . . . . . . . .
 8 . . . . . S . . . o       8 . . . . . . . o . .
 9 . . . . . S . . . .       9 . . . . . . . . . .
10 . . . . . S . . . .      10 . . . . . . . . . .
&gt; Your turn. Type a player number and a cell, e.g. 2 B7
<b>2 H2</b>
Jack fires at Bot Ada, H2: HIT. Bot Ada's Destroyer is sunk!'''

def battleships(root):
    body = f'''<figure><pre class="term" role="img" aria-label="A turn in the terminal: your fleet next to an opponent's board, a prompt, and the shot that sinks their Destroyer">{BATTLESHIPS_TURN}</pre>
<figcaption>A turn against two computer players. Letters are your ships, X a hit, o a miss and # a sunk ship. The line in colour is what the player typed.</figcaption></figure>
<p>A pair project for Programming Distributed Systems. We wrote Battleships for three players in Python: a server holds the boards and runs the game, and each player connects to it over TCP from a terminal. Everyone guesses a number at the start, and the closest guess goes first.</p>
<h2>Improvements since the course</h2>
<p>The course version worked as a sketch, but a typo in a coordinate crashed the server, two messages could arrive stuck together because TCP has no message boundaries, and the target of each shot was picked at random. I rebuilt it. Every message is now one line, and every answer is checked, with a wrong one explained and asked again. Everyone places ships at the same time, you choose which opponent to fire at, and each turn shows your fleet and every opponent's known board. Every hit, sunk ship and knocked-out player is announced to everyone.</p>
<p>The server now uses asyncio and copes with players leaving: whoever disconnects is out, and the game carries on without them. Games take 2 to 6 players, and computer players can fill empty seats. They only use what every player can see, hunting around a hit and otherwise firing in a checkerboard pattern. That sinks a fleet in about 52 shots on average, against about 95 for random firing.</p>
<p>The game rules are now separate from the networking and covered by 37 pytest tests. They include full games against a real server over TCP, with scripted players who make typing mistakes and drop out mid-game.</p>'''
    facts = [('Year', '2024'), ('Type', 'University pair project'), ('Course', 'Programming Distributed Systems'),
             ('Players', '2 to 6 over TCP, with optional computer players'), ('Built with', 'Python, asyncio, sockets, pytest')]
    return proj(root, 6, 'Battleships for several players over a network, played in the terminal.', facts, body,
                [('Code on GitHub', REPOS['Battleships'])])

# Graveshift's run log, oldest first. Add a line after each run; weeks (Monday to Sunday) and tabs follow.
NIGHTLY = [
 ('2026-12-02', '2 Dec, watched', 1, 'The first task passed every test and the AI review, yet I found two bugs reading it: the random number generator was not the algorithm the spec named, and nested random streams repeated each other.'),
 ('2026-12-03', '3 Dec, night', 8, 'The first unattended night: 8 tasks, 320 tests. Comparing the code with my own reference version found two gaps in my specs.'),
 ('2026-12-04', '4 Dec, night', 3, 'The planner added its first tasks and Graveshift built one of them. The night stopped at 02:14 when loading a model took longer than a 30-second safety limit.'),
 ('2026-12-04', '4 Dec, early morning', 1, 'The first model comparison was mostly unreadable: the models wrote their file markers slightly differently and my parser was too strict.'),
 ('2026-12-04', '4&ndash;5 Dec, night', 1, 'The model comparison ran again. Re-scored the next day, gpt-oss and Qwen together caught 13 of 18 planted and real bugs, every bug any model caught, so I dropped Gemma, the third model.'),
 ('2026-12-06', '6 Dec, night', 0, 'Ended after 33 minutes: the planner wrote its task files in the wrong format and then moved them where they were not found. Graveshift now repairs the format, retries planning, and has hand-written fallback tasks.'),
 ('2026-12-06', '6 Dec, daytime test', 2, 'The first run that planned its own tasks start to finish. My review found two bugs no check caught, so I added invariant tests, an attacking reviewer and a checklist of every bug that has got through. On its first run, the invariant test found a third bug nobody had spotted.'),
 ('2026-12-07', '7 Dec, 00:24&ndash;09:07', 5, 'The first full night. It fixed the bugs from my review, then planned and built four new features from the roadmap. Planning took 4.5 of the 8.7 hours: most rejected tasks depended on an earlier one that had failed. The blind testers caught nothing.'),
 ('2026-12-08', '8&ndash;9 Dec, night', 10, 'Finished the second roadmap phase: 7 tasks it planned itself, plus my review fixes and a fallback task. The first night the attacker earned its keep: it sent 3 tasks back with concrete ways to break them, and all three were fixed the same night.'),
 ('2026-12-09', '9 Dec, daytime test', '&ndash;', 'Which checks find real bugs? 12 bugs that had passed their original tests, plus clean versions. The blind testers caught 2 of 11, so I dropped them; the attacker named the right bug in 9 of 11. Together, the attacker and the current test suite catch all 12.'),
 ('2026-12-09', '9&ndash;10 Dec, night', 2, 'One task parked because its spec changed something an earlier task&rsquo;s test relied on. The planner then planned three tasks on top of the parked one, and nothing could run after 02:00: about 8 hours lost. Now anything that depends on a parked task is parked too.'),
 ('2026-12-10', '10 Dec, morning', 0, 'The new parking worked, but the planner rewrote the same broken task three times. Its failure notes were the last 80 lines of test output, which held only passing tests. The notes now quote the failing tests.'),
 ('2026-12-10', '10&ndash;11 Dec, benchmark', '&ndash;', 'A coding benchmark: 10 finished tasks replayed from the commit each started at, scored by hidden tests written later. Qwen4 wrote bug-free code for 5 of 7 scored tasks, Qwen3.6 for 3, at about 1.8 times the time, so the coder moved to Qwen4. The original nights managed 0 of 7, so the pipeline&rsquo;s own improvements were worth 3.'),
 ('2026-12-11', '11 Dec, daytime', 3, 'The first run with Qwen4 as the coder. The planner fixes worked: blocked tasks were parked automatically, and a feature that had failed four times on earlier runs got done.'),
 ('2026-12-11', '11&ndash;12 Dec, benchmark', '&ndash;', 'Qwen4 against the older models as planner and attacker. As attackers both named the right bug in 10 of 11; Qwen4 sent more real problems back and raised no false alarms, so the planner and attacker moved to Qwen4 too. A parser bug had first scored gpt-oss lower: it wrote its verdict in backticks.'),
 ('2026-12-12', '12 Dec, daytime', 8, 'The best run so far, with Qwen4 planning, coding and attacking: the planner kept all 8 of its tasks and 7 were built on the first try. Three tasks got no attack review because their prompts were too long to pass to the model the way it was called; they are now sent another way.'),
 ('2026-12-12', '12 Dec, evening', 3, 'Three tasks, all first try. Planning took 2.5 of the 3.6 hours, and the planner kept retrying after it had rightly said nothing was left to plan. It now stops.'),
 ('2026-12-12', '12&ndash;13 Dec, night', 5, 'A whole roadmap phase in one night: 5 tasks, all first try, 2,200 tests. The evening&rsquo;s planner fix was not used, because changes merged on GitHub only reach the PC with a pull, so Graveshift now updates itself before it starts.'),
 ('2026-12-15', '15 Dec, benchmark', '&ndash;', 'Graveshift against a plain Ralph loop, with the same model and 10 tasks. The Ralph loop was fastest, at 4.8 minutes a task, and wrote bug-free code for 5 of 8 scored tasks; Graveshift without its attacker managed 6, and with it all 8, at about three times the Ralph loop&rsquo;s time. The 8 of 8 did not repeat in later runs.'),
 ('2026-12-15', '15 Dec, daytime', 1, 'One fix from my review, first try in 13 minutes. The planner found nothing left on the roadmap and stopped.'),
 ('2026-12-16', '16 Dec, benchmark', '&ndash;', 'The same comparison again, after a first attempt ended in a blue screen an hour in. This time the plain Ralph loop got 7 of 8 and Graveshift 6, with or without its attacker. Every bug the attacker setups let through had come back as a question, and questions never sent work back.'),
 ('2026-12-16', '16 Dec, afternoon benchmark', '&ndash;', 'A Ralph loop plus the attacker, with its questions now sending work back too: 12 of 16 bug-free, against 8 of 16 for the plain loop.'),
 ('2026-12-16', '16&ndash;17 Dec, benchmark', '&ndash;', 'That simpler setup against the full pipeline: 14 of 16 bug-free against 11 of 16, at 14.8 minutes a task instead of 19.5.'),
 ('2026-12-22', '22&ndash;23 Dec, benchmark', '&ndash;', 'What is planning worth? The same tasks again, with the spec or its test taken away. The result was void: the coders found the missing files in the git history. It showed because builds given a single roadmap line passed tests for names they had never been told.'),
 ('2026-12-23', '23&ndash;24 Dec, benchmark', '&ndash;', 'The planning benchmark again, with the history removed. Bug-free builds: 9 of 15 from the spec alone and 7 of 15 from a roadmap line, against 19 of 30 with the spec and its test in earlier runs. That is too close to call, but two of the roadmap-line builds never connected what they built, so the planner stays.'),
 ('2026-12-25', '25&ndash;26 Dec, 28 hours', 0, 'The planner ran out of time before it had written a task, and Graveshift took that for an empty roadmap, so nothing was built. The benchmark queued behind it did finish: the simplified pipeline, without the code review, and the Ralph loop with the attacker each got 41 of 48 bug-free.'),
]

def nightly_log():
    """The run log as a collapsed section with one tab per week (Monday to Sunday), oldest first.
    site.js turns the week buttons into tabs; without JavaScript every week shows."""
    import datetime as dt
    weeks = {}
    for iso, when, done, text in NIGHTLY:
        d = dt.date.fromisoformat(iso)
        weeks.setdefault(d - dt.timedelta(days=d.weekday()), []).append((when, done, text))
    def span(mon):
        sun = mon + dt.timedelta(days=6)
        first = f'{mon.day} {mon:%b}' if mon.month != sun.month else str(mon.day)
        return f'{first}&ndash;{sun.day} {sun:%b}'
    tabs, panels = '', ''
    for n, (mon, rows) in enumerate(sorted(weeks.items()), 1):
        sel = 'true' if n == 1 else 'false'
        tabs += (f'<button class="chip" type="button" role="tab" id="week-{n}-tab" aria-controls="week-{n}" aria-selected="{sel}"'
                 f'{"" if n == 1 else " tabindex=" + chr(34) + "-1" + chr(34)}>Week {n}<span class="n">{span(mon)}</span></button>')
        trs = ''.join(f'<tr><td>{w}</td><td>{d}</td><td>{t}</td></tr>' for w, d, t in rows)
        panels += (f'<div class="table-scroll" role="tabpanel" id="week-{n}" aria-labelledby="week-{n}-tab" tabindex="0"><table>'
                   f'<thead><tr><th>Run</th><th>Done</th><th>What happened, and what I changed</th></tr></thead><tbody>{trs}</tbody></table></div>')
    return (f'<details class="log" id="nightly-log"><summary><h2>Nightly log</h2>'
            f'<span class="label">{len(NIGHTLY)} runs &middot; {len(weeks)} weeks</span></summary>'
            f'<div class="filters tabs" role="tablist" aria-label="Weeks">{tabs}</div>{panels}</details>')

def nightshift(root):
    body = f'''<figure>
<p class="chain-label">Plan</p>
<ul class="chain"><li class="hi">Roadmap</li><li>Planner</li><li>Task check</li></ul>
<p class="chain-label">Build</p>
<ul class="chain"><li>Coder</li><li>Tests, types, lint</li><li>Attacker</li></ul>
<p class="chain-label">Morning</p>
<ul class="chain"><li>Pull request</li><li>08:00 summary</li><li class="hi">My review</li></ul>
<figcaption>One task through Graveshift. The highlighted steps are mine; everything else runs on local models. A failed check sends the work back to the coder with notes, and after three failed tries the task is parked for me.</figcaption>
</figure>
<p>My PC sits idle every night, so I set out to make it write software for me while I sleep. Graveshift plans tasks from a project's roadmap, writes the code, tests it, reviews it and opens one pull request for me to check in the morning. For now it works on a private TypeScript project of mine, which gives it a real and growing codebase. It uses only local models, so there is no cloud bill, and I wanted to find out what small models can really do.</p>
<h2>How a night runs</h2>
<ol>
<li>A planner model turns the next roadmap item into tasks: a spec, an acceptance test and a reference solution for each. A task only counts if its test fails on today's code and passes with the reference.</li>
<li>The coder writes the code. Every test, the type check and lint must pass, and it may only change the files its task allows.</li>
<li>An attacker gets the full source and tries to break the project's design rules. A real way to break it sends the task back to the coder, and so does a question that comes with a concrete scenario.</li>
<li>At 08:00 my phone gets a summary, with any questions Graveshift could not decide.</li>
</ol>
<p>The planner, coder and attacker all run on Qwen4-35B-A3B, and gpt-oss-20b checks each new spec, with llama.cpp on an RTX 5070 Ti. Only one model fits at a time, so a Windows launcher swaps them when a step needs the other one. The coder, planner and attacker were each chosen by a benchmark on this project&rsquo;s own tasks, listed in the log.</p>
{nightly_log()}
<h2>What broke, and what I changed</h2>
<p><strong>Passing tests are not enough.</strong> Green tests and an AI reviewer's approval let 12 bugs through to my morning review. I log each one with how it was found and turn it into a permanent check: a test where possible, otherwise an item on a checklist that the planner and reviewers must go through.</p>
<p><strong>Measure the checks, do not trust them.</strong> The blind testers looked good in an early test, but on 12 bugs from real tasks they caught 2 of 11, so I dropped them. The attacker named the right bug in 10 of 11. A simple invariant test, which throws thousands of random commands at the core logic, found a bug on its first run.</p>
<p><strong>Compare against the simple option, more than once.</strong> In the first comparison my full pipeline beat a plain Ralph loop 8 to 5 on 8 benchmark tasks. Over repeated runs the gap shrank to 25 of 32 against 20 of 32, at about three times the time per task. Adding just the attacker to the loop, with its questions also sending work back, made it as good as the full pipeline: 78 of 96. So I dropped the code review and gave the pipeline the same change. Run side by side, the two now tie at 41 of 48 each.</p>
<p><strong>Be strict about behaviour, lenient about format.</strong> Several failures came from my own checks rejecting good work over formatting: a file marker, a bold verdict line, strict type checks on throwaway test code. Graveshift now repairs format and stays strict about what the code does.</p>
<h2>How I built it</h2>
<p>I designed Graveshift and built it with Claude Opus 5.5 as my coding agent; it wrote most of the code. I set up and benchmark the hardware, review every pull request, read the logs after each night and decide what changes next.</p>
<h2>Next steps</h2>
<p>Running the simplified pipeline on real work, then publishing Graveshift and its benchmarks so others can run them on their own projects and hardware.</p>'''
    facts = [('Year', '2026'), ('Type', 'Personal project'), ('Status', 'In progress'), ('Models', 'Qwen4-35B-A3B, gpt-oss-20b'), ('Runs on', 'llama.cpp, Windows and WSL'), ('GPU', 'RTX 5070 Ti'),
             ('So far', f'{len(NIGHTLY)} runs, 53 tasks done, 83% first try'), ('Tests', '2,200 passing'), ('Electricity', 'About &euro;0.13 a night for the GPU'), ('Code', 'Private for now')]
    return proj(root, 7, 'An agent pipeline that plans, writes, tests and reviews code overnight on my own PC, using only local AI models.', facts, body)

def notfound(root):
    return f'''<section class="wrap page-intro"><p class="crumbs">Error 404</p><h1>Page not found</h1>
<p class="lede">There is nothing at this address. The page may have moved, or the link may have a typo.</p>
<div class="actions" style="margin-top:28px"><a class="btn primary" href="/">Go to the home page</a><a class="btn" href="/projects">See my projects</a></div></section>'''

D = 'Jack Vermaak is an engineering student in Germany interested in software, hardware and electronics.'
PAGES = [
 page('index.html', 'Jack Vermaak', D, 'Home', home),
 page('projects.html', 'Projects | Jack Vermaak', 'Embedded systems, electronics and software projects by Jack Vermaak.', 'Projects', projects),
 page('about.html', 'About | Jack Vermaak', 'About Jack Vermaak: background, experience, education and tools.', 'About', about),
 page('contact.html', 'Contact | Jack Vermaak', 'How to contact Jack Vermaak.', 'Contact', contact),
 page('projects/mixpad.html', 'Pico MixPad | Jack Vermaak', 'A USB volume controller built on the Raspberry Pi Pico 2.', 'Projects', mixpad),
 page('projects/latency-tester.html', 'Pico Latency Tester | Jack Vermaak', 'A click-to-screen latency tester built on the Raspberry Pi Pico 2.', 'Projects', latency),
 page('projects/hydrogen-excavator.html', 'Hydrogen-powered excavator | Jack Vermaak', 'Battery and control design for a hydrogen-electric excavator.', 'Projects', excavator),
 page('projects/sdr-receiver.html', 'Software-defined radio receiver | Jack Vermaak', 'A 4-PAM software radio receiver in MATLAB.', 'Projects', sdr),
 page('projects/fire-simulation.html', 'Forest fire spread simulation | Jack Vermaak', 'A wildfire spread model in Python.', 'Projects', fire),
 page('projects/vr-card-game.html', 'Virtual reality card game | Jack Vermaak', 'A VR card duel game built in Unity.', 'Projects', vr),
 page('projects/graveshift.html', 'Graveshift | Jack Vermaak', 'An agent pipeline that builds and tests code overnight with local AI models.', 'Projects', nightshift),
 page('projects/battleships.html', 'Battleships | Jack Vermaak', 'A multiplayer Battleships game over TCP in Python, with computer players.', 'Projects', battleships),
 page('404.html', 'Page not found | Jack Vermaak', 'This page does not exist.', None, notfound, indexed=False),
]

FAVICON = '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="12" fill="#1d6a51"/><text x="32" y="43" text-anchor="middle" font-family="Georgia, serif" font-size="30" font-weight="600" fill="#f4f6f5">JV</text></svg>'''


SITE = os.path.join(HERE, '..', 'site')
# Pages of apps copied in by tools/sync_apps.py whose canonical address is this site.
APP_URLS = ['/frictionforecast/', '/frictionforecast/about']

def write_all(outdir=SITE):
    """Regenerate the HTML pages in site/. styles.css, site.js, favicon.svg, the CV and photos/ are edited in site/ directly."""
    for p in PAGES:
        path = os.path.join(outdir, p['path'])
        os.makedirs(os.path.dirname(path), exist_ok=True)
        html = f'<!doctype html>\n<html lang="en">\n<head>\n{p["headhtml"]}\n</head>\n<body>\n{p["body"]}\n</body>\n</html>\n'
        open(path, 'w').write(html)
    # Search engines: every indexed page, plus the robots.txt that points to the list.
    # The O-Grader copy in site/ograder is left out: its canonical address is jackingtothemax.com/ograder.
    # Friction Forecast (site/frictionforecast, copied by tools/sync_apps.py) lives only here, so it is listed.
    urls = ''.join(f'  <url><loc>{BASE + url(p["path"])}</loc></url>\n' for p in PAGES if p['indexed'])
    urls += ''.join(f'  <url><loc>{BASE}{u}</loc></url>\n' for u in APP_URLS)
    open(os.path.join(outdir, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + '</urlset>\n')
    open(os.path.join(outdir, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')

if __name__ == '__main__':
    write_all(); print('Pages written to site/')
