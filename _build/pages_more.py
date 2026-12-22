# -*- coding: utf-8 -*-
import re
from common import *  # noqa
from pages_main import SECRET_HOMES

KESTREL = 'properties/9-kestrel-crescent-peregian-beach.html'
RESULTS = [('Mason Court', 'Noosaville', 'mason-court'), ('Azure Court', 'Noosaville', 'azure-court-sellers'),
           ('Moorhen Place', 'Noosaville', 'moorhen-place'), ('Gibson Road', 'Noosaville', 'gibson-road'),
           ('Hilton Esplanade', 'Tewantin', 'hilton-esplanade-sellers')]


def results_html(root, suburb=None):
    rows = ''
    for street, sub, rid in RESULTS:
        if suburb and sub != suburb:
            continue
        rows += ('<li><span class="sold">Sold</span><span class="addr">%s<span>%s</span></span>'
                 '<a href="%sreviews.html#%s">Read the review<span class="sr"> for %s, %s</span></a></li>' % (street, sub, root, rid, street, sub))
    return '<ul class="results">%s</ul>' % rows


def listing_card(root):
    return '''<a class="listing-card reveal" href="{root}{k}">
      <figure class="figure lc-media framed">{img}</figure>
      <div class="lc-body">
        <span class="label">New off-market listing</span>
        <h3 style="font-size:clamp(2rem,3.6vw,3rem)">9 Kestrel Crescent, <em>Peregian Beach</em></h3>
        <p class="lede">A rare coastal opportunity in a tightly held Peregian Beach location.</p>
        <ul class="points"><li>Direct beach access</li><li>Borders a protected koala sanctuary</li><li>585m² allotment</li></ul>
        <span class="link">View the listing</span>
      </div>
    </a>'''.format(root=root, k=KESTREL,
                   img=img(root, 'for-sale-board', 'Olive & Stone Property For Sale board with Mandy Arikan’s name and phone number 0411 572 605', sizes='(min-width: 861px) 38vw, 440px'))


# ------------------------------------------------------------------ PROPERTIES
def properties(root):
    crumbs = [('index.html', 'Home'), ('properties.html', 'Properties')]
    return '''{head}

<section class="section" id="for-sale">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(32px,5vw,64px)"><div class="c-1-6 reveal"><span class="label">For sale</span><h2>Currently <em>available</em></h2></div></div>
    {card}
  </div>
</section>

<section class="section bg-ivory" id="recent-results">
  <div class="wrap split">
    <div class="c-1-4 sticky-col reveal">
      <span class="label">Recent results</span>
      <h2>Sold <em>by Mandy</em></h2>
      <p>Including the sale of a $4.75M property in Tewantin.</p>
    </div>
    <div class="c-6-12 reveal">{results}</div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="c-1-6 reveal">
      <span class="label">Before a property is publicly marketed</span>
      <h2>Off-market <em>opportunities</em></h2>
    </div>
    <div class="c-8-12 reveal">
      <p>Our Buyer Briefs provide an insight into the genuine property requirements of buyers we are currently working with. Your property may be just what someone is looking for.</p>
      <p><a class="link" href="{root}buy.html#buyer-briefs">Current buyer briefs</a></p>
      <p style="margin-top:1.6em">{sh}</p>
      <p><a class="link" href="{root}sell.html#off-market">How SecretHomes works</a></p>
      <p><a class="link" href="{root}guides/off-market-property-sales-noosa-peregian-beach.html">How off-market sales work in Noosa</a></p>
    </div>
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, 'For sale and recent results', 'Noosa Properties',
                       '<p>Property for sale with Olive &amp; Stone Property Noosa, and recent results achieved by Mandy Arikan across the Noosa region.</p>',
                       'sunshine-beach-from-noosa-national-park', 'Long surf beach and dunes on the Sunshine Coast, looking south from Noosa National Park'),
        card=listing_card(root), results=results_html(root), root=root, sh=SECRET_HOMES[0], cta=cta(root))


# ------------------------------------------------------------------ LISTING
def kestrel(root):
    crumbs = [('index.html', 'Home'), ('properties.html', 'Properties'), (KESTREL, '9 Kestrel Crescent, Peregian Beach')]
    sheet_d = MAN['9-kestrel-crescent-listing-sheet']
    sheet_set = ', '.join('%s %dw' % (src(root, '9-kestrel-crescent-listing-sheet', v[0]), v[0]) for v in sheet_d)
    return '''<section class="page-head">
  <div class="wrap">
    {crumbs}
    <div class="page-head-grid">
      <div class="ph-title">
        <span class="label">New off-market listing</span>
        <h1>9 Kestrel Crescent, <em>Peregian Beach</em></h1>
      </div>
      <div class="ph-intro"><p class="lede">An Exceptional Setting for Something Extraordinary</p></div>
    </div>
    <ul class="keyfacts">
      <li>Direct beach access</li>
      <li>Koala sanctuary at your back door</li>
      <li>Rolling waves minutes walk</li>
      <li>585m²</li>
      <li>Exceptional beachside position</li>
    </ul>
  </div>
</section>

<section class="section-tight" style="padding-top:0">
  <div class="wrap split">
    <div class="c-1-7 prose">
      <p class="lede">A rare coastal opportunity in a tightly held Peregian Beach location.</p>
      <p>Set on 585m², this property offers something truly special, direct beach access and a beautiful natural setting bordering a protected koala sanctuary.</p>
      <p>With an existing home offering flexible living, there is also exciting potential to renovate or redevelop and create your own coastal retreat (STCA).</p>
      <p>A unique opportunity to secure your place in one of Peregian Beach’s most desirable pockets.</p>

      <h2>Some locations are simply <em>irreplaceable</em></h2>
      <p>Set on a 585m² allotment directly opposite Peregian Beach, 9 Kestrel Crescent presents a rare opportunity to secure a highly sought-after piece of coastal land in an exceptional beachside position.</p>
      <p>One of only two properties in Kestrel Crescent offering direct access to Peregian Beach, this is a location with a very special point of difference.</p>
      <p>The protected Koala Sanctuary provides a natural green buffer between the property and the beach, preserving an important stretch of natural coastal landscape and adding to the unique appeal of this setting.</p>

      <h2>The Opportunity: Knock Down and Rebuild or Renovation</h2>
      <p>The true value of this offering lies in its extraordinary position and the opportunity to create something exceptional.</p>
      <p>For buyers with vision, a knock down and rebuild presents an exciting opportunity to create a distinctive architectural home, with the potential to explore an additional level and make the most of this exceptional coastal setting, subject to relevant planning and building approvals.</p>
      <p>Alternatively, a substantial renovation may appeal to those looking to transform the existing two-level residence.</p>
      <p>Whether you are a builder, developer, renovator or someone dreaming of creating a distinctive coastal home, this is an opportunity to secure a special piece of Peregian Beach and bring your vision to life.</p>

      <h2>The Existing Residence</h2>
      <p>The current two-level home offers a flexible layout, with separate living areas across both levels.</p>
      <h3>Upper level</h3>
      <ul>
        <li>Two bedrooms</li>
        <li>Main bathroom / ensuite, with dual access from the bedroom and living area</li>
        <li>Kitchen</li>
        <li>Lounge room</li>
        <li>Dining room</li>
        <li>Family room</li>
        <li>Balcony</li>
        <li>Generous storage area</li>
      </ul>
      <h3>Lower level</h3>
      <ul>
        <li>Separate living quarters</li>
        <li>One bedroom</li>
        <li>Ensuite bathroom</li>
        <li>Loungeroom</li>
        <li>Combined kitchen and laundry</li>
        <li>Balcony</li>
        <li>Access to the backyard</li>
        <li>Access to an oversized under-house workspace / storage room</li>
      </ul>
      <p>The existing layout offers flexibility, including the possibility of occupying one level while undertaking renovations to the other, subject to the nature of the works and any required approvals.</p>

      <h2>A Position Worth Securing</h2>
      <p>An engineered retaining wall is already in place at street level, with new drainage installed when the wall was constructed. The area is stabilised and provides access for demolition or renovation equipment.</p>
      <p>Opportunities to secure land in such a special beachside position are rarely available.</p>
      <p class="lede"><em>The land is special. The location is exceptional. The possibilities are yours to explore.</em></p>
    </div>

    <aside class="c-8-12 sticky-col">
      <div class="form-panel">
        <span class="label">Inspections</span>
        <p class="lede" style="margin-bottom:.6em">For further information or to arrange an inspection, contact Mandy.</p>
        <ul class="big-contact" style="margin-block:.4em 1em"><li><a href="{tel}">{phone}</a></li></ul>
        <div class="btn-row" style="margin-top:0">
          <a class="btn" href="#enquire">Arrange an inspection</a>
        </div>
        <ul class="contact-lines">
          <li><span>Agent</span> Mandy Arikan</li>
          <li><span>Land</span> 585m²</li>
          <li><span>Status</span> Off-market</li>
        </ul>
      </div>
      <figure class="figure" style="margin-top:28px;max-width:320px">{board}</figure>
    </aside>
  </div>
</section>

<section class="section bg-ivory" id="listing-sheet">
  <div class="wrap split">
    <div class="c-1-4 reveal">
      <span class="label">Listing sheet</span>
      <h2>The property <em>sheet</em></h2>
      <p>The original listing sheet prepared by Olive &amp; Stone Property Noosa. Scroll within the frame to read it, or open it at full size.</p>
      <p class="cap">The photograph at the top of the sheet is a lifestyle image for illustrative purposes only, not an actual photograph of the property or its outlook.</p>
    </div>
    <div class="c-6-12 reveal">
      <div class="sheet">
        <div class="sheet-scroll" tabindex="0" role="region" aria-label="9 Kestrel Crescent listing sheet">
          <picture>
            <source media="(max-width: 700px)" srcset="{phone_src}" width="720" height="3583">
            <img src="{sheet_src}" srcset="{sheet_set}" sizes="(min-width: 861px) 56vw, 92vw" width="900" height="2307" loading="lazy" decoding="async"
              alt="Listing sheet for 9 Kestrel Crescent, Peregian Beach: an off-market opportunity on 585m² with direct beach access, bordering a koala sanctuary. The full text is reproduced on this page.">
          </picture>
        </div>
        <div class="sheet-bar"><span>Listing sheet, 9 Kestrel Crescent</span><a href="{sheet_full}" target="_blank" rel="noopener">Open at full size</a></div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="enquire">
  <div class="wrap split">
    <div class="c-1-5 reveal">
      <span class="label">Enquire</span>
      <h2>Arrange <em>an inspection</em></h2>
      <p>For further information or to arrange an inspection, contact Mandy on <a href="{tel}">{phone}</a>, or send your details and she will receive your enquiry directly.</p>
      <p><a class="link" href="{root}properties.html">Back to all properties</a></p>
    </div>
    <div class="c-6-12 reveal"><div class="form-panel">{form}</div></div>
  </div>
</section>'''.format(
        crumbs=crumbs_html(root, crumbs), tel=TEL, phone=PHONE, root=root,
        board=img(root, 'for-sale-board', 'Olive & Stone Property For Sale board', sizes='320px', default=420),
        phone_src=src(root, '9-kestrel-crescent-listing-sheet-phone', 720),
        sheet_src=src(root, '9-kestrel-crescent-listing-sheet', 900), sheet_set=sheet_set,
        sheet_full=src(root, '9-kestrel-crescent-listing-sheet', 1400),
        form=form(root, 'listing', 'kc'))


def kestrel_schema():
    url = SITE + KESTREL
    return [{
        '@type': 'RealEstateListing', '@id': url + '#listing', 'url': url,
        'name': '9 Kestrel Crescent, Peregian Beach',
        'description': 'Off-market opportunity. A 585m² allotment directly opposite Peregian Beach with direct beach access, bordering a protected koala sanctuary, with an existing two-level residence.',
        'image': SITE + 'assets/img/9-kestrel-crescent-listing-sheet-1400.webp',
        'provider': {'@id': SITE + '#agency'},
        'mainEntity': {
            '@type': 'Residence', 'name': '9 Kestrel Crescent, Peregian Beach',
            'address': {'@type': 'PostalAddress', 'streetAddress': '9 Kestrel Crescent', 'addressLocality': 'Peregian Beach',
                        'addressRegion': 'QLD', 'addressCountry': 'AU'},
            'additionalProperty': [{'@type': 'PropertyValue', 'name': 'Land size', 'value': 585, 'unitCode': 'MTK'}],
        },
    }]


# ------------------------------------------------------------------ ABOUT
STORY = [
    'I started Olive &amp; Stone Property Noosa with a simple belief: great real estate service starts with genuinely understanding people.',
    'I wanted to offer something a little different, a more personal approach where clients feel listened to, well informed and supported, with direct access to experienced advice and someone genuinely invested in their outcome.',
    'For me, every property and every client is different. Taking the time to understand individual priorities, providing honest advice and being personally involved from the first conversation through to settlement is what I believe great service should look like.',
    'With 35+ years in the sales industry, including senior national and international sales and training roles, I bring extensive experience in communication, strategy and negotiation. As a qualified interior designer, I also bring a designer’s eye and an appreciation for thoughtful presentation, having styled numerous homes for sale and Airbnb properties.',
    'Having called Noosa home for 16 years, I have developed a genuine appreciation for the lifestyle, community and unique property market that make this region so special. I’m proud of the results I’ve achieved locally, including the sale of a $4.75M property in Tewantin.',
    'I understand that buying or selling a home is about so much more than property. It’s about people, lifestyle, opportunity and the next chapter. I’m proud to call Noosa home and passionate about helping others make their next property move.',
    'Please consider Olive &amp; Stone Property Noosa for your next chapter.',
]


def about(root):
    crumbs = [('index.html', 'Home'), ('about.html', 'Meet Mandy')]
    story = '<p class="lede">%s</p>' % STORY[0] + ''.join('<p>%s</p>' % p for p in STORY[1:-1]) + '<p class="lede"><em>%s</em></p>' % STORY[-1]
    return '''<section class="page-head">
  <div class="wrap">
    {crumbs}
    <div class="split align-end">
      <div class="c-1-6">
        <span class="label">Founder and licensed agent</span>
        <h1>Meet Mandy Arikan</h1>
        <p class="lede" style="margin-top:.4em">Passionate. Experienced. <em>Genuine.</em></p>
        <ul class="points" style="margin-top:2.2em">
          <li>35+ years in the sales industry</li>
          <li>16 years living in Noosa</li>
          <li>Qualified interior designer</li>
          <li>Property Sales and Buyers Agency</li>
        </ul>
      </div>
      <figure class="figure c-8-12 ratio-34 framed">{portrait}</figure>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="c-1-4 sticky-col reveal">
      <span class="label">In Mandy’s words</span>
      <h2>Her <em>story</em></h2>
    </div>
    <div class="c-6-12 stack reveal">
      {story}
      <p style="padding-top:1em">{sig}</p>
    </div>
  </div>
</section>

<section class="section bg-ivory">
  <div class="wrap split align-center">
    <figure class="figure c-1-5 ratio-45 framed-r reveal">{palms}</figure>
    <div class="c-7-12 reveal">
      <span class="label">Community</span>
      <h2>Noosa is more than <em>a place to live</em></h2>
      <p class="body-l">Noosa is more than a place to live, it’s a community shaped by its people, local businesses and the lifestyle we all enjoy. At Olive &amp; Stone Property Noosa, we value building genuine relationships, sharing local knowledge and celebrating everything that makes our region unique.</p>
      <div class="btn-row">
        <a class="btn btn-ghost" href="{root}partners.html">Partners and trusted professionals</a>
        <a class="btn btn-ghost" href="{root}reviews.html">Client reviews</a>
      </div>
    </div>
  </div>
</section>

{cta}'''.format(
        crumbs=crumbs_html(root, crumbs), root=root, story=story, cta=cta(root),
        portrait=img(root, 'mandy-arikan-portrait', 'Mandy Arikan, founder and licensed real estate agent at Olive & Stone Property Noosa', sizes='(min-width: 861px) 38vw, 92vw', lazy=False, default=720),
        sig=img(root, 'mandy-arikan-signature', 'Mandy Arikan, Licensed Real Estate Agent', sizes='320px', default=480, extra='style="width:min(320px,80%)"'),
        palms=img(root, 'noosa-main-beach-boardwalk-palms', 'Palm trees along the beachfront boardwalk at Noosa Main Beach', sizes='(min-width: 861px) 38vw, 92vw', widths=[480, 800]))


def about_schema():
    return [{'@type': 'Person', '@id': SITE + 'about.html#mandy', 'name': 'Mandy Arikan',
             'jobTitle': 'Founder and licensed real estate agent', 'worksFor': {'@id': SITE + '#agency'},
             'url': SITE + 'about.html', 'image': SITE + 'assets/img/mandy-arikan-portrait-1088.webp',
             'telephone': '+61411572605', 'email': EMAIL,
             'knowsAbout': ['Property sales', 'Buyers agency', 'Interior design', 'Noosa property market'],
             'homeLocation': {'@type': 'Place', 'name': 'Noosa, Queensland, Australia'}}]


# ------------------------------------------------------------------ REVIEWS
def reviews(root):
    crumbs = [('index.html', 'Home'), ('reviews.html', 'Reviews')]
    quotes = ''.join(quote(k, 'quote-xl' if i in (0, 4) else '', anchor=True) for i, k in enumerate(REVIEW_ORDER))
    return '''{head}

<section class="section">
  <div class="wrap split">
    <div class="c-1-7 reveal">
      <p class="lede">At Olive &amp; Stone Property Noosa, we believe every property journey deserves <em>a personal approach, open communication and considered advice.</em></p>
    </div>
    <div class="c-8-12 reveal">
      <p>We are genuinely grateful to everyone who has taken the time to share their experience and contribute a review. Building relationships based on trust, understanding and genuine connections is at the heart of what we do.</p>
    </div>
  </div>
</section>

<section class="section-tight bg-ivory">
  <div class="wrap">
    {branch}
    <div class="review-list" style="margin-top:clamp(48px,7vw,96px)">{quotes}</div>
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, 'Client reviews', 'Reviews',
                       '<p>Seven reviews from sellers and buyers in Noosaville and Tewantin, shared in full.</p>',
                       'noosa-national-park-pandanus-coast', 'Pandanus trees over the rocky shoreline and blue water at Noosa National Park'),
        branch=BRANCH, quotes=quotes, cta=cta(root))


# ------------------------------------------------------------------ PARTNERS
def partner(root, name, role, body, lines, url, link_label, image, alt, kind='', downloads='', pid=''):
    ls = ''.join('<li><span>%s</span> %s</li>' % l for l in lines)
    return '''<article class="partner"{pid}>
      <div class="partner-media {kind} reveal">{img}</div>
      <div class="partner-body reveal">
        <h3>{name}</h3>
        <p class="role">{role}</p>
        {body}
        {dl}
        {lines}
        <p style="margin-top:1.4em"><a class="link" href="{url}" target="_blank" rel="noopener">{label}<span class="sr"> (opens in a new tab)</span></a></p>
      </div>
    </article>'''.format(pid=' id="%s"' % pid if pid else '', kind=kind, name=name, role=role, body=body, url=url, label=link_label,
                         img=img(root, image, alt, sizes='(min-width: 861px) 30vw, 340px', default=360),
                         dl='<div class="downloads">%s</div>' % downloads if downloads else '',
                         lines='<ul class="contact-lines">%s</ul>' % ls if ls else '')


def tel_link(display, number):
    return '<a href="tel:%s">%s</a>' % (number, display)


def mail_link(addr):
    return '<a href="mailto:%s">%s</a>' % (addr, addr)


def partners(root):
    crumbs = [('index.html', 'Home'), ('partners.html', 'Partners')]
    ours = partner(root, 'The Agency Portal', 'From Listing through to Settlement',
                   '<p>Owned by Riverstone Partners, a law firm specialising in the real estate sector.</p>'
                   '<ul class="ticks"><li>Trust account processes are structured and controlled.</li>'
                   '<li>AML requirements are embedded directly into the transaction flow.</li>'
                   '<li>Security and governance are foundational.</li>'
                   '<li>Less cost through fewer platforms, fewer errors and fewer delays.</li>'
                   '<li>Reduced risk as trust account handling and AML obligations are built into the workflow.</li></ul>',
                   [], 'https://theagencyportal.com.au/', 'Visit The Agency Portal',
                   'partner-the-agency-portal', 'The Agency Portal logo', 'logo',
                   download(root, 'the-agency-portal-salefunder-vendor-paid-marketing.pdf', 'Vendor Paid Marketing, SaleFunder brochure', '430 KB') +
                   download(root, 'the-agency-portal-settlements.pdf', 'Settlements brochure', '125 KB'), pid='the-agency-portal')
    ours += partner(root, 'SecretHomes', 'Private property matching platform',
                    ''.join('<p>%s</p>' % p for p in SECRET_HOMES) + '<p class="lede">Human First. Always.</p>',
                    [('Territory', 'Noosa Heads, Sunrise Beach and Peregian Beach')],
                    'https://app.secrethomes.co/', 'Visit SecretHomes',
                    'partner-secrethomes', 'SecretHomes graphic reading: A new way to explore what’s possible. Property starts with people.', '', pid='secrethomes')
    ours += partner(root, 'Creation Homes', 'Off-the-Plan Sales and Knockdown Rebuilds',
                    '<p>With more than 10 years of experience in the real estate industry, Catherine brings specialist knowledge in off-the-plan developments and Knockdown Rebuilds (KDRB) across the Sunshine Coast.</p>',
                    [('Contact', 'Catherine Silveri'), ('Phone', tel_link('0435 803 337', '+61435803337')), ('Email', mail_link('csilveri@creationhomes.com.au'))],
                    'https://qld.creationhomes.com.au/', 'Visit Creation Homes',
                    'partner-catherine-silveri-creation-homes', 'Catherine Silveri of Creation Homes', 'portrait', pid='creation-homes')
    pros = partner(root, 'bytherules', 'Conveyancing',
                   '<p>Ranked #1 by PEXA on settlement volumes for the last 7 years. Incredibly easy. Legally strong.</p>',
                   [('Contact', 'Melanie and her team in Noosa'), ('Phone', tel_link('1300 22 33 44', '1300223344')), ('Email', mail_link('enquiries@bytherules.com.au'))],
                   'https://www.bytherules.com.au/conveyancing-nsw-qld', 'Visit bytherules',
                   'partner-bytherules', 'Melanie of bytherules conveyancing, pictured in front of a Noosa beach', 'portrait', pid='bytherules')
    pros += partner(root, 'The Broker Society', 'Mortgage Broking',
                    '<p>Kate holds the MFPA qualification and has been recognised nationally by the MFAA. A Sunshine Coast mortgage broker with 20 years’ experience.</p>',
                    [('Contact', 'Kate and her team in Noosaville'), ('Phone', tel_link('0418 828 766', '+61418828766')), ('Email', mail_link('kate@thebrokersociety.com.au'))],
                    'https://www.thebrokersociety.com.au/', 'Visit The Broker Society',
                    'partner-the-broker-society', 'Kate of The Broker Society', 'portrait', pid='the-broker-society')
    pros += partner(root, 'Property Disclosure Qld', 'Seller Disclosure and Body Corporate Services',
                    '<p>Seller disclosures and body corporate services for the QLD market.</p>'
                    '<ul class="ticks"><li>Fully compliant</li><li>Simple and quick process</li><li>Regular updates</li><li>Electronic signing</li></ul>',
                    [('Contact', 'Helen'), ('Phone', tel_link('0425 777 485', '+61425777485')), ('Email', mail_link('helen@propertydisclosureqld.com.au'))],
                    'https://propertydisclosureqld.com.au/home', 'Visit Property Disclosure Qld',
                    'partner-property-disclosure-qld', 'Property Disclosure QLD logo', 'logo', pid='property-disclosure-qld')
    pros += partner(root, 'noosaelectric.co', 'Smoke Alarm Compliance and Electrical',
                    '<p class="callout">“From January 1 2027, every existing home, townhouse and unit in Queensland must have interconnecting photoelectric smoke alarms in every bedroom, in the hallways connecting bedrooms to the rest of the dwelling, and on every storey.”</p>'
                    '<p>A local team of 23 based in Noosaville covering electrical, air conditioning, appliances, solar and battery.</p>',
                    [('Contact', 'Carly and Jenn'), ('Phone', tel_link('(07) 5449 7133', '+61754497133')), ('Email', mail_link('service@noosaelectric.co'))],
                    'https://noosaelectric.co/smoke-alarm-compliance-check/', 'Smoke alarm compliance check',
                    'partner-noosaelectric', 'A noosaelectric.co service van parked in a Noosa street', 'portrait', pid='noosaelectric')
    pros += partner(root, 'CLEARSAFE Pool Inspections', 'Pool Safety Certification',
                    '<p>Operated by Matthew, a QBCC-licensed Pool Safety Certifier (Licence No. PS15640471).</p>',
                    [('Contact', 'Matthew'), ('Phone', tel_link('0468 947 771', '+61468947771')), ('Email', mail_link('matthew@clearsafepoolinspections.com.au'))],
                    'https://clearsafepoolinspections.com.au/', 'Visit CLEARSAFE Pool Inspections',
                    'partner-clearsafe-pool-inspections', 'CLEARSAFE Pool Inspections business card for Matthew, Pool Safety Certifier, QBCC licensed PS15640471', '', pid='clearsafe')
    return '''{head}

<section class="section" id="our-partners" style="padding-bottom:calc(var(--section) * .4)">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(28px,4vw,52px)">
      <div class="c-1-6 reveal"><span class="label">Who we work with</span><h2>Our <em>Partners</em></h2></div>
    </div>
    {ours}
  </div>
</section>

<section class="section bg-ivory" id="trusted-professionals">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(28px,4vw,52px)">
      <div class="c-1-6 reveal"><span class="label">Around your sale or purchase</span><h2>Trusted <em>Professionals</em></h2></div>
      <div class="c-8-12 reveal"><p class="body-l">Selling a property often involves more than just finding a buyer. Having the right people around you can make all the difference.</p></div>
    </div>
    {pros}
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, 'Partners and trusted professionals', 'Partners &amp; Trusted Professionals',
                       '<p>We believe the best results come from great relationships. At Olive &amp; Stone, we value our local community and work with carefully selected professionals, both locally and beyond, who share our values and complement our approach to real estate.</p>',
                       'noosa-river-estuary-panorama', 'Panorama of the Noosa River estuary and the town below, seen from a hilltop lookout', pano=True),
        ours=ours, pros=pros, cta=cta(root))


# ------------------------------------------------------------------ CONTACT
def contact(root):
    crumbs = [('index.html', 'Home'), ('contact.html', 'Contact')]
    areas = ''.join('<li><a href="%ssuburbs/%s.html">%s</a></li>' % (root, s, n) for s, n in SUBURBS)
    return '''{head}

<section class="section">
  <div class="wrap split">
    <div class="c-1-5 reveal">
      <span class="label">Speak with Mandy</span>
      <ul class="big-contact">
        <li><a href="{tel}">{phone}</a></li>
        <li class="email"><a href="mailto:{email}">{email}</a></li>
      </ul>
      <p>Mandy Arikan, founder and licensed agent.<br>Property Sales and Buyers Agency.</p>

      <span class="label" style="margin-top:2.6em">Service area</span>
      <p>The Noosa region, Queensland.</p>
      <ul class="area-list">{areas}</ul>

      <span class="label" style="margin-top:2.6em">Follow</span>
      <ul class="social">
        <li><a href="{fb}" target="_blank" rel="noopener">{ifb} Facebook</a></li>
        <li><a href="{ig}" target="_blank" rel="noopener">{iig} Instagram</a></li>
      </ul>
      <p class="muted" style="margin-top:2em">ABN {abn}</p>
    </div>
    <div class="c-6-12 reveal" id="enquiry">
      <div class="form-panel">
        <h2 style="font-size:clamp(1.8rem,3vw,2.4rem)">Send <em>a message</em></h2>
        {form}
      </div>
    </div>
  </div>
</section>

<section class="section-tight bg-ivory">
  <div class="wrap split align-center">
    <div class="c-1-4 reveal">
      <span class="label">Where we work</span>
      <h2>The Noosa <em>region</em></h2>
      <p>Noosa Heads, Noosaville, Tewantin, Sunrise Beach and Peregian Beach.</p>
      <figure class="figure ratio-32" style="margin-top:1.8em">{olive}</figure>
    </div>
    <div class="c-6-12 reveal">
      <div class="map">
        <iframe title="Map of the Noosa region, Queensland" loading="lazy" referrerpolicy="no-referrer-when-downgrade"
          src="https://www.google.com/maps?ll=-26.4300,153.0700&amp;z=11&amp;output=embed"></iframe>
      </div>
    </div>
  </div>
</section>'''.format(
        head=page_head(root, crumbs, 'Contact', 'Let’s Talk Property',
                       '<p><strong>Considering a move?</strong> Let’s start with a conversation. No pressure. Just good advice, local knowledge and a genuine interest in what’s important to you and where life might take you next.</p>',
                       'cream-stone-soft-shadows', 'Cream stone surface with soft leaf shadows falling across it', pano=True),
        tel=TEL, phone=PHONE, email=EMAIL, areas=areas, fb=FB, ig=IG, ifb=ICON['facebook'], iig=ICON['instagram'], abn=ABN,
        form=form(root, 'contact', 'ct'),
        olive=img(root, 'olive-branch', 'Olive branch against a pale background', sizes='(min-width: 861px) 28vw, 92vw', default=640))


# ------------------------------------------------------------------ LEGAL (verbatim from her live site)
def parse_legal(name):
    raw = open(os.path.join(ROOT, '_build', 'content', name), encoding='utf-8').read()
    items, cur = [], None
    for line in raw.split('\n'):
        m = re.match(r'^\[(h1|h2|li|p|---)\] ?(.*)$', line)
        if m:
            cur = [m.group(1), m.group(2)]
            items.append(cur)
        elif cur is not None:
            cur[1] += '\n' + line
    out = []
    for tag, text in items:
        text = text.replace('\u200b', '').replace('\xa0', ' ').strip()
        if tag == '---' or not text:
            continue
        blocks = [b.strip() for b in re.split(r'\n\s*\n', text) if b.strip()]
        for b in blocks:
            out.append((tag, re.sub(r'\s*\n\s*', ' ', b)))
    return out


def legal_inline(t):
    t = re.sub(r'<a (mailto:[^>]+|https?://[^>]+)>(.*?)</a>', lambda m: '\x00%s\x01%s\x02' % (m.group(1), m.group(2)), t)
    t = e(t, quote=False)
    return t.replace('\x00', '<a href="').replace('\x01', '">').replace('\x02', '</a>')


def render_legal(items, headings, skip, faq_start=None, faq_qs=()):
    body, faq, in_list, in_faq, q = [], [], False, False, None

    def close_list():
        nonlocal in_list
        if in_list:
            (faq[-1][1] if (in_faq and faq) else body).append('</ul>')
            in_list = False
    for tag, text in items:
        if text in skip:
            continue
        if faq_start and text == faq_start:
            close_list(); in_faq = True
            continue
        target = faq[-1][1] if (in_faq and faq) else body
        if in_faq and text in faq_qs:
            close_list(); faq.append((text, []))
            continue
        if tag == 'li':
            if not in_list:
                target.append('<ul>'); in_list = True
            target.append('<li>%s</li>' % legal_inline(text))
            continue
        close_list()
        if text in headings or re.match(r'^\d+\. ', text):
            target.append('<h2>%s</h2>' % legal_inline(text))
        else:
            target.append('<p>%s</p>' % legal_inline(text))
    close_list()
    return '\n'.join(body), faq


AML_H = ['Why is this information required?', 'What information might we need?', 'Buying or selling through a company, trust or other entity.',
         'Does this apply to buyers and sellers?', 'When will identification be required?', 'Your Privacy and Personal Information']
AML_Q = ['Why do I need to provide identification when buying or selling property?', 'What identification documents might I need?',
         'I\'ve bought or sold property before. Do I need to complete the checks again?']
AML_SKIP = ['AML/CTF Requirements', 'Anti-Money Laundering & Counter-Terrorism Financing (AML/CTF)',
            'Helping protect the integrity of Australian property transactions', '© 2026 Olive & Stone Property Noosa. All rights reserved.']


def _aml():
    items = [(t, re.sub(r'  +', ' ', x)) for t, x in parse_legal('aml.txt')]
    return render_legal(items, AML_H, AML_SKIP, 'Frequently Asked Questions -', AML_Q)


def aml(root):
    crumbs = [('index.html', 'Home'), ('aml-ctf.html', 'AML/CTF Requirements')]
    body, faq = _aml()
    assert len(faq) == 3, faq
    faq_html = ''.join('<details><summary>%s</summary><div class="faq-a">%s</div></details>' % (legal_inline(q), '\n'.join(a)) for q, a in faq)
    return '''{head}
<section class="section-tight">
  <div class="wrap">
    <div class="legal">
      {body}
      <h2 id="faq">Frequently Asked Questions</h2>
      <div class="faq">{faq}</div>
      <div class="signoff"><p>Questions about these requirements? Contact Mandy on <a href="{tel}">{phone}</a> or <a href="mailto:{email}">{email}</a>. See also our <a href="{root}privacy.html">Privacy Policy</a>.</p></div>
    </div>
  </div>
</section>'''.format(head=page_head(root, crumbs, 'AML/CTF Requirements', 'Anti-Money Laundering &amp; Counter-Terrorism Financing (AML/CTF)',
                                    '<p class="body-l">Helping protect the integrity of Australian property transactions</p>'),
                     body=body, faq=faq_html, tel=TEL, phone=PHONE, email=EMAIL, root=root)


def aml_schema():
    body, faq = _aml()
    strip = lambda h: re.sub(r'\s+', ' ', html.unescape(re.sub(r'<[^>]+>', ' ', h))).strip()
    return [{'@type': 'FAQPage', '@id': SITE + 'aml-ctf.html#faq', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': strip(' '.join(a))}} for q, a in faq]}]


PRIV_SKIP = ['Privacy Policy', 'Olive & Stone Property Noosa', 'Last updated: 2 December 2026', '© 2026 Olive & Stone Property Noosa. All rights reserved.']


def privacy(root):
    crumbs = [('index.html', 'Home'), ('privacy.html', 'Privacy Policy')]
    body, _ = render_legal(parse_legal('privacy.txt'), [], PRIV_SKIP)
    assert body.count('<h2>') == 14, body.count('<h2>')
    return '''{head}
<section class="section-tight">
  <div class="wrap">
    <div class="legal">
      {body}
      <div class="signoff"><p>Privacy Policy</p><p>Olive &amp; Stone Property Noosa</p><p>Last updated: 2 December 2026</p></div>
    </div>
  </div>
</section>'''.format(head=page_head(root, crumbs, 'Privacy', 'Privacy Policy', '<p>Last updated: 2 December 2026</p>'), body=body)


# ------------------------------------------------------------------ SUBURBS
SH_NOTE = ('Olive &amp; Stone Property Noosa is the SecretHomes Territory Growth Partner for %s. SecretHomes connects homeowners who may be open to exploring '
           'their options with buyers looking for homes like theirs, without the property needing to be publicly listed. Your address and identity are not shown '
           'to buyers, and nothing progresses without your consent.')
SUBURB = {
    'noosa-heads': dict(
        name='Noosa Heads', image='noosa-main-beach-aerial', alt='Aerial view of swimmers and paddleboarders in the clear water off Noosa Main Beach',
        intro=['Noosa Heads is where most people first fall for this part of the coast. Hastings Street and Main Beach sit side by side, Noosa National Park begins where the road ends, and the sheltered water of Laguna Bay is rarely far from view. It is the best-known corner of the Noosa region, and for many people the lifestyle here is the reason for the move.',
               'Homes here range from apartments a short walk from the beach to houses on the hill and along the waterways of Noosa Sound. Each one asks for a different conversation, which is why we take the time to understand a property before recommending an approach, rather than working from a one-size-fits-all plan.'],
        sell='If you are thinking of selling in Noosa Heads, we start by listening. We take the time to understand your property, your objectives and the market before recommending the right approach, then develop a tailored marketing and presentation strategy around what makes your home individual. Mandy is a qualified interior designer, so advice on presentation is part of the service.',
        buy='For buyers, we offer a personal buyers agent service. That means understanding your brief, identifying on-market and off-market opportunities, providing considered feedback and local market insight, and representing your interests through negotiation and on to settlement.',
        secret=True, reviews=[], results=None, listing=False, brief=False),
    'noosaville': dict(
        name='Noosaville', image='noosaville-noosa-river-aerial', alt='Aerial view of the Noosa River at Noosaville with boats at anchor',
        intro=['Noosaville follows the Noosa River, and life here tends to follow it too. Gympie Terrace runs along the foreshore with its parks, jetties and places to eat, and the day often ends with people gathered by the water as the sun goes down. It has a relaxed village feel, with paths along the river for walking and riding.',
               'Several of the clients who have reviewed us bought or sold in Noosaville. Mandy has helped sellers and buyers in Mason Court, Azure Court, Moorhen Place and Gibson Road, and their words are shared below.'],
        sell='Selling in Noosaville starts with a conversation about what matters to you. From your initial property appraisal and advice on preparing your home for sale, through to tailored marketing, buyer engagement and experienced negotiation, we remain personally invested in achieving the best possible outcome.',
        buy='If you are looking to buy in Noosaville, we take the time to understand your lifestyle, property requirements, budget and future plans, then create a tailored search around what matters most to you, including on-market and off-market opportunities.',
        secret=False, reviews=['mason-court', 'azure-court-sellers', 'moorhen-place', 'gibson-road'], results='Noosaville', listing=False, brief=False),
    'tewantin': dict(
        name='Tewantin', image='noosa-river-mouth-aerial', alt='Aerial view of the Noosa River, its sandbars and green riverbanks',
        intro=['Tewantin sits on the Noosa River a little upstream from Noosaville, and it has kept the feel of a town in its own right. There is a main street, a marina on the water and the ferry across to Noosa North Shore. Many of its streets are leafy and established, and the pace is noticeably gentle.',
               'Mandy’s local results include the sale of a $4.75M property in Tewantin, and she has worked with both sellers and buyers on Hilton Esplanade. Their reviews are shared below.'],
        sell='If you are considering selling in Tewantin, we take the time to understand your property, your objectives and the market before recommending the right approach. No two properties are the same, so we develop tailored marketing and presentation strategies that highlight your property’s individual qualities and attract the right buyers.',
        buy='For buyers, we offer a personal, considered approach: identifying opportunities that align with your needs and guiding you through the process with experienced advice, local knowledge and skilled negotiation, from the initial search through to settlement.',
        secret=False, reviews=['hilton-esplanade-sellers', 'hilton-esplanade-buyers'], results='Tewantin', listing=False, brief=False),
    'sunrise-beach': dict(
        name='Sunrise Beach', image='sunrise-beach-dunes-and-ocean', alt='View over the dunes, sand and ocean above Sunrise Beach',
        intro=['Sunrise Beach lies just south of Noosa Heads and Sunshine Beach, along an open stretch of surf coast backed by dunes. It is a residential suburb first and foremost: quieter streets, the sound of the ocean and the beach within easy reach.',
               'People who choose to live here tend to value that sense of space and calm, while still being a short drive from Noosa Junction and Hastings Street. Sunrise Beach is also one of the three suburbs where we are the SecretHomes Territory Growth Partner, and one of the preferred locations in our current buyer brief.'],
        sell='If you are thinking of selling in Sunrise Beach, we begin by understanding what matters most to you. We take the time to understand your property, your objectives and the market before recommending the right approach, with tailored marketing and presentation designed around your home. Mandy is a qualified interior designer, so advice on presentation is part of the service.',
        buy='For buyers, we take the time to understand your brief, source suitable properties, including on-market and off-market opportunities, and represent your interests during negotiations and through to settlement.',
        secret=True, reviews=[], results=None, listing=False, brief=True),
    'peregian-beach': dict(
        name='Peregian Beach', image='sunshine-beach-from-noosa-national-park', alt='Long surf beach and dunes on the Sunshine Coast, looking south from Noosa National Park',
        intro=['Peregian Beach sits between Noosa and Coolum, with a village square at its heart, a long beach across the road and protected coastal bushland close by. It has a relaxed, unhurried village feel.',
               'It is also where our current off-market listing is: 9 Kestrel Crescent, a 585m² allotment with direct beach access that borders a protected koala sanctuary. Whether you are selling or hoping to buy here, we believe a considered approach matters.'],
        sell='If you are considering selling in Peregian Beach, we take the time to understand your property, your objectives and the market before recommending the right approach. We develop tailored marketing and presentation strategies that highlight your property’s individual qualities, attract the right buyers and position it to stand out in the market.',
        buy='For buyers, we offer a personal buyers agent service: understanding your brief, identifying on-market and off-market opportunities, and guiding you through assessment, negotiation and settlement with experienced advice and local knowledge.',
        secret=True, reviews=[], results=None, listing=True, brief=True),
}


def suburb_guides(root, slug):
    links = [
        ('guides/peregian-beach-vs-sunrise-beach-vs-tewantin.html', 'Choosing the right Noosa suburb'),
        ('guides/buyers-agent-noosa.html', 'Do you need a buyers agent in Noosa?'),
        ('guides/preparing-noosa-home-for-sale.html', 'Preparing a Noosa home for sale'),
    ]
    if slug in ('peregian-beach', 'sunrise-beach', 'noosa-heads'):
        links.insert(0, ('guides/off-market-property-sales-noosa-peregian-beach.html', 'How off-market sales work in Noosa'))
    items = ''.join('<li><a href="%s%s">%s</a></li>' % (root, href, label) for href, label in links)
    return ('<div class="note reveal" style="margin-top:2.2em"><span class="label">Local guides</span>'
            '<p>Practical reading if you are weighing a sale, a purchase, or a move within the Noosa region.</p>'
            '<ul class="ticks">%s</ul></div>' % items)


def suburb(slug):
    d = SUBURB[slug]
    name = d['name']

    def body(root):
        crumbs = [('index.html', 'Home'), ('suburbs/%s.html' % slug, name)]
        extra = ''
        if d['listing']:
            extra += '''<section class="section bg-stone"><div class="wrap">
    <div class="split" style="margin-bottom:clamp(28px,4vw,52px)"><div class="c-1-6 reveal"><span class="label">For sale in Peregian Beach</span><h2>Currently <em>available</em></h2></div></div>
    %s</div></section>''' % listing_card(root)
        if d['reviews']:
            qs = ''.join(quote(k) for k in d['reviews'])
            extra += '''<section class="section bg-ivory"><div class="wrap">
    <div class="split" style="margin-bottom:clamp(32px,5vw,64px)">
      <div class="c-1-6 reveal"><span class="label">%s reviews and results</span><h2>From our clients in <em>%s</em></h2></div>
      <div class="c-8-12 reveal">%s%s</div>
    </div>
    <div class="quote-cols">%s</div>
    <p style="margin-top:clamp(40px,6vw,72px)"><a class="link" href="%sreviews.html">Read all reviews</a></p>
  </div></section>''' % (name, name, results_html(root, d['results']),
                         '<p style="margin-top:1.2em">Including the sale of a $4.75M property in Tewantin.</p>' if slug == 'tewantin' else '', qs, root)
        notes = ''
        if d['secret']:
            notes += '<div class="note reveal"><span class="label">Off-market, with SecretHomes</span><p>%s</p><p><a class="link" href="%ssell.html#off-market">How SecretHomes works</a></p></div>' % (SH_NOTE % name, root)
        if d['brief']:
            notes += ('<div class="note reveal" style="margin-top:2.2em"><span class="label">Current buyer brief</span><p>We are currently working with buyers whose preferred locations include %s. '
                      'If you are considering selling and have a property you think may suit our buyers, please get in touch with Mandy on <a href="%s">%s</a>.</p>'
                      '<p><a class="link" href="%sbuy.html#buyer-briefs">Read the buyer brief</a></p></div>' % (name, TEL, PHONE, root))
        notes += suburb_guides(root, slug)
        others = ''.join('<li><a href="%s.html">%s</a></li>' % (s, n) for s, n in SUBURBS if s != slug)
        return '''{head}

<section class="section">
  <div class="wrap split">
    <div class="c-1-6 stack reveal">
      <p class="lede">{i0}</p>
      <p>{i1}</p>
    </div>
    <div class="c-8-12 reveal">
      <h2 style="font-size:clamp(1.7rem,2.6vw,2.2rem)">Selling in {name}</h2>
      <p>{sell}</p>
      <p><a class="link" href="{root}sell.html">Selling with Olive &amp; Stone</a></p>
      <h2 style="font-size:clamp(1.7rem,2.6vw,2.2rem);margin-top:1.6em">Buying in {name}</h2>
      <p>{buy}</p>
      <p><a class="link" href="{root}buy.html">Buyers agent service</a></p>
      {notes}
    </div>
  </div>
</section>
{extra}
<section class="section bg-olive">
  <div class="wrap">
    <div class="split">
      <div class="c-1-7 reveal">
        <span class="label">Property appraisal in {name}</span>
        <h2>Considering a move? Let’s start with <em>a conversation.</em></h2>
        <p class="lede" style="color:var(--cream)">No pressure. Just good advice, local knowledge and a genuine interest in what’s important to you.</p>
        <div class="btn-row">
          <a class="btn" href="{root}contact.html?interest=appraisal#enquiry">Request a property appraisal</a>
          <a class="btn btn-ghost" href="{tel}">Call Mandy {phone}</a>
        </div>
      </div>
      <nav class="c-8-12 reveal" aria-label="Other suburbs">
        <span class="label">Also across the Noosa region</span>
        <ul class="suburb-nav">{others}</ul>
      </nav>
    </div>
  </div>
</section>'''.format(
            head=page_head(root, crumbs, 'Noosa region, Queensland', 'Real Estate Agent in %s' % name, '', d['image'], d['alt']),
            i0=d['intro'][0], i1=d['intro'][1], name=name, sell=d['sell'], buy=d['buy'], root=root, notes=notes, extra=extra,
            tel=TEL, phone=PHONE, others=others)
    return body


# ------------------------------------------------------------------ 404
def notfound(root):
    return '''<section class="section">
  <div class="wrap split align-center">
    <div class="c-1-6">
      <span class="label">Page not found</span>
      <h1>This page has <em>moved on.</em></h1>
      <p class="body-l">The page you were looking for is not here. The links below will take you where you need to go.</p>
      <div class="btn-row">
        <a class="btn" href="index.html">Back to the home page</a>
        <a class="btn btn-ghost" href="properties.html">View properties</a>
        <a class="btn btn-ghost" href="contact.html">Contact Mandy</a>
      </div>
    </div>
    <figure class="figure c-8-12 ratio-32">{olive}</figure>
  </div>
</section>'''.format(olive=img(root, 'olive-branch', 'Olive branch against a pale background', sizes='(min-width: 861px) 38vw, 92vw', default=640))
