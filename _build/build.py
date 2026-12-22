# -*- coding: utf-8 -*-
"""Generates the static pages. Usage: python3 _build/build.py  (run from the project root or anywhere)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import *  # noqa
import common
import pages_main as A
import pages_more as B
import pages_guides as G

page('index.html', 'Olive & Stone Property Noosa | Boutique Real Estate Agent',
     'Boutique real estate agent in Noosa. Mandy Arikan offers personal property sales and buyers agency across Noosa Heads, Noosaville, Tewantin and beyond.',
     A.home, active='index.html', head_extra=A.home_head(''), priority='1.0')
page('sell.html', 'Sell My House in Noosa | Olive & Stone Property Noosa',
     'Selling your Noosa property? Considered advice, tailored marketing and experienced negotiation from Mandy Arikan. Request a property appraisal today.',
     A.sell, active='sell.html', crumbs=[('index.html', 'Home'), ('sell.html', 'Selling')],
     head_extra=preload('', 'light-filled-living-room', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.9')
page('buy.html', 'Buyers Agent Noosa | Olive & Stone Property Noosa',
     'A personal buyers agent service in Noosa. Tailored property search, local knowledge and skilled negotiation, from your first brief through to settlement.',
     A.buy, active='buy.html', crumbs=[('index.html', 'Home'), ('buy.html', 'Buying')],
     head_extra=preload('', 'little-cove-noosa-through-trees', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.9')
page('properties.html', 'Noosa Property For Sale & Sold | Olive & Stone Property',
     'Property for sale with Olive & Stone Property Noosa, including 9 Kestrel Crescent, Peregian Beach, plus recent results in Noosaville and Tewantin.',
     B.properties, active='properties.html', crumbs=[('index.html', 'Home'), ('properties.html', 'Properties')],
     head_extra=preload('', 'sunshine-beach-from-noosa-national-park', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.8')
page(B.KESTREL, '9 Kestrel Crescent, Peregian Beach | Off-Market Listing',
     'Off-market opportunity: 585m² opposite Peregian Beach with direct beach access, bordering a protected koala sanctuary. Call Mandy on 0411 572 605.',
     B.kestrel, active='properties.html',
     crumbs=[('index.html', 'Home'), ('properties.html', 'Properties'), (B.KESTREL, '9 Kestrel Crescent, Peregian Beach')],
     schema=B.kestrel_schema(), priority='0.8')
page('about.html', 'Meet Mandy Arikan | Noosa Real Estate Agent',
     'Meet Mandy Arikan, founder of Olive & Stone Property Noosa. 35+ years in sales, 16 years living in Noosa and a qualified interior designer’s eye.',
     B.about, active='about.html', crumbs=[('index.html', 'Home'), ('about.html', 'Meet Mandy')], schema=B.about_schema(),
     head_extra=preload('', 'mandy-arikan-portrait', sizes='(min-width: 861px) 38vw, 92vw'), priority='0.8')
page('reviews.html', 'Client Reviews | Olive & Stone Property Noosa',
     'Read reviews from Noosaville and Tewantin sellers and buyers who worked with Mandy Arikan of Olive & Stone Property Noosa.',
     B.reviews, active='reviews.html', crumbs=[('index.html', 'Home'), ('reviews.html', 'Reviews')],
     head_extra=preload('', 'noosa-national-park-pandanus-coast', sizes='(min-width: 1360px) 1240px, 94vw'))
page('partners.html', 'Partners & Trusted Professionals | Olive & Stone Noosa',
     'The partners and trusted professionals Olive & Stone Property Noosa works with, from conveyancing and finance to compliance and off-market sales.',
     B.partners, active='partners.html', crumbs=[('index.html', 'Home'), ('partners.html', 'Partners')],
     head_extra=preload('', 'noosa-river-estuary-panorama', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.6')
page('contact.html', 'Property Appraisal Noosa | Contact Olive & Stone',
     'Request a property appraisal in Noosa or talk through your next move. Call Mandy Arikan on 0411 572 605 or send a message. No pressure.',
     B.contact, active='contact.html', crumbs=[('index.html', 'Home'), ('contact.html', 'Contact')],
     head_extra=preload('', 'cream-stone-soft-shadows', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.9')
page('guides.html', 'Property Guides for Noosa | Olive & Stone Property',
     'Practical Noosa property guides from Mandy Arikan covering off-market sales, buyers agency, preparing a home for sale and choosing the right suburb.',
     G.hub, active='guides.html', crumbs=[('index.html', 'Home'), ('guides.html', 'Guides')],
     schema=G.hub_schema(),
     head_extra=preload('', 'noosa-main-beach-aerial', sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.8')
for meta in G.ARTICLES:
    page(meta['path'], meta['title'], meta['desc'], G.BODIES[meta['slug']], active=meta['path'],
         crumbs=[('index.html', 'Home'), ('guides.html', 'Guides'), (meta['path'], meta['crumb'])],
         schema=G.article_schemas(meta), og_type='article',
         head_extra=preload('../', meta['image'], sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.7')
page('aml-ctf.html', 'AML/CTF Requirements | Olive & Stone Property Noosa',
     'How Anti-Money Laundering and Counter-Terrorism Financing (AML/CTF) requirements apply when you buy or sell property with Olive & Stone Property Noosa.',
     B.aml, crumbs=[('index.html', 'Home'), ('aml-ctf.html', 'AML/CTF Requirements')], schema=B.aml_schema(), priority='0.3')
page('privacy.html', 'Privacy Policy | Olive & Stone Property Noosa',
     'How Olive & Stone Property Noosa collects, uses, stores and manages personal information under the Privacy Act 1988 and Australian Privacy Principles.',
     B.privacy, crumbs=[('index.html', 'Home'), ('privacy.html', 'Privacy Policy')], priority='0.3')

SUB_DESC = {
    'noosa-heads': 'Selling or buying in Noosa Heads? Mandy Arikan of Olive & Stone Property Noosa offers a personal, considered service. Request a property appraisal.',
    'noosaville': 'Selling or buying in Noosaville? Read local reviews and results from Mandy Arikan of Olive & Stone Property Noosa, and request a property appraisal.',
    'tewantin': 'Selling or buying in Tewantin? Mandy Arikan of Olive & Stone Property Noosa has sold locally, including a $4.75M property. Request an appraisal.',
    'sunrise-beach': 'Selling or buying in Sunrise Beach? Olive & Stone Property Noosa offers personal sales, buyers agency and off-market options. Request an appraisal.',
    'peregian-beach': 'Selling or buying in Peregian Beach? See 9 Kestrel Crescent and off-market options with Mandy Arikan of Olive & Stone Property Noosa.',
}
for slug, name in SUBURBS:
    d = B.SUBURB[slug]
    path = 'suburbs/%s.html' % slug
    page(path, 'Real Estate Agent in %s | Olive & Stone Property' % name, SUB_DESC[slug], B.suburb(slug),
         crumbs=[('index.html', 'Home'), (path, name)],
         head_extra=preload('../', d['image'], sizes='(min-width: 1360px) 1240px, 94vw'), priority='0.7')

BASE = ("\n<script>(function(){if(location.protocol==='file:'){return;}var p=location.pathname.split('/');"
        "var b=/\\.github\\.io$/.test(location.hostname)&&p.length>2?'/'+p[1]+'/':'/';"
        "document.write('<base href=\"'+b+'\">');})();</script>")
page('404.html', 'Page Not Found | Olive & Stone Property Noosa',
     'The page you were looking for could not be found. Return to Olive & Stone Property Noosa, boutique real estate in Noosa.',
     B.notfound, sitemap=False, head_first=BASE)

with open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8') as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for url, pr, lastmod in common.PAGES:
        f.write('  <url><loc>%s</loc><lastmod>%s</lastmod><priority>%s</priority></url>\n' % (url, lastmod, pr))
    f.write('</urlset>\n')
with open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8') as f:
    f.write('User-agent: *\nAllow: /\n\nSitemap: %ssitemap.xml\n' % SITE)
print('pages:', len(common.PAGES) + 1)
