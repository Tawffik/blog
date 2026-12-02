#!/usr/bin/env python3
"""Zero Track Blog static build: posts-md/*.md -> posts/<slug>.html + index.html + feed.xml + sitemap.xml.
Standalone site, zero external requests (self-hosted fonts, no JS data dependency)."""
import json, os, re, subprocess, html as htmlmod
from datetime import datetime, timezone

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(ROOT, 'posts-md')
OUT = os.path.join(ROOT, 'posts')
BASE = 'https://tawffik.github.io/blog'
SITE = 'Zero Track Blog'
INDEX_TITLE = SITE + ' — security research notes and writeups'
INDEX_DESC = 'Security research notes and engineering writeups by Tawfik Soliman, Zero Track Lab.'
SITE_DESC = 'Security research notes and engineering writeups from Zero Track Lab.'
SITE_SUB = 'Security research notes and engineering writeups. The markdown source of each post is linked at its end.'
FOOT_LINE = 'Zero Track Sec · understand before you break ·'

def md2html(text):
    return subprocess.run(['pandoc', '-f', 'gfm', '-t', 'html5', '--wrap=none'],
                          input=text, capture_output=True, text=True, check=True).stdout.strip()

FAVICON = ("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E"
           "%3Crect width='32' height='32' rx='7' fill='%230c0e11'/%3E"
           "%3Ctext x='6' y='22' font-family='monospace' font-size='14' font-weight='bold' fill='%23a3d426'%3EZT%3C/text%3E"
           "%3Crect x='21' y='18' width='6' height='3' fill='%23a3d426'/%3E%3C/svg%3E")

NAV = ('<nav><b>ZeroTrack<i>_</i></b><div class="tools"><button class="theme" aria-label="Toggle light or dark theme">Light/Dark</button>'
       '<button class="menu" aria-label="Menu">Menu</button></div><div class="links"><a href="/">Home</a><a href="/work/">Work</a>'
       '<a href="/writing/">Writing</a><a href="/labs/" class=on>Labs</a><a href="/knowledge/">Knowledge</a></div></nav>')
SITE_FOOT = ('<footer class="mono">tawffik.github.io &middot; tawfiksoleman77@gmail.com &middot; source: github.com/Tawffik</footer></div>'
             '<script>document.querySelector(\'.theme\').onclick=()=>{const r=document.documentElement,n=r.getAttribute(\'data-theme\')===\'light\'?\'dark\':\'light\';'
             'r.setAttribute(\'data-theme\',n);try{localStorage.setItem(\'zt-theme\',n)}catch(e){}};'
             'document.querySelector(\'.menu\').onclick=()=>document.querySelector(\'nav\').classList.toggle(\'open\');</script></body></html>')

def shell(title, desc, inner):
    css = open(os.path.join(ROOT, 'static', 'site.css')).read()
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><script>try{var t=localStorage.getItem("zt-theme");'
            'if(t)document.documentElement.setAttribute("data-theme",t)}catch(e){}</script>'
            '<meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="' + desc + '">'
            '<link rel="alternate" type="application/rss+xml" title="' + SITE + '" href="' + BASE + '/feed.xml">'
            '<title>' + title + '</title><style>' + css + '</style><body><div class="wrap">' + NAV + inner + SITE_FOOT)

SITE_BASE = 'https://tawffik.github.io'
def redirect_page(url, label):
    # Static hosting has no server redirects: canonical + meta refresh + JS, with a visible link as fallback.
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            '<title>Moved | Tawfik Soliman</title><link rel="canonical" href="' + url + '">'
            '<meta http-equiv="refresh" content="0;url=' + url + '"><script>location.replace(' + repr(url) + ')</script>'
            '<body style="font:16px system-ui;background:#08090A;color:#F2F3F5;padding:40px"><p>' + label + ' has moved to <a style="color:#FF6B35" href="' + url + '">' + url + '</a>.</p></body></html>')

MONTHS = ['January','February','March','April','May','June','July','August','September','October','November','December']
def pretty(iso):
    y, m, d = iso.split('-'); return f"{MONTHS[int(m)-1]} {int(d)}, {y}"

# Same read times as the Writing section on the main site.
RT = {'gating-ai-security-agents-report-integrity': 'about 13 min read', 'parity-auth-pipeline': 'about 7 min read',
      'a-hunting-harness-is-a-gate': 'about 5 min read', 'zero-budget-contract-ci-negative-tests': 'about 9 min read',
      'aixcc-143-hours-autonomous-hacking-report-integrity': 'about 9 min read'}

# Unlisted posts stay in posts-md/ but are not built, listed, or in the feed.
UNLISTED = {'three-ways-to-earn', 'a-portfolio-is-a-set-of-claims', 'from-zero-to-a-first-cve'}
# Featured posts are marked and listed first.
FEATURED = ['gating-ai-security-agents-report-integrity', 'parity-auth-pipeline']

posts = []
for fn in sorted(os.listdir(SRC)):
    if not fn.endswith('.md'): continue
    if re.sub(r'^\d{4}-\d{2}-\d{2}-', '', fn[:-3]) in UNLISTED: continue
    raw = open(os.path.join(SRC, fn)).read()
    title = raw.split('\n')[0].lstrip('# ').strip()
    m = re.search(r'^##\s+ملخص عربي\s*$', raw, re.M)
    en_raw, ar_html = raw, ''
    if m:
        en_raw = raw[:m.start()]
        ar_html = '<div class="post-ar" dir="rtl" lang="ar">' + md2html(raw[m.start():]) + '</div>'
    body_md = '\n'.join(en_raw.split('\n')[2:])
    meta = ''
    bm = re.match(r'^\*([^*]+)\*\s*$', body_md.strip().split('\n')[0])
    if bm:
        meta = bm.group(1).strip().replace('`', '')
        body_md = body_md.strip().split('\n', 1)[1]
    body = md2html(body_md) + '\n' + ar_html
    slug = re.sub(r'^\d{4}-\d{2}-\d{2}-', '', fn[:-3])
    date = fn[:10]
    raw_ex = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', ' ', body)).strip()
    cut = raw_ex[:150]
    excerpt = cut[:cut.rfind(' ')]
    desc = excerpt[:155]
    source_url = f'https://github.com/Tawffik/blog/blob/main/posts-md/{fn}'
    labels = re.search(r'Labels:\s*(.*?)(?:\s*·\s*Arabic|$)', meta)
    labels = labels.group(1).strip() if labels else ''
    label_list = [x.strip() for x in re.sub(r'\(.*?\)', '', labels).split(',') if x.strip()]
    cat = label_list[0].replace('_', ' ') if label_list else 'SECURITY RESEARCH'
    rt = RT.get(slug, '')
    page = shell(htmlmod.escape(title) + ' | Tawfik Soliman', htmlmod.escape(desc, quote=True),
        '<header class="phead"><div class="tag">' + cat + '</div><h1 style="font-size:clamp(30px,5vw,52px)">' + htmlmod.escape(title) + '</h1>'
        '<div class="pm">' + pretty(date) + ' &middot; ' + rt + ' &middot; ' + ', '.join(label_list) + '</div></header>\n<article class="pb">\n' + body + '\n</article>\n'
        '<div class="src">Source markdown: <a href="' + source_url + '" target="_blank" rel="noopener">posts-md/' + fn + ' &nearr;</a></div>\n'
        '<a class="backlink" href="/blog/">&larr; All writing</a>\n')
    os.makedirs(OUT, exist_ok=True)
    # One URL per post: the canonical page lives on the main site under /writing/. This path redirects there.
    open(os.path.join(OUT, slug + '.html'), 'w').write(redirect_page(SITE_BASE + '/writing/' + slug + '/', 'This post'))
    posts.append(dict(slug=slug, title=title, date=date, excerpt=excerpt, cat=cat, rt=rt))
    print('built', slug)

ORDER = ['gating-ai-security-agents-report-integrity', 'parity-auth-pipeline', 'a-hunting-harness-is-a-gate',
         'zero-budget-contract-ci-negative-tests', 'aixcc-143-hours-autonomous-hacking-report-integrity']
ordered = [p for f in ORDER for p in posts if p['slug'] == f] + [p for p in reversed(posts) if p['slug'] not in ORDER]
cards = '\n'.join(
    '<a class="pc" href="/blog/posts/' + p['slug'] + '.html"><div class="cov"><i>' + p['cat'] + '</i><em>' + format(n, '02d') + '</em></div><div><div class="pm">'
    + p['date'] + ' / ' + p['rt'] + (' / Featured' if p['slug'] in FEATURED else '') + '</div><h3>' + htmlmod.escape(p['title']) + '</h3><p>'
    + htmlmod.escape(p['excerpt']) + '&hellip;</p></div></a>' for n, p in enumerate(ordered, 1))
_old_index = (shell(INDEX_TITLE, INDEX_DESC,
    '<section class="view" id="writing"><header class="hero"><div class="tag">WRITING</div><h1>Research that<br><em>shows its work.</em></h1>'
    '<p class="lead">Original security research and engineering notes. The markdown source of each post is linked at its end.</p></header>\n'
    + cards + '\n</section>'))

open(os.path.join(ROOT, 'index.html'), 'w').write(redirect_page(SITE_BASE + '/writing/', 'The blog'))

# RSS
items = []
for p in reversed(posts):
    d = datetime.strptime(p['date'], '%Y-%m-%d').replace(tzinfo=timezone.utc)
    items.append(f'''    <item>
      <title>{htmlmod.escape(p["title"])}</title>
      <link>{SITE_BASE}/writing/{p["slug"]}/</link>
      <guid>{SITE_BASE}/writing/{p["slug"]}/</guid>
      <pubDate>{d.strftime("%a, %d %b %Y %H:%M:%S +0000")}</pubDate>
      <description>{htmlmod.escape(p["excerpt"])}</description>
    </item>''')
open(os.path.join(ROOT, 'feed.xml'), 'w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0">
  <channel>
    <title>{SITE}</title>
    <link>{SITE_BASE}/writing/</link>
    <description>{SITE_DESC}</description>
{chr(10).join(items)}
  </channel>
</rss>
''')

print('built redirect stubs, feed.xml with', len(posts), 'post(s); sitemap.xml is retired (the main site owns it)')
