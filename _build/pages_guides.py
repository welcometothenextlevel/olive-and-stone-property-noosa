# -*- coding: utf-8 -*-
"""Guides hub and starter articles for Olive & Stone Property Noosa."""
from common import *  # noqa

PUBLISHED = '2026-12-22'
HUB = 'guides.html'

ARTICLES = [
    dict(
        path='guides/off-market-property-sales-noosa-peregian-beach.html',
        slug='off-market',
        nav='Off-market sales',
        title='Off-Market Property Sales in Noosa & Peregian Beach',
        desc='How off-market property sales work in Noosa and Peregian Beach, including SecretHomes, buyer briefs, and what sellers and buyers should consider.',
        h1='How Off-Market Property Sales Work in <em>Noosa &amp; Peregian Beach</em>',
        label='Selling and buying',
        kicker='Off-market sales',
        summary='A clear guide to private and off-market sales in Noosa and Peregian Beach: what they are, how SecretHomes works, and when a public campaign may still be the better path.',
        image='sunshine-beach-from-noosa-national-park',
        alt='Long surf beach and dunes on the Sunshine Coast, looking south from Noosa National Park',
        crumb='Off-market sales',
    ),
    dict(
        path='guides/buyers-agent-noosa.html',
        slug='buyers-agent',
        nav='Buyers agent',
        title='Do You Need a Buyers Agent in Noosa? | What to Know',
        desc='Considering a buyers agent in Noosa? What the service includes, who it can help, and the questions to ask before you buy across the Noosa region.',
        h1='Do You Need a Buyers Agent in Noosa? <em>What to Know Before Buying</em>',
        label='Buyers agency',
        kicker='Buying in Noosa',
        summary='What a buyers agent actually does in Noosa, who the service can help, and the practical questions to settle before you start inspecting.',
        image='little-cove-noosa-through-trees',
        alt='Little Cove at Noosa Heads seen through the trees of the headland',
        crumb='Buyers agent in Noosa',
    ),
    dict(
        path='guides/preparing-noosa-home-for-sale.html',
        slug='styling',
        nav='Preparing to sell',
        title='Preparing Your Noosa Home for Sale | Interior Tips',
        desc='Interior design and styling tips for preparing a Noosa home for sale, from Mandy Arikan, a qualified interior designer and a licensed local agent.',
        h1='Preparing Your Noosa Home for Sale: <em>Interior Design &amp; Styling Tips</em>',
        label='Property presentation',
        kicker='Selling in Noosa',
        summary='How thoughtful presentation, light, layout and a calm coastal finish can help buyers see a Noosa home clearly, without inventing a look that is not yours.',
        image='light-filled-living-room',
        alt='Light-filled living room styled with a curved linen sofa, jute rug and natural timber',
        crumb='Preparing your home',
    ),
    dict(
        path='guides/peregian-beach-vs-sunrise-beach-vs-tewantin.html',
        slug='suburbs',
        nav='Choosing a suburb',
        title='Peregian Beach vs Sunrise Beach vs Tewantin | Noosa',
        desc='Compare Peregian Beach, Sunrise Beach and Tewantin with Noosa Heads and Noosaville, then choose the Noosa suburb that best fits how you want to live.',
        h1='Peregian Beach vs Sunrise Beach vs Tewantin: <em>Choosing the Right Noosa Suburb</em>',
        label='Noosa suburbs',
        kicker='Where to live',
        summary='A lifestyle comparison of Peregian Beach, Sunrise Beach and Tewantin, with Noosa Heads and Noosaville in view, so you can match a suburb to the way you want to live.',
        image='sunrise-beach-dunes-and-ocean',
        alt='View over the dunes, sand and ocean above Sunrise Beach',
        crumb='Choosing a suburb',
    ),
]


def article_by_slug(slug):
    return [a for a in ARTICLES if a['slug'] == slug][0]


def faq_html(items):
    return '<div class="faq">%s</div>' % ''.join(
        '<details><summary>%s</summary><div class="faq-a"><p>%s</p></div></details>' % (q, a) for q, a in items)


def faq_schema(path, items):
    return {'@type': 'FAQPage', '@id': SITE + path + '#faq', 'mainEntity': [
        {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in items]}


def article_schema(meta):
    url = SITE + meta['path']
    return {
        '@type': 'Article',
        '@id': url + '#article',
        'headline': meta['title'],
        'description': meta['desc'],
        'datePublished': PUBLISHED,
        'dateModified': PUBLISHED,
        'inLanguage': 'en-AU',
        'author': {'@type': 'Person', '@id': SITE + 'about.html#mandy', 'name': 'Mandy Arikan'},
        'publisher': {'@id': SITE + '#agency'},
        'mainEntityOfPage': url,
        'image': SITE + 'assets/img/og-image.jpg',
        'about': ['Noosa property', meta['kicker']],
    }


def related(root, current):
    items = ''.join(
        '<li><a href="%s%s">%s</a></li>' % (root, a['path'], a['nav'] if a['slug'] != 'off-market' else 'How off-market sales work')
        for a in ARTICLES if a['path'] != current)
    return '''<div class="article-related">
        <span class="label">More guides</span>
        <ul>%s</ul>
        <p><a class="link" href="%s%s">All Noosa property guides</a></p>
      </div>''' % (items, root, HUB)


def article_wrap(root, meta, body, faqs):
    crumbs = [('index.html', 'Home'), (HUB, 'Guides'), (meta['path'], meta['crumb'])]
    return '''{head}

<section class="section-tight">
  <div class="wrap split">
    <article class="article c-1-7 reveal">
      <p class="article-meta">By Mandy Arikan · {date}</p>
      {body}
      <h2 id="faq">Questions people often ask</h2>
      {faq}
      {related}
    </article>
    <aside class="c-8-12 sticky-col reveal">
      <span class="label">Talk it through</span>
      <p>If you would like advice on your own property or search, Mandy is happy to start with a conversation. No pressure.</p>
      <ul class="big-contact"><li><a href="{tel}">{phone}</a></li></ul>
      <div class="btn-row" style="margin-top:1.2em">
        <a class="btn" href="{root}contact.html">Let’s talk property</a>
      </div>
    </aside>
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, meta['label'], meta['h1'],
                       '<p>%s</p>' % meta['summary'], meta['image'], meta['alt']),
        date='22 December 2026', body=body, faq=faq_html(faqs), related=related(root, meta['path']),
        tel=TEL, phone=PHONE, root=root, cta=cta(root))


# ------------------------------------------------------------------ HUB
def hub(root):
    crumbs = [('index.html', 'Home'), (HUB, 'Guides')]
    cards = ''
    for i, a in enumerate(ARTICLES):
        cards += '''<article class="guide-card reveal">
        <a class="guide-link gc-media" href="{root}{path}">
          <figure class="figure ratio-32">{img}</figure>
        </a>
        <div class="gc-body">
          <span class="label">{kicker}</span>
          <h2><a href="{root}{path}" style="text-decoration:none;color:inherit">{title}</a></h2>
          <p>{summary}</p>
          <p><a class="link" href="{root}{path}">Read the guide</a></p>
        </div>
      </article>'''.format(
            root=root, path=a['path'], kicker=a['kicker'], title=a['h1'].replace('<em>', '').replace('</em>', ''),
            summary=a['summary'],
            img=img(root, a['image'], a['alt'], sizes='(min-width: 861px) 38vw, 92vw'))
    return '''{head}

<section class="section">
  <div class="wrap split">
    <div class="c-1-7 reveal">
      <p class="lede">These guides are written to help you make a <em>considered property decision</em> in Noosa, whether you are selling, buying, or simply trying to understand the suburb that might suit you.</p>
    </div>
    <div class="c-8-12 reveal">
      <p>Olive &amp; Stone Property Noosa is a boutique agency offering property sales and buyers agency. Mandy Arikan is a licensed agent and qualified interior designer, with 35+ years in sales and 16 years living in Noosa. The notes below stay close to that work: local, practical and written for people making a real decision.</p>
      <p>If a question is specific to your home or your search, the most useful next step is a conversation on <a href="{tel}">{phone}</a> or via the <a href="{root}contact.html">contact page</a>.</p>
    </div>
  </div>
</section>

<section class="section-tight bg-ivory" style="padding-top:0">
  <div class="wrap">
    <div class="guide-list">{cards}</div>
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, 'Guides and local advice', 'Noosa Property Guides',
                       '<p>Clear, local reading for sellers and buyers across Noosa Heads, Noosaville, Tewantin, Sunrise Beach and Peregian Beach.</p>',
                       'noosa-main-beach-aerial', 'Aerial view of swimmers and paddleboarders in the clear water off Noosa Main Beach'),
        cards=cards, tel=TEL, phone=PHONE, root=root, cta=cta(root))


def hub_schema():
    return [{
        '@type': 'CollectionPage',
        '@id': SITE + HUB + '#guides',
        'name': 'Noosa Property Guides',
        'url': SITE + HUB,
        'description': 'Local property guides from Olive & Stone Property Noosa for sellers and buyers.',
        'isPartOf': {'@id': SITE + '#agency'},
        'mainEntity': {
            '@type': 'ItemList',
            'itemListElement': [
                {'@type': 'ListItem', 'position': i + 1, 'url': SITE + a['path'], 'name': a['title']}
                for i, a in enumerate(ARTICLES)
            ],
        },
    }]


# ------------------------------------------------------------------ ARTICLE 1
OFF_FAQ = [
    ('What does off-market mean in Noosa?',
     'An off-market property is offered to selected buyers without a full public advertising campaign. The home may be discussed privately, shared with registered buyers, or introduced through a matching platform such as SecretHomes.'),
    ('Is Olive & Stone Property Noosa involved with SecretHomes?',
     'Yes. Olive & Stone Property Noosa is the SecretHomes Territory Growth Partner for Noosa Heads, Sunrise Beach and Peregian Beach. SecretHomes connects homeowners who may be open to exploring their options with buyers looking for homes like theirs, without the property needing to be publicly listed.'),
    ('Does an off-market sale suit every seller?',
     'No. Some owners prefer privacy and a quieter process. Others want the widest possible buyer pool and a public campaign. The right approach depends on the property, the owner’s timing and how much exposure is needed.'),
    ('How can a buyer hear about off-market homes?',
     'Buyers can speak with a local agent, keep a clear brief, and ask to be considered for private opportunities. Olive & Stone Property Noosa also publishes current buyer briefs, so homeowners can see genuine demand before deciding whether to sell.'),
]


def off_market(root):
    meta = article_by_slug('off-market')
    body = '''
      <p class="lede">In Noosa, some of the most interesting property conversations happen before a home is publicly advertised. An off-market sale is simply a sale that is not run as a full public campaign. The property may be introduced to a small group of buyers, matched privately, or discussed with people whose brief is already known.</p>
      <p>That quieter path can suit owners who value privacy, and buyers who are ready to act when the right home appears. It is not automatically better than listing on the open market. It is a different strategy, and it works best when the brief, the property and the timing are understood first.</p>

      <h2>What an off-market sale usually looks like</h2>
      <p>There is no single format. In practice, off-market work in this region often includes one or more of the following:</p>
      <ul>
        <li>A private conversation with an owner who is curious about value or timing, without a decision to sell yet.</li>
        <li>A discreet introduction to buyers whose requirements are already known.</li>
        <li>A current buyer brief, shared so a homeowner can see whether their property may suit someone who is actively looking.</li>
        <li>A matching platform such as SecretHomes, where a home can be explored privately before any public listing.</li>
        <li>An exclusive opportunity that is available to inspect, but not widely advertised. Our current example is <a href="{root}properties/9-kestrel-crescent-peregian-beach.html">9 Kestrel Crescent, Peregian Beach</a>.</li>
      </ul>
      <p>The common thread is control. The owner decides how widely the property is discussed, who is invited to inspect, and whether the conversation goes any further. Nothing should progress without consent.</p>

      <h2>Why some Noosa owners consider a private sale</h2>
      <p>Noosa is a lifestyle market as much as a property market. People buy here for the beach, the river, the village feel and the pace of daily life. That also means some owners are not ready for photographs, open homes and a public campaign. They may still want to understand their options.</p>
      <p>A private approach can help when:</p>
      <ul>
        <li>Privacy matters, including for a family home or a tightly held street.</li>
        <li>The owner is testing interest rather than committing to a sale date.</li>
        <li>There is already a genuine buyer whose brief matches the property.</li>
        <li>The home has a particular setting that is better explained in person than in a crowded campaign.</li>
      </ul>
      <p>It is equally reasonable to decide that a public campaign is the better path. Wider exposure can be the right choice when the aim is to reach as many qualified buyers as possible. A considered agent should be willing to talk through both options. Our <a href="{root}sell.html">selling page</a> sets out how we approach a sale, from appraisal and presentation through to marketing and negotiation.</p>

      <h2>SecretHomes in Peregian Beach and nearby suburbs</h2>
      <p>Olive &amp; Stone Property Noosa is a Noosa local Territory Growth Partner for SecretHomes. SecretHomes is a private property matching platform. It connects homeowners who may be open to exploring their options with buyers looking for homes like theirs, without the property needing to be publicly listed.</p>
      <p>There is no assumption that the owner is ready to sell. Buyers create profiles describing what they are looking for, and homeowners can privately add their homes to see whether there may be a match. The address and identity are not shown to buyers, and nothing progresses without the owner’s consent.</p>
      <p>Our Territory Growth Partner role covers <a href="{root}suburbs/noosa-heads.html">Noosa Heads</a>, <a href="{root}suburbs/sunrise-beach.html">Sunrise Beach</a> and <a href="{root}suburbs/peregian-beach.html">Peregian Beach</a>. In Peregian Beach especially, the village scale and tightly held coastal pockets mean privacy is often part of the conversation. You can read more about how we work with SecretHomes on the <a href="{root}partners.html#secrethomes">partners page</a>, and visit <a href="https://app.secrethomes.co/" target="_blank" rel="noopener">SecretHomes</a> if you would like to see the platform itself.</p>

      <h2>How buyers can stay close to private opportunities</h2>
      <p>Buyers sometimes worry that the best homes never reach the portals. Some opportunities are indeed discussed privately. The practical response is not to chase rumours. It is to be clear, ready and easy to contact.</p>
      <ul>
        <li>Write a brief that covers location, property type, budget, timing and the features that matter most.</li>
        <li>Have finance conversations underway so you can move when a suitable home appears.</li>
        <li>Tell a local agent what you will inspect, and what you will not.</li>
        <li>Ask to be considered for on-market and off-market opportunities, including homes that may suit a current buyer brief.</li>
      </ul>
      <p>Our <a href="{root}buy.html">buyers agent service</a> includes sourcing on-market and off-market opportunities, then assessing them with local knowledge rather than urgency. Current buyer briefs are published on that page, including preferred locations such as Peregian Beach and Sunrise Beach.</p>

      <h2>A current Peregian Beach example</h2>
      <p>9 Kestrel Crescent is listed with us as an off-market opportunity in Peregian Beach. It sits on a 585m² allotment with direct beach access and borders a protected koala sanctuary. The existing home offers flexible living, with potential to renovate or redevelop, subject to the relevant approvals.</p>
      <p>That listing is useful as a real example of how a private opportunity can still be presented carefully: the location, the land and the possibilities are explained, and inspections are arranged by conversation rather than a large public open-home campaign. If you would like to know more, call Mandy on <a href="{tel}">{phone}</a> or use the <a href="{root}contact.html">contact page</a>.</p>

      <h2>Questions to settle before choosing a private path</h2>
      <p>Whether you are selling or buying, a few questions keep the process honest:</p>
      <ul>
        <li>What is the owner hoping to achieve: privacy, a test of interest, a particular buyer, or a sale?</li>
        <li>Who will see the property, and what information will be shared?</li>
        <li>How will price guidance be formed, and what comparable evidence will be used?</li>
        <li>If a public campaign would reach more buyers, has that option been discussed?</li>
        <li>Who is representing each party, and how will negotiation be handled?</li>
      </ul>
      <p>Off-market does not mean informal. Contracts, disclosure, finance, building and pest inspections, and settlement still need the same care as any other Queensland sale. A solicitor or conveyancer should review the contract, and buyers should still do their due diligence.</p>
      <p>If you are weighing a private sale in Noosa or Peregian Beach, or hoping to hear about a home before it is widely advertised, start with a conversation. We will talk through the property, the brief and the approach that actually fits.</p>
    '''.format(root=root, tel=TEL, phone=PHONE)
    return article_wrap(root, meta, body, OFF_FAQ)


# ------------------------------------------------------------------ ARTICLE 2
BUY_FAQ = [
    ('What does a buyers agent do in Noosa?',
     'A buyers agent represents the buyer. The work typically includes understanding the brief, searching for suitable properties, assessing opportunities, negotiating, and supporting the purchase through to settlement.'),
    ('Do I need a buyers agent if I already know Noosa?',
     'Not always. Some buyers are comfortable searching, inspecting and negotiating themselves. A buyers agent is more useful when time is limited, the search is being done from interstate, the brief is specific, or the buyer wants independent representation.'),
    ('Can a buyers agent help with off-market properties?',
     'Yes. Part of the service is identifying on-market and off-market opportunities that match the brief, then assessing them carefully before any offer is made.'),
    ('Which Noosa suburbs do you cover?',
     'Olive & Stone Property Noosa works across the Noosa region, including Noosa Heads, Noosaville, Tewantin, Sunrise Beach and Peregian Beach.'),
]


def buyers_agent(root):
    meta = article_by_slug('buyers-agent')
    suburbs = ', '.join('<a href="%ssuburbs/%s.html">%s</a>' % (root, s, n) for s, n in SUBURBS)
    body = '''
      <p class="lede">Buying in Noosa is rarely only a search for bedrooms and a price. It is a decision about how you want to live: close to the beach, along the river, in a village, or in a quieter residential street. A buyers agent is there to represent your interests while that decision is made.</p>
      <p>You do not automatically need one. Some buyers know the area well, have time to inspect, and are comfortable negotiating. Others are relocating, buying from interstate, or trying to compare suburbs that feel similar online and quite different in person. The useful question is whether independent representation would make your purchase clearer and better considered.</p>

      <h2>What a buyers agent actually does</h2>
      <p>A selling agent is engaged by the owner. Their role is to achieve the best outcome for the seller. A buyers agent is engaged by the purchaser. At Olive &amp; Stone Property Noosa, that work follows a simple sequence:</p>
      <ul>
        <li><strong>Understanding your brief.</strong> Lifestyle, property requirements, budget and future plans, so the search is built around what matters to you.</li>
        <li><strong>Property search and opportunities.</strong> Identifying suitable homes, including on-market and off-market options you might otherwise overlook.</li>
        <li><strong>Assessment and guidance.</strong> Considered feedback, local market insight and comparable sales information, so you can judge a property on more than first impressions.</li>
        <li><strong>Negotiation and representation.</strong> Representing your interests in the negotiation, with a clear understanding of the opportunity.</li>
        <li><strong>Support through to settlement.</strong> Coordinating with the relevant parties so the purchase keeps moving.</li>
      </ul>
      <p>The full service is set out on our <a href="{root}buy.html">Buyers Agent Noosa</a> page, including the current buyer brief and three downloadable guides for people earlier in the journey.</p>

      <h2>When a buyers agent is most useful</h2>
      <p>The service tends to help most when the purchase has extra moving parts. That might include relocating to Noosa, buying a holiday home while living elsewhere, searching to a deadline, or trying to choose between suburbs with different daily rhythms.</p>
      <p>It can also help if you want someone to inspect with a cooler eye. A home can feel right because of the light on the day, the view from the deck, or the walk to the beach. Those things matter. So do orientation, noise, flood or planning considerations, body corporate arrangements, and whether the layout will still work in five years. A buyers agent’s job is to keep both the lifestyle and the practical questions in view.</p>
      <p>If you already live locally, have a tight brief and enjoy the search, you may prefer to buy without representation. A good first conversation should be honest about that. There is no value in appointing a buyers agent if you would rather do the work yourself.</p>

      <h2>Local knowledge matters more than a long shortlist</h2>
      <p>Noosa Heads, Noosaville, Tewantin, Sunrise Beach and Peregian Beach sit close together on a map and live quite differently. Hastings Street and Main Beach are not the same as a riverfront path in Noosaville. Sunrise Beach is not the same as the village square at Peregian Beach. Tewantin has the feel of a town in its own right, with the river, the marina and the ferry to Noosa North Shore.</p>
      <p>A buyers agent who knows the region can help you test those differences against your brief: school runs, beach walks, visitor parking, the evening noise of a busy strip, or the quiet of a residential street. We work across {suburbs}. If you are still choosing, our guide to <a href="{root}guides/peregian-beach-vs-sunrise-beach-vs-tewantin.html">Peregian Beach, Sunrise Beach and Tewantin</a> is a useful companion.</p>

      <h2>Off-market homes and buyer briefs</h2>
      <p>Some Noosa properties are discussed privately before, or instead of, a public campaign. A buyers agent can keep your brief in front of local agents and owners, and can assess a private opportunity with the same care as a listed one. Off-market does not mean unexamined. You still need time, documents, inspections and a contract review.</p>
      <p>We also publish buyer briefs for homeowners who may be considering a sale. That is useful on both sides: buyers can describe genuine requirements, and owners can see demand without being pushed into a campaign. Read more in our guide to <a href="{root}guides/off-market-property-sales-noosa-peregian-beach.html">off-market sales in Noosa and Peregian Beach</a>.</p>

      <h2>Questions to ask before you appoint anyone</h2>
      <p>Before you engage a buyers agent, ask:</p>
      <ul>
        <li>Who will I actually deal with, day to day?</li>
        <li>How is the fee structured, and when is it payable?</li>
        <li>Will you search both on-market and off-market opportunities?</li>
        <li>How do you assess value, and what comparable evidence will I see?</li>
        <li>Who negotiates, and how will I be involved in each decision?</li>
        <li>What happens if we inspect widely and decide not to buy?</li>
      </ul>
      <p>You should also have a solicitor or conveyancer ready, and a finance conversation underway. A buyers agent can help you prepare, but lending, contract advice and building inspections sit with the specialists who do that work. Our <a href="{root}partners.html">partners page</a> lists professionals we are happy to work alongside.</p>

      <h2>A personal approach, not a volume search</h2>
      <p>Mandy Arikan has more than 35 years of sales experience and 16 years living in Noosa. That combination matters in a buyers agency: communication, strategy, negotiation, and a genuine understanding of property and lifestyle. The aim is not to send you to every open home. It is to help you recognise the right move, and to walk away from the wrong one.</p>
      <p>If you are considering buying in the Noosa region and would like to talk through your brief, call <a href="{tel}">{phone}</a> or send a note through the <a href="{root}contact.html?interest=buying#enquiry">contact page</a>. No pressure. Just a clear conversation about what you need and whether a buyers agent is the right support.</p>
    '''.format(root=root, tel=TEL, phone=PHONE, suburbs=suburbs)
    return article_wrap(root, meta, body, BUY_FAQ)


# ------------------------------------------------------------------ ARTICLE 3
STYLE_FAQ = [
    ('Does styling a Noosa home mean making it look like a resort?',
     'No. The aim is to help buyers see the home clearly. Simple, natural styling, good light and a sense of calm usually work better than a look that feels staged or unrelated to the way the house actually lives.'),
    ('Is presentation advice part of selling with Olive & Stone?',
     'Yes. Mandy Arikan is a qualified interior designer and has styled numerous homes for sale and Airbnb properties, so presentation advice is part of the service.'),
    ('Should I renovate before I sell?',
     'Not always. Minor repairs, cleaning, decluttering and considered styling often do more than a rushed renovation. Larger works should be weighed against timing, cost and what buyers in that pocket actually value.'),
    ('Where can I get a preparation checklist?',
     'Our selling page includes a preparation checklist covering presentation, decluttering, maintenance, cleaning, garden and style, and a downloadable Preparing Your Home to Sell checklist.'),
]


def styling(root):
    meta = article_by_slug('styling')
    suburbs = ', '.join('<a href="%ssuburbs/%s.html">%s</a>' % (root, s, n) for s, n in SUBURBS)
    body = '''
      <p class="lede">Buyers decide how a home feels within the first few minutes. In Noosa, that feeling is often about light, air, ease of living and whether the house belongs to its setting. Presentation is not decoration for its own sake. It is a way of helping people see the property clearly.</p>
      <p>Mandy Arikan is a qualified interior designer as well as a licensed agent. She has styled numerous homes for sale and Airbnb properties, and presentation advice is part of the service at Olive &amp; Stone Property Noosa. The notes below are the same principles we use when preparing a home: calm, practical and respectful of the house you already have.</p>

      <h2>Start by looking through a buyer’s eyes</h2>
      <p>Walk to the front door as a visitor would. Notice the path, the letterbox, the first view of the entry and whether the house feels cared for. Then move through each room and ask a simple question: can someone imagine living here, or are they busy looking at your belongings?</p>
      <p>The goal is not to erase personality. It is to create enough space and calm for a buyer to notice the floor plan, the outlook, the storage and the way the rooms connect. A welcoming, fresh and well-cared-for home gives people confidence. Our <a href="{root}sell.html">Sell My House in Noosa</a> page includes the full preparation checklist we share with sellers.</p>

      <h2>Light, air and the indoor-outdoor connection</h2>
      <p>Noosa buyers often respond to natural light and to the way a home opens to a deck, courtyard or garden. Before photographs or inspections:</p>
      <ul>
        <li>Clean windows and open curtains or blinds so the rooms feel bright.</li>
        <li>Replace any globes that are not working, and use a consistent, warm light in the evening.</li>
        <li>Clear the path from living areas to outdoor spaces so the connection is obvious.</li>
        <li>Make the deck, patio or balcony usable: swept, furnished simply, and free of stored items.</li>
      </ul>
      <p>If a room is dark, do not fight it with heavy furniture. Edit the room so the best feature, whether that is a window, a timber floor or a garden view, can be seen.</p>

      <h2>Declutter with the floor plan in mind</h2>
      <p>Decluttering is the most effective styling decision most owners can make. Remove excess items. Keep spaces open, light and easy to move through. Clear shelves, surfaces and wardrobes so rooms feel larger and calmer.</p>
      <p>Pack away personal photographs if they distract, but do not strip the house of all warmth. A few considered objects, a bowl of fruit, a linen throw, or a simple vase can be enough. In bedrooms, make the beds properly and leave surfaces clear. In the kitchen, keep benches as open as daily life allows in the days before inspections.</p>
      <p>Storage is part of the impression. Buyers open wardrobes and linen cupboards. If those spaces are overflowing, the house feels smaller than it is. Aim for half-full, orderly storage rather than a showroom that nobody believes.</p>

      <h2>A coastal palette that still feels like home</h2>
      <p>The styling that tends to resonate with Noosa buyers is simple, natural and elegant: neutral tones, natural fibres, timber, stone and a few considered touches. Fresh flowers or greenery help. So does a relaxed coastal feel that does not tip into theme.</p>
      <p>That does not mean every home should be white. A well-kept original interior, a warm timber floor or a garden that already belongs to the street can be more persuasive than a generic coastal makeover. Mandy’s design background is useful here because the question is not “what is fashionable?” It is “what will help this particular house be understood?”</p>
      <p>If walls are marked, doors stick, or a tap drips, repair those first. Styling cannot cover a sense that the home has been left. A well-maintained property tells buyers they can move in without a list of small jobs waiting for them.</p>

      <h2>Rooms that need a little more care</h2>
      <h3>Living areas</h3>
      <p>Arrange furniture so people can walk through easily and sit without feeling crowded. If a room has two possible uses, choose the one that shows the space best. Keep cords, pet beds and everyday clutter out of the main view during inspections.</p>
      <h3>Kitchen and bathrooms</h3>
      <p>These rooms carry a lot of weight. Clean thoroughly, including grout, glass and exhaust fans. Clear the sink. Use matching towels if you have them. A small plant or a simple tray can finish a bathroom without crowding it.</p>
      <h3>Outdoor areas and gardens</h3>
      <p>Mow the lawn, trim hedges and tidy garden beds. Remove weeds and add mulch if needed. Keep outdoor areas neat and in keeping with the relaxed Noosa lifestyle. Do not forget the driveway, the bins and the side path. Buyers notice the whole arrival, not only the living room.</p>

      <h2>What not to do in a hurry</h2>
      <p>A rushed renovation can spend money in the wrong place. Strong feature colours, heavy window furnishings, or furniture that blocks a view can work against you. So can leaving repairs until after the first weekend of inspections, when first impressions have already been made.</p>
      <p>If you are considering larger works, talk them through before you start. Sometimes a clean, well-styled home is the stronger campaign. Sometimes a specific repair is worth doing. The right answer depends on the property, the likely buyer and your timing. Mandy can look at the home with both an agent’s eye and a designer’s eye and help you decide what is worth doing.</p>
      <p>Preparation also includes documents. A bank valuation and a building and pest inspection report can offer buyers greater transparency and confidence when making an offer. Presentation and paperwork work together.</p>

      <h2>Presentation across the Noosa suburbs</h2>
      <p>The same principles apply in {suburbs}, but the emphasis can shift. A beachside home may need the outdoor living to feel effortless. A river home may need the outlook kept clear. A family home may need bedrooms and storage to feel generous. The suburb pages are a useful starting point if you are also thinking about how buyers see that location.</p>
      <p>If you would like advice on preparing your home, start with our <a href="{root}about.html">about page</a> to read more about Mandy’s background, then call <a href="{tel}">{phone}</a> or use the <a href="{root}contact.html?interest=appraisal#enquiry">contact page</a> to request an appraisal. We will look at the property, the presentation and the approach that fits.</p>
    '''.format(root=root, tel=TEL, phone=PHONE, suburbs=suburbs)
    return article_wrap(root, meta, body, STYLE_FAQ)


# ------------------------------------------------------------------ ARTICLE 4
SUB_FAQ = [
    ('Is Peregian Beach part of the Noosa region?',
     'Peregian Beach sits between Noosa and Coolum, with a village square, a long beach and protected coastal bushland close by. Olive & Stone Property Noosa includes Peregian Beach in its Noosa-region service area.'),
    ('How is Sunrise Beach different from Peregian Beach?',
     'Sunrise Beach is a quieter residential suburb just south of Noosa Heads and Sunshine Beach, along an open surf coast backed by dunes. Peregian Beach has a more defined village centre, with the beach across the road from the square.'),
    ('What is Tewantin like compared with the beach suburbs?',
     'Tewantin sits on the Noosa River upstream from Noosaville. It has a main street, a marina and the ferry to Noosa North Shore, with leafy established streets and a gentler pace than the better-known beach strips.'),
    ('Should I also consider Noosa Heads or Noosaville?',
     'Yes, if your brief is still open. Noosa Heads is the best-known coastal pocket, with Hastings Street, Main Beach and Noosa National Park. Noosaville follows the river, with a relaxed village feel along the foreshore.'),
]


def suburbs_guide(root):
    meta = article_by_slug('suburbs')
    body = '''
      <p class="lede">People often arrive in Noosa with one suburb in mind, then realise the region offers several quite different ways of living. Peregian Beach, Sunrise Beach and Tewantin are a useful comparison because they sit close together and still feel distinct. Noosa Heads and Noosaville belong in the same conversation, because many buyers are choosing among all five.</p>
      <p>This guide is about lifestyle and daily rhythm, not invented prices or rankings. The right suburb is the one that fits how you want to spend an ordinary Tuesday, not only a holiday weekend.</p>

      <h2>Start with the life you want, not the postcode</h2>
      <p>Before comparing streets, write down the non-negotiables. Do you want to walk to the beach most days? Do you need a quieter residential setting? Are you drawn to the river, a village square, or a short drive to Hastings Street? Are you buying a home to live in, a place for family visits, or a property that may also be used by guests?</p>
      <p>Those answers usually narrow the field faster than a portal search. A buyers agent can help test the brief against real streets and real homes. If you are still deciding whether you want that support, read <a href="{root}guides/buyers-agent-noosa.html">Do you need a buyers agent in Noosa?</a></p>

      <h2>Peregian Beach: village, beach and bushland</h2>
      <p><a href="{root}suburbs/peregian-beach.html">Peregian Beach</a> sits between Noosa and Coolum. There is a village square at its heart, a long beach across the road and protected coastal bushland close by. The feel is relaxed and unhurried. People who like a village centre, a morning walk to the sand and a strong sense of local scale often start here.</p>
      <p>Peregian Beach is also one of the three suburbs where Olive &amp; Stone Property Noosa is the SecretHomes Territory Growth Partner, and it is one of the preferred locations in our current buyer brief. Our current off-market listing, <a href="{root}properties/9-kestrel-crescent-peregian-beach.html">9 Kestrel Crescent</a>, is a 585m² allotment with direct beach access that borders a protected koala sanctuary. That property is a reminder that some of the most distinctive opportunities here are about position and setting, not only the house that stands on the land today.</p>
      <p>If you are selling in Peregian Beach, privacy and presentation both matter. If you are buying, it is worth walking the village, the beach access points and the streets behind the dunes at different times of day, not only on a sunny Saturday.</p>

      <h2>Sunrise Beach: residential, coastal and close to Noosa</h2>
      <p><a href="{root}suburbs/sunrise-beach.html">Sunrise Beach</a> lies just south of Noosa Heads and Sunshine Beach, along an open stretch of surf coast backed by dunes. It is a residential suburb first: quieter streets, the sound of the ocean and the beach within easy reach. People who choose it often want space and calm, while still being a short drive from Noosa Junction and Hastings Street.</p>
      <p>Sunrise Beach is also a SecretHomes Territory Growth Partner suburb for our agency, and it appears in our current buyer brief. Compared with Peregian Beach, the village centre is less of a daily landmark and the residential streets do more of the work. Compared with Noosa Heads, it is generally quieter and more neighbourhood-like, without being remote from the best-known parts of Noosa.</p>
      <p>If your brief is “near the beach, but not in the busiest strip”, Sunrise Beach is often worth walking properly. Look at the dune access, the slope of the streets, and how the house sits in relation to wind, light and the walk to the sand.</p>

      <h2>Tewantin: river, town and a gentler pace</h2>
      <p><a href="{root}suburbs/tewantin.html">Tewantin</a> sits on the Noosa River a little upstream from Noosaville, and it has kept the feel of a town in its own right. There is a main street, a marina on the water and the ferry across to Noosa North Shore. Many streets are leafy and established, and the pace is noticeably gentle.</p>
      <p>Tewantin suits people who want the river and a town centre more than a surf beach at the end of the street. It can also appeal if you want a little more separation from the busiest visitor areas while remaining part of the Noosa region. Mandy’s local results include the sale of a $4.75M property in Tewantin, and client reviews from Hilton Esplanade are published on the suburb page.</p>
      <p>When comparing Tewantin with the beach suburbs, be honest about how you will use the water. If your daily ritual is a surf or a beach walk, the river may not replace that. If you want boating, a quieter street and a town that still feels lived-in, Tewantin may fit more naturally.</p>

      <h2>Where Noosa Heads and Noosaville sit in the same choice</h2>
      <p><a href="{root}suburbs/noosa-heads.html">Noosa Heads</a> is where most people first fall for this part of the coast. Hastings Street and Main Beach sit side by side, Noosa National Park begins where the road ends, and Laguna Bay is rarely far from view. Homes range from apartments a short walk from the beach to houses on the hill and along the waterways of Noosa Sound. For some buyers, that concentration of lifestyle is the whole point. For others, it is busier than they want to live every day.</p>
      <p><a href="{root}suburbs/noosaville.html">Noosaville</a> follows the Noosa River. Gympie Terrace runs along the foreshore with parks, jetties and places to eat, and the day often ends with people gathered by the water. It has a relaxed village feel, with paths along the river for walking and riding. Several of the clients who have reviewed us bought or sold in Noosaville, which is one reason the suburb page includes those local reviews and results.</p>
      <p>If Peregian Beach, Sunrise Beach and Tewantin are on your list, keep Noosa Heads and Noosaville in view as well. A short inspection loop across the five suburbs often clarifies the brief more than another week of online searching.</p>

      <h2>A practical way to compare</h2>
      <p>When you inspect, use the same questions in each suburb:</p>
      <ul>
        <li>How will I get to the beach, the river, the shops and the places I visit most?</li>
        <li>What does the street feel like on a weekday morning and a weekend afternoon?</li>
        <li>Does the home’s orientation, noise and outdoor space match the way I live?</li>
        <li>Am I buying the suburb, the house, or a compromise between the two?</li>
        <li>Would I still choose this location if the house needed a different floor plan?</li>
      </ul>
      <p>Sellers can use the same comparison in reverse. Buyers arriving in your suburb are often choosing between neighbouring pockets, so presentation and a clear story about daily life matter. Our guides on <a href="{root}sell.html">selling</a> and <a href="{root}guides/preparing-noosa-home-for-sale.html">preparing a Noosa home for sale</a> cover that side of the decision.</p>

      <h2>Talk it through before you lock in a suburb</h2>
      <p>There is no universally “best” Noosa suburb. There is a best fit for your brief, your timing and the way you want to live. If you would like a local conversation about Peregian Beach, Sunrise Beach, Tewantin, Noosa Heads or Noosaville, whether you are buying or selling, call Mandy on <a href="{tel}">{phone}</a> or visit the <a href="{root}contact.html">contact page</a>. You can also start with the <a href="{root}buy.html">buyers agent service</a> if you are still shaping the search.</p>
    '''.format(root=root, tel=TEL, phone=PHONE)
    return article_wrap(root, meta, body, SUB_FAQ)


BODIES = {
    'off-market': off_market,
    'buyers-agent': buyers_agent,
    'styling': styling,
    'suburbs': suburbs_guide,
}

FAQS = {
    'off-market': OFF_FAQ,
    'buyers-agent': BUY_FAQ,
    'styling': STYLE_FAQ,
    'suburbs': SUB_FAQ,
}


def article_schemas(meta):
    return [article_schema(meta), faq_schema(meta['path'], FAQS[meta['slug']])]
