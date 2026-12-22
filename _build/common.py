# -*- coding: utf-8 -*-
"""Shared helpers for the Olive & Stone Property Noosa static site.

The published site is plain HTML, CSS and JS. This script only saves retyping
the header, footer and image markup on every page. Run:  python3 _build/build.py
"""
import json, os, html

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = 'https://www.oliveandstonepropertynoosa.com.au/'

# --- Launch switches (see GO-LIVE.md) ---
PREVIEW = True              # True adds <meta name="robots" content="noindex"> to every page. Set to False at launch.
FORMSPREE_ID = 'FORM_ID'    # Replace with the real Formspree form ID at launch.
NOINDEX = ('<!-- PREVIEW ONLY: delete the next line when the site goes live (see GO-LIVE.md) -->\n'
           '<meta name="robots" content="noindex">\n')
NAME = 'Olive & Stone Property Noosa'
PHONE = '0411 572 605'
TEL = 'tel:+61411572605'
EMAIL = 'mandy@oliveandstoneproperty.com.au'
ABN = '15 690 017 994'
FB = 'https://www.facebook.com/oliveandstonepropertynoosa'
IG = 'https://www.instagram.com/oliveandstonepropertynoosa'
TAGLINE = 'Property is personal. So is the way we sell it.'
SUBURBS = [('noosa-heads', 'Noosa Heads'), ('noosaville', 'Noosaville'), ('tewantin', 'Tewantin'),
           ('sunrise-beach', 'Sunrise Beach'), ('peregian-beach', 'Peregian Beach')]
NAV = [('sell.html', 'Sell'), ('buy.html', 'Buy'), ('properties.html', 'Properties'),
       ('guides.html', 'Guides'), ('about.html', 'About'), ('reviews.html', 'Reviews'),
       ('contact.html', 'Contact')]
LASTMOD = '2026-12-22'

MAN = json.load(open(os.path.join(ROOT, '_build', 'images.json')))
e = html.escape


def src(root, name, w):
    sub = 'stock/' if os.path.exists(os.path.join(ROOT, 'assets', 'img', 'stock', '%s-%d.webp' % (name, w))) else ''
    return '%sassets/img/%s%s-%d.webp' % (root, sub, name, w)


def img(root, name, alt, sizes='100vw', cls='', lazy=True, widths=None, default=None, extra=''):
    """<img> with srcset, width, height, alt and lazy loading from the image manifest."""
    var = [v for v in MAN[name] if (widths is None or v[0] in widths)]
    d = default or var[min(1, len(var) - 1)][0]
    dv = [v for v in var if v[0] == d][0]
    srcset = ', '.join('%s %dw' % (src(root, name, v[0]), v[0]) for v in var)
    a = ['src="%s"' % src(root, name, d), 'srcset="%s"' % srcset, 'sizes="%s"' % sizes,
         'width="%d"' % dv[0], 'height="%d"' % dv[1], 'alt="%s"' % e(alt)]
    if cls:
        a.append('class="%s"' % cls)
    a.append('loading="lazy" decoding="async"' if lazy else 'fetchpriority="high" decoding="async"')
    if extra:
        a.append(extra)
    return '<img %s>' % ' '.join(a)


def preload(root, name, sizes='100vw', widths=None, media=''):
    var = [v for v in MAN[name] if (widths is None or v[0] in widths)]
    srcset = ', '.join('%s %dw' % (src(root, name, v[0]), v[0]) for v in var)
    m = ' media="%s"' % media if media else ''
    return '<link rel="preload" as="image" imagesrcset="%s" imagesizes="%s"%s>' % (srcset, sizes, m)


ICON = {
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 4h4l2 5-2.5 1.5a11 11 0 0 0 5 5L15 13l5 2v4a2 2 0 0 1-2 2A16 16 0 0 1 3 6a2 2 0 0 1 2-2z"/></svg>',
    'download': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 4v11m0 0l-4.5-4.5M12 15l4.5-4.5M5 19.5h14"/></svg>',
    'facebook': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M13.5 21v-7.3h2.5l.4-3h-2.9V8.9c0-.9.3-1.5 1.5-1.5h1.5V4.7c-.3 0-1.2-.1-2.2-.1-2.2 0-3.7 1.300-3.700 3.800v2.300H8.100v3h2.500V21z"/></svg>',
    'instagram': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.5" aria-hidden="true"><rect x="3.5" y="3.5" width="17" height="17" rx="4.5"/><circle cx="12" cy="12" r="4"/><circle cx="17.2" cy="6.8" r=".9" fill="currentColor" stroke="none"/></svg>',
}

BRANCH = ('<div class="branch" aria-hidden="true"><svg viewBox="0 0 120 36" fill="none" stroke="currentColor" stroke-width="1" '
          'stroke-linecap="round" stroke-linejoin="round"><path d="M3 24C28 14 62 10 117 15"/>'
          '<path d="M22 17.600c2-6 7-9 13-9-1 6-6 9.500-13 9z"/><path d="M44 13.400c3-5.500 8-8 14-7-2 5.500-7 8-14 7z"/>'
          '<path d="M68 11.500c3.500-5 9-7 14.500-5.400-2.600 5-8 7-14.500 5.400z"/><path d="M92 12.500c4-4.200 9.500-5.400 14.600-3.200-3.200 4.400-8.600 5.600-14.600 3.200z"/>'
          '<path d="M32 15.600c1 6 5.500 10 12 11-.6-6-5-10-12-11z"/><path d="M56 12.400c1.600 5.800 6.400 9.400 12.800 9.800-1.200-5.800-5.800-9.200-12.800-9.800z"/>'
          '<path d="M81 11.400c2.400 5.400 7.400 8.400 13.600 8-1.800-5.400-6.600-8.200-13.600-8z"/>'
          '<path d="M10.500 21.300l-1 3.200M17.500 18.900l.6 3.300"/><ellipse cx="9" cy="28.300" rx="2.900" ry="3.900"/><ellipse cx="18.600" cy="26" rx="2.900" ry="3.900"/>'
          '</svg></div>')


def nav_current(href, active):
    if href == active:
        return True
    return href == 'guides.html' and (active == 'guides.html' or (active or '').startswith('guides/'))


def header(root, active):
    items = ''.join('<li><a href="%s%s"%s>%s</a></li>' % (root, h, ' aria-current="page"' if nav_current(h, active) else '', t) for h, t in NAV)
    emblem = ('<img class="brand-emblem" src="%sassets/img/logo-emblem-96.webp" srcset="%sassets/img/logo-emblem-96.webp 96w, %sassets/img/logo-emblem-192.webp 192w" '
              'sizes="60px" width="96" height="96" alt="">' % (root, root, root))
    word = ('<img class="brand-word" src="%sassets/img/logo-wordmark-360.webp" srcset="%sassets/img/logo-wordmark-360.webp 360w, %sassets/img/logo-wordmark-720.webp 720w" '
            'sizes="236px" width="360" height="28" alt="%s">' % (root, root, root, e(NAME)))
    return '''<a class="skip" href="#main">Skip to content</a>
<header class="site-header">
  <div class="wrap header-inner">
    <a class="brand" href="{root}index.html">{emblem}{word}</a>
    <nav class="nav" aria-label="Main"><ul>{items}</ul></nav>
    <a class="btn btn-call" href="{tel}"><span>Call Mandy</span> {phone}</a>
    <button class="menu-toggle" type="button" aria-expanded="false" aria-controls="mobile-menu"><span>Menu</span><i aria-hidden="true"></i></button>
  </div>
</header>
<div class="mobile-menu" id="mobile-menu">
  <nav aria-label="Mobile">
    <ul><li><a href="{root}index.html"{home}>Home</a></li>{items}<li><a href="{root}partners.html"{part}>Partners</a></li></ul>
  </nav>
  <div class="mm-contact">
    <span class="label">Call Mandy</span>
    <a href="{tel}" class="lede">{phone}</a>
    <a href="mailto:{email}">{email}</a>
  </div>
</div>'''.format(root=root, emblem=emblem, word=word, items=items, tel=TEL, phone=PHONE, email=EMAIL,
                 home=' aria-current="page"' if active == 'index.html' else '',
                 part=' aria-current="page"' if active == 'partners.html' else '')


def footer(root):
    subs = ''.join('<li><a href="%ssuburbs/%s.html">%s</a></li>' % (root, s, n) for s, n in SUBURBS)
    return '''<footer class="site-footer">
  <div class="wrap">
    <div class="footer-top">
      <div class="footer-brand">
        <img src="{root}assets/img/logo-emblem-192.webp" srcset="{root}assets/img/logo-emblem-192.webp 192w, {root}assets/img/logo-emblem-384.webp 384w" sizes="108px" width="192" height="192" alt="{name} logo" loading="lazy" decoding="async">
        <p class="tagline"><em>Property is personal.</em> So is the way we sell it.</p>
        <p class="words">Considered. Tailored. Accountable.</p>
      </div>
      <div class="footer-contact">
        <h2>Contact</h2>
        <ul>
          <li><a class="tel" href="{tel}">{phone}</a></li>
          <li><a href="mailto:{email}">{email}</a></li>
          <li>Mandy Arikan, licensed agent</li>
          <li>Property Sales and Buyers Agency</li>
          <li>Noosa region, Queensland</li>
          <li>ABN {abn}</li>
        </ul>
        <div class="footer-social">
          <a href="{fb}" target="_blank" rel="noopener" aria-label="Olive &amp; Stone Property Noosa on Facebook">{ifb}</a>
          <a href="{ig}" target="_blank" rel="noopener" aria-label="Olive &amp; Stone Property Noosa on Instagram">{iig}</a>
        </div>
      </div>
      <nav aria-label="Footer">
        <h2>Explore</h2>
        <ul>
          <li><a href="{root}index.html">Home</a></li>
          <li><a href="{root}sell.html">Selling with us</a></li>
          <li><a href="{root}buy.html">Buyers agent service</a></li>
          <li><a href="{root}properties.html">Properties</a></li>
          <li><a href="{root}guides.html">Guides</a></li>
          <li><a href="{root}properties/9-kestrel-crescent-peregian-beach.html">9 Kestrel Crescent</a></li>
          <li><a href="{root}about.html">Meet Mandy</a></li>
          <li><a href="{root}reviews.html">Reviews</a></li>
          <li><a href="{root}partners.html">Partners</a></li>
          <li><a href="{root}contact.html">Contact</a></li>
        </ul>
      </nav>
      <nav aria-label="Suburbs and policies">
        <h2>Suburbs</h2>
        <ul>{subs}</ul>
        <h2 style="margin-top:1.8em">Information</h2>
        <ul>
          <li><a href="{root}aml-ctf.html">AML/CTF requirements</a></li>
          <li><a href="{root}privacy.html">Privacy policy</a></li>
        </ul>
      </nav>
    </div>
    <div class="footer-bottom">
      <p>&copy; 2026 Olive &amp; Stone Property Noosa. All rights reserved.</p>
      <p><a href="https://nextdigitalevel.com/au/">Website by Next Digital Level</a></p>
    </div>
  </div>
</footer>
<div class="dock">
  <a href="{tel}">{iph} Call</a>
  <a class="primary" href="{root}contact.html?interest=appraisal#enquiry">Request an appraisal</a>
</div>
<script src="{root}assets/js/main.js" defer></script>'''.format(root=root, name=e(NAME), tel=TEL, phone=PHONE, email=EMAIL, abn=ABN, fb=FB, ig=IG,
                                                             ifb=ICON['facebook'], iig=ICON['instagram'], iph=ICON['phone'], subs=subs)


def agent_schema():
    return {
        '@type': 'RealEstateAgent', '@id': SITE + '#agency', 'name': NAME, 'url': SITE,
        'logo': SITE + 'assets/img/logo-emblem-512.png', 'image': SITE + 'assets/img/og-image.jpg',
        'telephone': '+61411572605', 'email': EMAIL, 'slogan': TAGLINE,
        'description': 'Boutique real estate agency in Noosa, Queensland, offering property sales and buyers agency.',
        'founder': {'@type': 'Person', '@id': SITE + 'about.html#mandy', 'name': 'Mandy Arikan'},
        'areaServed': [{'@type': 'Place', 'name': n + ', Queensland, Australia'} for n in ['Noosa'] + [s[1] for s in SUBURBS]],
        'knowsAbout': ['Property sales', 'Buyers agency'],
        'sameAs': [FB, IG],
    }


def crumbs_schema(crumbs):
    return {'@type': 'BreadcrumbList', 'itemListElement': [
        {'@type': 'ListItem', 'position': i + 1, 'name': n, 'item': SITE + (u if u != 'index.html' else '')}
        for i, (u, n) in enumerate(crumbs)]}


def crumbs_html(root, crumbs):
    out = []
    for i, (u, n) in enumerate(crumbs):
        if i == len(crumbs) - 1:
            out.append('<li aria-current="page">%s</li>' % e(n))
        else:
            out.append('<li><a href="%s%s">%s</a></li>' % (root, u, e(n)))
    return '<nav class="crumbs" aria-label="Breadcrumb"><ol>%s</ol></nav>' % ''.join(out)


PAGES = []


def page(path, title, desc, body, active='', crumbs=None, schema=None, head_extra='', sitemap=True, priority='0.7', head_first='', og_type='website', lastmod=None):
    assert len(title) <= 60, 'title too long (%d): %s' % (len(title), title)
    assert len(desc) <= 155, 'description too long (%d): %s' % (len(desc), path)
    depth = path.count('/')
    root = '../' * depth
    url = SITE + ('' if path == 'index.html' else path)
    graph = [agent_schema()]
    if crumbs:
        graph.append(crumbs_schema(crumbs))
    graph += (schema or [])
    ld = json.dumps({'@context': 'https://schema.org', '@graph': graph}, ensure_ascii=False, indent=None)
    article_meta = ''
    if og_type == 'article':
        article_meta = ('<meta property="article:published_time" content="%s">\n'
                        '<meta property="article:modified_time" content="%s">\n'
                        '<meta property="article:author" content="Mandy Arikan">\n') % (LASTMOD, LASTMOD)
    head = '''<!DOCTYPE html>
<html lang="en-AU">
<head>
<meta charset="utf-8">{head_first}
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
{noindex}<link rel="canonical" href="{url}">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{name}">
<meta property="og:locale" content="en_AU">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{url}">
{article_meta}<meta property="og:image" content="{site}assets/img/og-image.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Olive &amp; Stone Property Noosa, boutique real estate in Noosa">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="{site}assets/img/og-image.jpg">
<meta name="theme-color" content="#fdf9f1">
<link rel="icon" href="{root}favicon.ico" sizes="48x48">
<link rel="icon" href="{root}favicon.png" type="image/png">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}assets/fonts/cormorant-garamond.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{root}assets/fonts/jost.woff2" as="font" type="font/woff2" crossorigin>
{head_extra}
<link rel="stylesheet" href="{root}assets/css/style.css">
<script>document.documentElement.className = 'js';</script>
<script type="application/ld+json">{ld}</script>
</head>
<body>
'''.format(title=e(title), desc=e(desc), url=url, name=e(NAME), site=SITE, root=root, head_extra=head_extra, ld=ld, head_first=head_first,
           noindex=NOINDEX if (PREVIEW or path == '404.html') else '', og_type=og_type, article_meta=article_meta)
    out = head + header(root, active) + '\n<main id="main">\n' + body(root) + '\n</main>\n' + footer(root) + '\n</body>\n</html>\n'
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full) or ROOT, exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(out)
    if sitemap:
        PAGES.append((url, priority, lastmod or LASTMOD))
    print('built', path, '| title', len(title), '| desc', len(desc))


# ---------- Components ----------

REVIEWS = {
    'mason-court': ('Sellers', 'Mason Court, Noosaville', 'Sonia and Carol Burke',
                    'A trustworthy, caring professional agent. Mandy is very personable and professional, with knowledge and experience. Mandy goes above and beyond, getting the best results possible. Highly recommend Mandy for either buying or selling a property.'),
    'azure-court-sellers': ('Sellers', 'Azure Court, Noosaville', 'John and Patricia Clark',
                            'Our initial enquiry was answered promptly and followed up with contact from Mandy. Mandy understands the market and clearly explained the marketing tools and her role as real estate agent to achieve the best outcome. We worked closely together to ensure our home was presented and marketed to reach the right buyers. We were delighted that our home sold from the first open home with Mandy achieving a purchase price we were delighted with, but also believe our home was worth. We would strongly recommend Mandy. Well done.'),
    'moorhen-place': ('Buyers', 'Moorhen Place, Noosaville', 'Tracey-Louise and Martin Campbell',
                      'We first met Mandy at an open home and loved her enthusiasm and passion for real estate and helping people find the right home. From there, we continued our journey with Mandy as we searched for our new home. She made the process seamless from start to finish. She was friendly, reliable, communicated so well throughout and always went the extra mile to make sure everything was taken care of. Mandy’s genuine care and dedication really stood out, and we would highly recommend her to anyone looking for an agent who truly values her clients.'),
    'azure-court-buyer': ('Buyer', 'Azure Court, Noosaville', 'Kathryn Gould',
                          'I recently bought my unit off Mandy and the whole process went very smoothly. She was very knowledgeable and any information I needed from the sellers about the property was followed up immediately and answered quickly. She communicated reasonable expectations to me and the seller, so the negotiations went smoothly. She checked in with me each step of the process to make sure I knew exactly what was happening, and that I was happy with it all, and didn’t have any concerns. I would quite happily use her again.'),
    'hilton-esplanade-sellers': ('Sellers', 'Hilton Esplanade, Tewantin', 'Name withheld at the owners’ request',
                                 'Mandy was a truly diligent and courteous real estate professional. She was always attentive to our needs, proactive in keeping us informed, and approached every step of the process with a positive attitude. We couldn’t be happier with her performance and would highly recommend her to anyone looking to buy or sell.'),
    'gibson-road': ('Buyers', 'Gibson Road, Noosaville', 'Mike and Kim Thomas',
                    'We would like to thank Mandy for her enthusiasm, caring and genuine concern for helping us to find our new home, having a deadline. She was amazing and we have sold some very nice homes over the years. We would recommend her to anyone looking to buy a home in Noosa.'),
    'hilton-esplanade-buyers': ('Buyers', 'Hilton Esplanade, Tewantin', 'Name withheld at the owners’ request',
                                'My wife and I have been lucky enough to be in a position to buy a property in Noosaville. By chance we met Mandy Arikan who, in our opinion, did an outstanding job, very professional in seeking out exactly what we wanted. Mandy went out of her way to communicate with us and we believe it was a win win for all parties involved. Thanks Mandy, it’s really appreciated.'),
}
REVIEW_ORDER = ['mason-court', 'azure-court-sellers', 'moorhen-place', 'azure-court-buyer', 'hilton-esplanade-sellers', 'gibson-road', 'hilton-esplanade-buyers']


def quote(key, cls='', anchor=False, reveal=True):
    tag, street, who, text = REVIEWS[key]
    c = ' '.join(x for x in ['quote', cls, 'reveal' if reveal else ''] if x)
    return ('<figure class="%s"%s><blockquote><p>%s</p></blockquote>'
            '<figcaption><span class="q-tag">%s, %s</span><b>%s</b></figcaption></figure>'
            % (c, ' id="%s"' % key if anchor else '', e(text), tag, e(street), e(who)))


def form(root, kind, fid):
    """kind: contact | appraisal | listing"""
    def field(name, label, typ='text', req=True, auto='', full=False, opt=''):
        i = '%s-%s' % (fid, name)
        r = ' required' if req else ''
        o = '' if req else ' <i>(optional)</i>'
        a = ' autocomplete="%s"' % auto if auto else ''
        if typ == 'textarea':
            ctl = '<textarea id="%s" name="%s" rows="5"%s aria-describedby="%s-err"></textarea>' % (i, name, r, i)
        elif typ == 'select':
            ctl = '<select id="%s" name="%s"%s aria-describedby="%s-err">%s</select>' % (i, name, r, i, opt)
        else:
            mode = ' inputmode="tel"' if typ == 'tel' else ''
            ctl = '<input id="%s" name="%s" type="%s"%s%s%s aria-describedby="%s-err">' % (i, name, typ, r, a, mode, i)
        return '<div class="field%s"><label for="%s">%s%s</label>%s<span class="err" id="%s-err" aria-live="polite"></span></div>' % (
            ' full' if full else '', i, label, o, ctl, i)

    f = [field('name', 'Name', auto='name'), field('phone', 'Phone', 'tel', auto='tel'), field('email', 'Email', 'email', auto='email')]
    if kind == 'contact':
        opts = '<option value="">Please choose</option>' + ''.join(
            '<option value="%s" data-key="%s">%s</option>' % (o, k, o) for k, o in [
                ('selling', 'Selling'), ('buying', 'Buying'), ('appraisal', 'Property appraisal'),
                ('kestrel', '9 Kestrel Crescent'), ('brief', 'Buyer brief'), ('other', 'Other')])
        f.append(field('interest', 'I am interested in', 'select', opt=opts))
        f.append(field('suburb', 'Suburb', req=False, auto='address-level2', full=True))
        f.append(field('message', 'Message', 'textarea', full=True))
        hidden, btn = '', 'Send message'
    elif kind == 'appraisal':
        f.append(field('suburb', 'Property suburb', auto='address-level2'))
        f.append(field('message', 'Tell us a little about your property', 'textarea', req=False, full=True))
        hidden, btn = '<input type="hidden" name="interest" value="Property appraisal">', 'Request an appraisal'
    else:
        f.append(field('message', 'Message', 'textarea', req=False, full=True))
        hidden, btn = '<input type="hidden" name="interest" value="9 Kestrel Crescent, Peregian Beach">', 'Send enquiry'
    return '''<!-- FORMSPREE: replace FORM_ID below with the real Formspree form ID at launch (see GO-LIVE.md) -->
<form class="form" action="https://formspree.io/f/{fsid}" method="POST" data-enquiry>
  <input type="hidden" name="_subject" value="Website enquiry, Olive &amp; Stone Property Noosa">
  {hidden}
  <div class="hp" aria-hidden="true"><label>Leave this field empty <input class="hp-input" type="text" name="_gotcha" tabindex="-1" autocomplete="off"></label></div>
  {fields}
  <div class="full">
    <button class="btn" type="submit">{btn}</button>
    <p class="form-note" style="margin-top:1.2em">Prefer email? Write to <a href="mailto:{email}">{email}</a> or call <a href="{tel}">{phone}</a>.</p>
  </div>
  <p class="form-status" role="status" tabindex="-1" hidden></p>
</form>'''.format(hidden=hidden, fields='\n  '.join(f), btn=btn, email=EMAIL, tel=TEL, phone=PHONE, fsid=FORMSPREE_ID)


def page_head(root, crumbs, label, h1, intro='', image=None, alt='', pano=False):
    media = ''
    if image:
        media = '<div class="page-head-media%s wrap">%s</div>' % (' pano' if pano else '', img(root, image, alt, sizes='(min-width: 1360px) 1240px, 94vw', lazy=False, default=1100))
    intro_html = '<div class="ph-intro">%s</div>' % intro if intro else ''
    return '''<section class="page-head">
  <div class="wrap">
    {crumbs}
    <div class="page-head-grid">
      <div class="ph-title"><span class="label">{label}</span><h1>{h1}</h1></div>
      {intro}
    </div>
  </div>
  {media}
</section>'''.format(crumbs=crumbs_html(root, crumbs), label=label, h1=h1, intro=intro_html, media=media)


def cta(root, label='Let’s talk property'):
    return '''<section class="section bg-olive cta">
  <div class="wrap">
    {branch}
    <div class="split" style="margin-top:clamp(40px,6vw,80px)">
      <div class="c-1-7 reveal">
        <span class="label">Considering a move?</span>
        <h2>Let’s start with <em>a conversation.</em></h2>
      </div>
      <div class="c-8-12 reveal">
        <p class="lede">No pressure. Just good advice, local knowledge and a genuine interest in what’s important to you and where life might take you next.</p>
        <div class="btn-row">
          <a class="btn" href="{root}contact.html">{label}</a>
          <a class="btn btn-ghost" href="{tel}">Call Mandy {phone}</a>
        </div>
      </div>
    </div>
  </div>
</section>'''.format(branch=BRANCH, root=root, label=label, tel=TEL, phone=PHONE)


def download(root, file, title, size):
    return ('<a class="download" href="%sassets/docs/%s" download>%s<span>%s<small>PDF, %s</small></span></a>'
            % (root, file, ICON['download'], title, size))
