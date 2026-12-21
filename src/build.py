"""Generates the TechTuro PH site. Run: python src/build.py"""
import os, sys, re, html

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from articles import TOPICS, ARTICLES

ROOT = os.path.dirname(HERE)
BASE = "https://r3dfl4g123.github.io"
SITE = "TechTuro PH"
DATE_TXT = "Disyembre 21, 2026"
DATE_ISO = "2026-12-21"

# Chat widget (tawk.to). Paste the "Direct Chat Link" ID part here, e.g.
# "https://embed.tawk.to/1234567890abcdef/1abc2def3". Leave empty to hide the chat.
TAWK_SRC = "https://embed.tawk.to/6b28e10840fe94440fd11fc5/default"

ICONS = {
    "web-development": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m16 18 6-6-6-6"/><path d="m8 6-6 6 6 6"/></svg>',
    "programming": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m4 17 6-6-6-6"/><path d="M12 19h8"/></svg>',
    "windows": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="2" y="3" width="20" height="14" rx="2"/><path d="M8 21h8M12 17v4"/></svg>',
    "cellphone": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><rect x="6" y="2" width="12" height="20" rx="2"/><path d="M11 18h2"/></svg>',
    "office": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"/><path d="M14 2v6h6M8 13h8M8 17h5"/></svg>',
    "seguridad": '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 22s8-4 8-10V5l-8-3-8 3v7c0 6 8 10 8 10z"/><path d="m9 12 2 2 4-4"/></svg>',
}
ACCENT = {"web-development": "#2563eb", "programming": "#7c3aed", "windows": "#0891b2", "seguridad": "#059669", "cellphone": "#ea580c", "office": "#db2777"}
LOGO = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="m8 9-3 3 3 3"/><path d="m16 9 3 3-3 3"/><path d="m13.5 6-3 12"/></svg>'
SEARCH = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="m21 21-4.3-4.3"/></svg>'
TOPIC = {t[0]: t for t in TOPICS}
NAV = {"web-development": "Web Dev", "windows": "Windows", "seguridad": "Seguridad"}


def esc(s):
    return html.escape(s, quote=True)


def read_minutes(body):
    words = len(re.sub(r"<[^>]+>", " ", body).split())
    return max(2, round(words / 200))


def chat_script():
    if not TAWK_SRC:
        return ""
    return ("<script>var Tawk_API=Tawk_API||{},Tawk_LoadStart=new Date();(function(){var s1=document.createElement('script'),"
            "s0=document.getElementsByTagName('script')[0];s1.async=true;s1.src='" + TAWK_SRC + "';s1.charset='UTF-8';"
            "s1.setAttribute('crossorigin','*');s0.parentNode.insertBefore(s1,s0);})();</script>")


def page(path, title, desc, body, current=None, full_width=False):
    pre = "../" * path.count("/")
    home_cur = ' aria-current="page"' if current == "home" else ""
    links = [f'<li><a href="{pre}index.html"{home_cur}>Home</a></li>']
    for slug, name, _ in TOPICS:
        cur = ' aria-current="page"' if current == slug else ""
        links.append(f'<li><a href="{pre}topics/{slug}.html"{cur}>{NAV.get(slug, name)}</a></li>')
    inner = body if full_width else f'<div class="wrap">{body}</div>'
    out = f"""<!DOCTYPE html>
<html lang="fil">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#4f46e5">
<link rel="canonical" href="{BASE}/{'' if path == 'index.html' else path}">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='8' fill='%234f46e5'/%3E%3Cpath d='M11 12l-4 4 4 4M21 12l4 4-4 4M18 9l-4 14' stroke='white' stroke-width='2.6' fill='none' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="stylesheet" href="{pre}assets/style.css">
</head>
<body>
<header class="site-header"><div class="wrap nav">
<a class="brand" href="{pre}index.html"><span class="brand-mark">{LOGO}</span><span>TechTuro <b>PH</b></span></a>
<ul class="nav-links">{''.join(links)}</ul>
</div></header>
<main>
{inner}
</main>
<footer class="site-footer"><div class="wrap foot">
<div><strong style="color:var(--text)">{SITE}</strong> &middot; Libreng tech tutorials sa wikang Filipino. &copy; 2026</div>
<ul><li><a href="{pre}about.html">About</a></li><li><a href="{pre}contact.html">Contact</a></li><li><a href="{pre}privacy.html">Privacy Policy</a></li></ul>
</div></footer>
<script src="{pre}assets/site.js" defer></script>
{chat_script()}
</body>
</html>
"""
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(out)


def card(a, pre):
    slug, topic, title, desc, body = a
    search = re.sub(r"[^a-z0-9ñ ]", "", f"{title} {desc} {TOPIC[topic][1]}".lower())
    return (f'<div class="card" style="--accent:{ACCENT[topic]}" data-search="{search}">'
            f'<span class="tag">{TOPIC[topic][1]}</span>'
            f'<h3><a href="{pre}tutorials/{slug}.html">{esc(title)}</a></h3>'
            f'<p>{esc(desc)}</p>'
            f'<span class="meta">{read_minutes(body)} minutong basa</span></div>')


def chat_box(pre):
    target = f"{pre}contact.html"
    label = "Mag-chat sa amin" if TAWK_SRC else "Makipag-ugnayan"
    return (f'<div class="side-box chat-cta"><h4>May tanong?</h4>'
            f'<p>Hindi gumana ang isang hakbang? Magtanong ka at tutulungan ka namin.</p>'
            f'<a class="btn btn-light" href="{target}" data-open-chat>{label}</a></div>')


# ---------- Home ----------
tiles = "".join(
    f'<a class="tile" href="topics/{s}.html" style="--accent:{ACCENT[s]}"><span class="icon">{ICONS[s]}</span>'
    f'<h3>{n}</h3><p>{sum(1 for a in ARTICLES if a[1] == s)} tutorial</p></a>'
    for s, n, _ in TOPICS)
sections = "".join(
    f'<section class="section" data-topic="{s}" style="--accent:{ACCENT[s]}"><div class="section-head">'
    f'<h2><span class="bar"></span>{n}</h2><a href="topics/{s}.html">Tingnan lahat &rarr;</a></div>'
    f'<p class="muted">{blurb}</p><div class="grid">{"".join(card(a, "") for a in ARTICLES if a[1] == s)}</div></section>'
    for s, n, blurb in TOPICS)
page("index.html", f"{SITE} | Libreng tech tutorials sa Filipino",
     "Libreng tech tutorials sa wikang Filipino: web development, programming, Windows, at online security para sa mga Pinoy.",
f"""<section class="hero"><div class="wrap">
<span class="eyebrow"><span class="dot"></span>Libre at nasa wikang Filipino</span>
<h1>Matuto ng tech, <span class="grad">sa wikang naiintindihan mo</span></h1>
<p class="lead">Step-by-step na gabay sa web development, programming, Windows, cellphone, Office apps at online security. Para sa mga estudyante, nagtatrabaho, at sinumang gustong matuto.</p>
<label class="search">{SEARCH}<input id="search" type="search" placeholder="Maghanap ng tutorial, hal. Python, Wi-Fi, password..." aria-label="Maghanap ng tutorial"></label>
<div class="stats"><span><strong>{len(ARTICLES)}</strong> tutorial</span><span><strong>{len(TOPICS)}</strong> topic</span><span><strong>100%</strong> libre</span></div>
</div></section>
<div class="wrap">
<div class="topics">{tiles}</div>
{sections}
<p class="empty" id="empty">Walang nahanap na tutorial. Subukan ang ibang salita.</p>
</div>""", current="home", full_width=True)

# ---------- Topic pages ----------
for slug, name, blurb in TOPICS:
    items = [a for a in ARTICLES if a[1] == slug]
    page(f"topics/{slug}.html", f"{name} tutorials | {SITE}", blurb,
f"""<div class="page-head" style="--accent:{ACCENT[slug]}">
<p class="crumbs"><a href="../index.html">Home</a> &rsaquo; {name}</p>
<h1>{name}</h1><p class="lead">{blurb}</p></div>
<div class="grid">{"".join(card(a, "../") for a in items)}</div>""", current=slug)

# ---------- Articles ----------
for a in ARTICLES:
    slug, topic, title, desc, body = a
    related = [r for r in ARTICLES if r[1] == topic and r[0] != slug][:4]
    rel = "".join(f'<li><a href="{r[0]}.html">{esc(r[2])}</a></li>' for r in related)
    page(f"tutorials/{slug}.html", f"{title} | {SITE}", desc,
f"""<div class="page-head" style="padding-bottom:20px"><p class="crumbs"><a href="../index.html">Home</a> &rsaquo; <a href="../topics/{topic}.html">{TOPIC[topic][1]}</a></p></div>
<div class="article-layout" style="--accent:{ACCENT[topic]}">
<article class="post">
<header class="post-head"><span class="tag">{TOPIC[topic][1]}</span><h1>{esc(title)}</h1>
<div class="post-meta"><span class="pill">{TOPIC[topic][1]}</span><span>{DATE_TXT}</span><span>{read_minutes(body)} minutong basa</span></div></header>
{body}
</article>
<aside class="sidebar">
<div class="side-box toc"><h4>Nilalaman</h4><ul id="toc"></ul></div>
{chat_box("../")}
<div class="side-box"><h4>Iba pa sa {TOPIC[topic][1]}</h4><ul>{rel}</ul></div>
</aside>
</div>""", current=topic)

# ---------- Static pages ----------
def static(path, title, desc, h1, lead, inner):
    page(path, f"{title} | {SITE}", desc,
         f'<div class="page-head"><h1>{h1}</h1><p class="lead">{lead}</p></div><div class="prose" style="max-width:820px">{inner}</div>')

static("about.html", "About", f"Tungkol sa {SITE}.", f"Tungkol sa {SITE}",
       "Mga libreng tech tutorial na isinulat sa wikang Filipino.",
f"""<p>Ang <strong>{SITE}</strong> ay koleksyon ng mga libreng tech tutorial na isinulat sa wikang Filipino. Layunin nitong gawing mas madali ang pag-aaral ng teknolohiya para sa mga Pilipino, mula sa paggawa ng unang website hanggang sa pagprotekta ng iyong mga online account.</p>
<h2>Ano ang makikita mo rito</h2>
<ul><li><strong>Web Development:</strong> HTML, CSS, JavaScript at libreng web hosting</li><li><strong>Programming:</strong> Python, Git at maliliit na project</li><li><strong>Windows at Computer:</strong> pagpapabilis, backup at mga shortcut</li><li><strong>Internet at Seguridad:</strong> password, 2FA, phishing at Wi-Fi</li></ul>
<h2>Paano isinusulat ang mga tutorial</h2>
<p>Ang bawat gabay ay isinusulat nang step by step, gamit ang simpleng paliwanag at mga halimbawang pwedeng subukan agad. Kapag may nakita kang mali o lumang impormasyon, ipaalam sa amin sa <a href="contact.html">Contact page</a>.</p>""")

chat_line = ('<p>Pinakamabilis kaming makausap sa <strong>chat</strong>: pindutin ang chat button sa kanang ibaba ng screen.</p>'
             '<p><a class="btn" style="background:var(--brand);color:#fff" href="#" data-open-chat>Buksan ang chat</a></p>') if TAWK_SRC else ""
static("contact.html", "Contact", "Paano makipag-ugnayan.", "Makipag-ugnayan",
       "May tanong, nakitang mali, o topic na gustong ipasulat? Sabihan mo kami.",
f"""{chat_line}
<ul><li>GitHub: <a href="https://github.com/r3dfl4g123">github.com/r3dfl4g123</a></li></ul>
<p>Sinisikap naming sumagot sa loob ng ilang araw.</p>""")

static("privacy.html", "Privacy Policy", "Privacy policy, kasama ang paggamit ng cookies, Google AdSense at chat.",
       "Privacy Policy", f"Huling na-update: {DATE_TXT}",
f"""<p>Ipinapaliwanag ng patakarang ito kung anong impormasyon ang kinokolekta kapag binibisita mo ang <strong>r3dfl4g123.github.io</strong> ({SITE}) at kung paano ito ginagamit.</p>
<h2>Impormasyong kinokolekta</h2>
<p>Hindi kami humihingi ng personal na impormasyon para mabasa ang site. Kung kusa kang makikipag-ugnayan sa amin, ang impormasyong ibibigay mo ay gagamitin lang para sumagot sa iyo.</p>
<h2>Chat</h2>
<p>Kung gagamitin mo ang chat sa site, ang mga mensahe at anumang impormasyong ilalagay mo (hal. pangalan o email) ay pinoproseso ng aming chat provider, ang <strong>tawk.to</strong>, para maihatid sa amin ang iyong mensahe. Huwag maglagay ng password, OTP o iba pang sensitibong impormasyon sa chat. Basahin ang <a href="https://www.tawk.to/privacy-policy/" rel="nofollow">privacy policy ng tawk.to</a>.</p>
<h2>Cookies at advertising</h2>
<p>Gumagamit ang site na ito ng <strong>Google AdSense</strong> para magpakita ng ads. Ang Google, bilang third-party vendor, ay gumagamit ng cookies para magpakita ng ads batay sa mga nauna mong pagbisita sa site na ito o sa ibang website.</p>
<ul>
<li>Ang paggamit ng Google ng advertising cookies ay nagbibigay-daan sa kanila at sa kanilang mga partner na magpakita ng ads batay sa pagbisita mo rito at sa iba pang site sa internet.</li>
<li>Pwede kang mag-opt out sa personalized advertising sa <a href="https://adssettings.google.com" rel="nofollow">Google Ads Settings</a>, o sa <a href="https://www.aboutads.info" rel="nofollow">www.aboutads.info</a> para sa ibang third-party vendor.</li>
<li>Para sa karagdagang detalye, basahin ang <a href="https://policies.google.com/technologies/partner-sites" rel="nofollow">paano ginagamit ng Google ang data mula sa mga site na gumagamit ng kanilang serbisyo</a>.</li>
</ul>
<h2>Hosting</h2>
<p>Naka-host ang site sa GitHub Pages. Maaaring mag-log ang GitHub ng teknikal na impormasyon tulad ng IP address para sa seguridad. Basahin ang <a href="https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement" rel="nofollow">GitHub Privacy Statement</a>.</p>
<h2>Data Privacy Act</h2>
<p>Iginagalang namin ang iyong karapatan sa ilalim ng Data Privacy Act of 2012 (RA 10173). Kung may tanong ka tungkol sa iyong data, makipag-ugnayan sa amin sa <a href="contact.html">Contact page</a>.</p>
<h2>Mga pagbabago</h2>
<p>Maaaring i-update ang patakarang ito paminsan-minsan. Ilalagay rito ang petsa ng pinakabagong pagbabago.</p>""")

page("404.html", f"Hindi mahanap ang page | {SITE}", "Hindi mahanap ang page.",
     '<div class="page-head"><h1>Hindi mahanap ang page</h1><p class="lead">Wala rito ang hinahanap mo. Bumalik sa <a href="/">home page</a> para makita ang lahat ng tutorial.</p></div>')

# ---------- sitemap + robots ----------
urls = ["", "about.html", "contact.html", "privacy.html"] + [f"topics/{t[0]}.html" for t in TOPICS] + [f"tutorials/{a[0]}.html" for a in ARTICLES]
with open(os.path.join(ROOT, "sitemap.xml"), "w", encoding="utf-8", newline="\n") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for u in urls:
        f.write(f"  <url><loc>{BASE}/{u}</loc><lastmod>{DATE_ISO}</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(ROOT, "robots.txt"), "w", encoding="utf-8", newline="\n") as f:
    f.write(f"User-agent: *\nAllow: /\nDisallow: /src/\n\nSitemap: {BASE}/sitemap.xml\n")
print(f"Built {len(ARTICLES)} articles, {len(urls)} pages. Chat: {'on' if TAWK_SRC else 'off'}")
