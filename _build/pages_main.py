# -*- coding: utf-8 -*-
from common import *  # noqa

VALUES = [
    ('Considered', 'The quality of our advice',
     'We believe good decisions come from considered advice, market understanding and a clear strategy. We take the time to understand your property, your objectives and the market before recommending the right approach.'),
    ('Tailored', 'A property marketing strategy designed around you',
     'No two properties are the same. We develop tailored marketing and presentation strategies that highlight your property’s individual qualities, attract the right buyers and position it to stand out in the market.'),
    ('Accountable', 'The trust we build',
     'We believe trust is earned through consistency, transparency and follow-through. We take responsibility for the advice we give, the communication we provide and the service we deliver throughout the selling process.'),
]


def values_html():
    rows = ''.join('''<div class="value reveal">
      <p class="value-word">%s</p><span class="value-n" aria-hidden="true">0%d</span>
      <div class="value-body"><h3>%s</h3><p>%s</p></div>
    </div>''' % (w, i + 1, h, t) for i, (w, h, t) in enumerate(VALUES))
    return '<div class="values">%s</div>' % rows


SECRET_HOMES = [
    'SecretHomes is a private property matching platform. SecretHomes connects homeowners who may be open to exploring their options with buyers looking for homes like theirs, without the property needing to be publicly listed.',
    'There is absolutely no assumption that you are ready to sell. Buyers create profiles describing what they are looking for, and homeowners can privately add their homes to see whether there may be a match. Your address and identity are not shown to buyers, and nothing progresses without your consent.',
    'We are a Noosa local Territory Growth Partner for SecretHomes. Our role is to help you understand your options, explore any genuine buyer interest and support you locally if you decide you would like to take the conversation further. You remain completely in control of what happens next.',
]


# ------------------------------------------------------------------ HOME
def home(root):
    hero_img = img(root, 'noosa-main-beach-aerial-golden-hour', 'Aerial view of Noosa Main Beach and Laguna Bay at golden hour',
                   sizes='100vw', lazy=False, default=1700)
    port = MAN['noosa-main-beach-aerial-golden-hour-portrait']
    port_set = ', '.join('%s %dw' % (src(root, 'noosa-main-beach-aerial-golden-hour-portrait', v[0]), v[0]) for v in port)
    return '''<section class="hero">
  <div class="hero-media">
    <picture>
      <source media="(max-width: 767px)" srcset="{port_set}" sizes="100vw" width="800" height="1000">
      {hero_img}
    </picture>
  </div>
  <div class="wrap hero-wrap">
    <div class="hero-card">
      <span class="label">Noosa, Queensland</span>
      <h1>Boutique Real Estate in Noosa</h1>
      <p class="hero-tag"><em>Property is personal.</em> So is the way we sell it.</p>
      <p class="hero-sub">Your Property. Your Priorities. Our Commitment.</p>
      <div class="btn-row">
        <a class="btn" href="{root}contact.html?interest=appraisal#enquiry">Request a property appraisal</a>
        <a class="btn btn-ghost" href="{root}properties.html">View properties</a>
      </div>
    </div>
  </div>
</section>

<section class="wrap" aria-label="About Mandy Arikan at a glance">
  <ul class="facts">
    <li><b>35+ years</b> in sales</li>
    <li><b>16 years</b> living in Noosa</li>
    <li><b>$4.75M</b> sale in Tewantin</li>
    <li><b>Licensed agent</b> Property Sales and Buyers Agency</li>
  </ul>
</section>

<section class="section">
  <div class="wrap split">
    <div class="c-1-7 reveal">
      <span class="label">A boutique approach</span>
      <p class="lede">We created Olive &amp; Stone Property Noosa around a simple belief: <em>great real estate service starts with genuinely understanding people.</em></p>
    </div>
    <div class="c-8-12 reveal" style="padding-top:clamp(0px,4vw,62px)">
      <p>As a boutique real estate business, we offer a more personal property selling service, where clients have direct access to experienced advice, honest communication and a carefully considered approach from the first conversation through to settlement.</p>
      <p><a class="link" href="{root}about.html">Meet Mandy Arikan</a></p>
    </div>
  </div>
</section>

<section class="section-tight bg-ivory">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(32px,5vw,64px)">
      <div class="c-1-7 reveal">
        <span class="label">What makes us different</span>
        <h2>Considered. Tailored. <em>Accountable.</em></h2>
      </div>
    </div>
    {values}
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="panels">
      <a class="panel reveal" href="{root}sell.html">
        <figure class="figure ratio-32">{img_sell}</figure>
        <div class="panel-text">
          <span class="label">Property sales</span>
          <h3>Thinking of <em>selling?</em></h3>
          <p>From your initial property appraisal and advice on preparing your home for sale, through to tailored marketing, buyer engagement and experienced negotiation.</p>
          <span class="link">Selling with Olive &amp; Stone</span>
        </div>
      </a>
      <a class="panel reveal" href="{root}buy.html">
        <figure class="figure ratio-45">{img_buy}</figure>
        <div class="panel-text">
          <span class="label">Buyers agency</span>
          <h3>Looking to buy <em>in Noosa?</em></h3>
          <p>A personal, considered approach to buying, with experienced advice, local knowledge and skilled negotiation.</p>
          <span class="link">Buyers agent service</span>
        </div>
      </a>
    </div>
  </div>
</section>

<section class="section bg-stone">
  <div class="wrap feature">
    <figure class="figure feature-media framed reveal">{img_board}</figure>
    <div class="feature-body reveal">
      <span class="label">New off-market listing</span>
      <h2>9 Kestrel Crescent, <em>Peregian Beach</em></h2>
      <p class="lede">A rare coastal opportunity in a tightly held Peregian Beach location.</p>
      <ul class="points">
        <li>Direct beach access</li>
        <li>Borders a protected koala sanctuary</li>
        <li>585m² allotment</li>
      </ul>
      <p>With an existing home offering flexible living, there is also exciting potential to renovate or redevelop and create your own coastal retreat (STCA).</p>
      <div class="btn-row"><a class="btn" href="{root}properties/9-kestrel-crescent-peregian-beach.html">View the listing</a></div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap split align-center">
    <figure class="figure c-1-5 ratio-34 framed-r reveal">{img_mandy}</figure>
    <div class="c-7-12 reveal">
      <span class="label">Meet Mandy Arikan</span>
      <h2>Passionate. Experienced. <em>Genuine.</em></h2>
      <p class="body-l">“I started Olive &amp; Stone Property Noosa with a simple belief: great real estate service starts with genuinely understanding people.</p>
      <p class="body-l">I wanted to offer something a little different, a more personal approach where clients feel listened to, well informed and supported, with direct access to experienced advice and someone genuinely invested in their outcome.”</p>
      <p style="margin-top:1.6em">{img_sig}</p>
      <p><a class="link" href="{root}about.html">Read Mandy’s story</a></p>
    </div>
  </div>
</section>

<section class="section bg-ivory">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(36px,5vw,72px)">
      <div class="c-1-6 reveal"><span class="label">Client reviews</span><h2>In our clients’ <em>own words</em></h2></div>
    </div>
    <div class="quotes-home">
      {q1}{q2}{q3}
    </div>
    <p style="margin-top:clamp(40px,6vw,72px)"><a class="link" href="{root}reviews.html">Read all reviews</a></p>
  </div>
</section>

<section class="band" style="padding-bottom:var(--section)">
  <div class="band-media">{img_river}</div>
  <div class="wrap">
    <div class="band-card reveal">
      <span class="label">The Noosa lifestyle</span>
      <h2>There is something special about <em>the Noosa lifestyle.</em></h2>
      <p>The natural beauty, the slower moments and the feeling of being somewhere you truly belong. At Olive &amp; Stone, we appreciate that property is about more than a home. It’s about the lifestyle, the memories and the next chapter.</p>
    </div>
  </div>
</section>

{cta}'''.format(
        root=root, hero_img=hero_img, port_set=port_set, values=values_html(),
        img_sell=img(root, 'noosa-heads-waterfront-homes', 'Waterfront homes on a calm inlet at Noosa Heads, framed by casuarina branches', sizes='(min-width: 861px) 56vw, 92vw'),
        img_buy=img(root, 'bright-sunroom-timber-floor', 'Bright sunroom with timber floors, white-framed windows and indoor plants', sizes='(min-width: 861px) 32vw, 92vw'),
        img_board=img(root, 'for-sale-board', 'Olive & Stone Property For Sale board with Mandy Arikan’s name and phone number 0411 572 605', sizes='(min-width: 861px) 38vw, 440px'),
        img_mandy=img(root, 'mandy-arikan-portrait', 'Mandy Arikan, founder and licensed agent at Olive & Stone Property Noosa', sizes='(min-width: 861px) 38vw, 92vw'),
        img_sig=img(root, 'mandy-arikan-signature', 'Mandy Arikan, Licensed Real Estate Agent', sizes='300px', default=480, extra='style="width:min(300px,80%)"'),
        img_river=img(root, 'noosa-river-noosaville-sunset-aerial', 'Aerial view of the Noosa River at Noosaville with moored boats at sunset', sizes='100vw', default=1700),
        q1=quote('mason-court', 'quote-xl'), q2=quote('hilton-esplanade-sellers'), q3=quote('gibson-road'),
        cta=cta(root))


def home_head(root):
    return (preload(root, 'noosa-main-beach-aerial-golden-hour-portrait', media='(max-width: 767px)') + '\n' +
            preload(root, 'noosa-main-beach-aerial-golden-hour', media='(min-width: 768px)'))


# ------------------------------------------------------------------ SELL
CHECKLIST = [
    ('Presentation', ['Look at your home through a buyer’s eyes and ensure it feels welcoming, fresh and well cared for.']),
    ('Declutter', ['Remove excess items and keep spaces open, light and easy to move through.',
                   'Clear shelves, surfaces and wardrobes to create a sense of space and calm.']),
    ('Maintenance', ['Take care of minor repairs such as loose handles, dripping taps or squeaky doors and fix them.',
                     'Check light globes and replace any that are not working.',
                     'Ensure doors, windows and locks are in good working order.',
                     'A well-maintained home gives buyers confidence.']),
    ('Cleaning & detail', ['Give your home a thorough clean, including windows, bathrooms and kitchen.',
                           'Don’t forget the outside areas — patios, decks and driveways.',
                           'Fresh, clean and well-kept spaces always make a strong impression.']),
    ('Garden', ['Mow the lawn, trim hedges and tidy garden beds.',
                'Remove any weeds and add a layer of fresh mulch if needed.',
                'Keep outdoor areas neat, inviting and in keeping with the relaxed Noosa lifestyle.']),
    ('Style', ['Keep the styling simple, natural and elegant, with neutral tones and a few considered touches.',
               'Add fresh flowers or greenery.',
               'Let in natural light and make the most of your home’s best features.',
               'Create a relaxed, coastal feel that resonates with Noosa buyers.']),
]

PREMIERE = [
    ('14 days: pre-market Coming Soon on realestate.com.au', [
        ('p', 'On realestate.com.au, a Coming Soon buyer notification is an alert sent to buyers (and sometimes agents) when a property listed as “Coming Soon” matches their saved search criteria or is promoted through the platform’s notification system.'),
        ('c', 'It tells you that a property is pre-market — already prepared for sale but not yet on the live market — and will be available for viewing or purchase shortly.'),
        ('p', 'This is different from a “New to Market” alert, which is for properties already live. Agents with a Premiere+ subscription can create a Coming Soon listing for up to 14 days before making the property live.'),
        ('p', 'Once the listing is published, the platform sends buyer alerts (via email, in-app, or push) about 24 hours before 3:30 pm AEST in the daily saved-search alert window. These alerts can also appear in the Saved Search section of the website or app, under “Coming soon properties”.'),
        ('c', 'For your Agent, this generates early interest and enquiries before the property is live and builds a “warm list” of potential buyers for the first open home or inspection.')]),
    ('Listing optimisation and insights', [
        ('p', 'Listing Insights is a data and optimisation feature in realestate.com.au’s Premiere+ listings that uses Ignite’s market data to show your Agent how your property is performing compared to similar listings and to suggest improvements for better exposure and engagement.'),
        ('c', 'This occurs on Day 3 of your listing. Your Agent will give you an update.'),
        ('p', 'Listing Insights uses Ignite data to analyse your listing against at least five similar, recently listed properties in the same suburb, property type, bedrooms, and price range.')]),
    ('Listing Bump on realestate.com.au', [
        ('p', 'A Listing Bump moves your property to the top of search results for increased visibility, and can be applied immediately or scheduled by your Agent.'),
        ('c', 'You have 1 Listing Bump that can be used when prompted from Day 7.'),
        ('p', 'Premiere listings automatically rotate to the top every 15 days, which is separate from a Listing Bump. An extra Listing Bump is available for Buy, Land, and Rural listings that have been online for more than 50 days and have already used their first bump.')]),
    ('What an eBrochure does on realestate.com.au', [
        ('p', 'An eBrochure on realestate.com.au is a targeted email campaign that delivers a property listing directly to the inbox of people most likely to be interested in it.'),
        ('p', 'When you book an eBrochure for an on-market listing, the system uses realestate.com.au’s matching technology to identify active buyers, renters, or sellers who meet certain criteria — such as searching for similar properties in the same or nearby areas, their preferred location, price range, property features, and past engagement with listings. Instead of sending to all property seekers, the eBrochure is sent only to this tailored audience, aiming for higher-quality enquiries rather than broad distribution.'),
        ('c', 'You have 2 e-brochures. The first will be sent at Day 7 by realestate.com.au. The second will be sent when prompted by your Agent (usually around Day 14).')]),
]


def sell(root):
    crumbs = [('index.html', 'Home'), ('sell.html', 'Selling')]
    groups = ''.join('<div class="check-group reveal"><h3>%s</h3><ul class="checklist">%s</ul></div>' % (
        e(t), ''.join('<li>%s</li>' % i for i in items)) for t, items in CHECKLIST)
    prem = ''.join('<li class="reveal"><div><h3>%s</h3>%s</div></li>' % (
        t, ''.join(('<p class="callout">%s</p>' if k == 'c' else '<p>%s</p>') % x for k, x in parts)) for t, parts in PREMIERE)
    secret = ''.join('<p>%s</p>' % p for p in SECRET_HOMES)
    return '''{head}

<section class="section">
  <div class="wrap split">
    <div class="c-1-7 reveal">
      <p class="lede">A successful property sale takes more than finding a buyer. It takes <em>experience, strategy and strong negotiation.</em> Because the details matter, and so does the person negotiating on your behalf.</p>
    </div>
    <div class="c-8-12 reveal">
      <p>From your initial property appraisal and advice on preparing your home for sale, through to tailored marketing, buyer engagement and experienced negotiation, we remain personally invested in achieving the best possible outcome.</p>
      <p>We understand that selling a home is rarely just about property. It is about people, lifestyle, opportunity and the next chapter.</p>
      <div class="btn-row"><a class="btn" href="#appraisal">Request a property appraisal</a></div>
    </div>
  </div>
</section>

<section class="section-tight bg-ivory">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(32px,5vw,64px)">
      <div class="c-1-7 reveal">
        <span class="label">Our approach</span>
        <h2>What makes Olive &amp; Stone Property Noosa <em>different</em></h2>
      </div>
    </div>
    {values}
  </div>
</section>

<section class="section">
  <div class="wrap split align-center">
    <figure class="figure c-1-5 ratio-45 framed reveal">{img_sofa}</figure>
    <div class="c-7-12 reveal">
      <span class="label">A designer’s eye</span>
      <h2>Presentation advice is <em>part of the service</em></h2>
      <p class="body-l">Mandy is a qualified interior designer who has styled numerous homes for sale and Airbnb properties, so presentation advice is part of the service.</p>
      <p><a class="link" href="#selling-journey">See the preparation checklist</a></p>
      <p><a class="link" href="{root}guides/preparing-noosa-home-for-sale.html">Interior design and styling tips</a></p>
    </div>
  </div>
</section>

<section class="section bg-ivory" id="selling-journey">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(36px,5vw,64px)">
      <div class="c-1-6 reveal">
        <span class="label">Your selling journey</span>
        <h2>Preparing your home <em>to sell</em></h2>
      </div>
      <div class="c-8-12 reveal">
        <p>Every property journey is different. Our guide is here to help you understand what to expect, how to prepare and what to consider along the way, making your selling experience as smooth and considered as possible.</p>
        <p class="muted">Your checklist for a successful sale.</p>
      </div>
    </div>
    <div class="checklist-groups">{groups}</div>
    <div class="split" style="margin-top:clamp(36px,5vw,64px)">
      <div class="c-1-6 reveal">
        <p class="callout" style="margin-top:0">“If you’re considering selling, preparation matters. A Bank Valuation and Building &amp; Pest Inspection Report can offer buyers greater transparency and confidence when making an offer.”<br><span class="muted">Mandy Arikan</span></p>
      </div>
      <div class="c-8-12 reveal">
        <span class="mini-label" style="display:block">Take it with you</span>
        <div class="downloads" style="margin-top:.6em">{dl_prep}</div>
      </div>
    </div>
  </div>
</section>

<section class="section" id="premiere-plus">
  <div class="wrap split">
    <div class="c-1-4 sticky-col reveal">
      <span class="label">Marketing your property</span>
      <h2>realestate.com.au <em>Premiere+</em></h2>
      <p>How a Premiere+ listing works across your campaign, from the pre-market period through to the eBrochures sent to matched buyers.</p>
      <div class="downloads">{dl_prem}</div>
    </div>
    <div class="c-6-12">
      <ol class="steps">{prem}</ol>
    </div>
  </div>
</section>

<section class="section bg-olive" id="off-market">
  <div class="wrap split">
    <div class="c-1-5 reveal">
      <span class="label">An off-market option</span>
      <h2>Explore your options, <em>privately</em></h2>
      <p class="lede" style="color:var(--cream)">Human First. Always.</p>
    </div>
    <div class="c-7-12 reveal">
      {secret}
      <ul class="points">
        <li>Noosa Heads</li><li>Sunrise Beach</li><li>Peregian Beach</li>
      </ul>
      <p class="muted" style="color:#d8d0ba">Olive &amp; Stone Property Noosa is the SecretHomes Territory Growth Partner for these three suburbs.</p>
      <p><a class="link" href="{root}guides/off-market-property-sales-noosa-peregian-beach.html">How off-market sales work in Noosa</a></p>
      <div class="btn-row">
        <a class="btn" href="{root}contact.html">Talk to Mandy about SecretHomes</a>
        <a class="btn btn-ghost" href="https://app.secrethomes.co/" target="_blank" rel="noopener">Visit SecretHomes</a>
      </div>
    </div>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(36px,5vw,72px)">
      <div class="c-1-6 reveal"><span class="label">Seller reviews</span><h2>From people who have <em>sold with Mandy</em></h2></div>
    </div>
    <div class="quote-cols">{q1}{q2}{q3}</div>
    <p style="margin-top:clamp(40px,6vw,72px)"><a class="link" href="{root}reviews.html">Read all reviews</a></p>
  </div>
</section>

<section class="section bg-stone" id="appraisal">
  <div class="wrap split">
    <div class="c-1-5 reveal">
      <span class="label">Property appraisal</span>
      <h2>Request an appraisal of <em>your Noosa property</em></h2>
      <p>We take the time to understand your property, your objectives and the market before recommending the right approach.</p>
      <ul class="big-contact"><li><a href="{tel}">{phone}</a></li></ul>
    </div>
    <div class="c-6-12 reveal"><div class="form-panel">{form}</div></div>
  </div>
</section>'''.format(
        head=page_head(root, crumbs, 'Property sales', 'Selling Your Noosa Property',
                       '<p>We deliberately keep our business personal. This means taking the time to listen, understanding what matters most to you and making sure every decision is guided by your individual needs rather than a one-size-fits-all approach.</p>',
                       'light-filled-living-room', 'Light-filled living room styled with a curved linen sofa, jute rug and natural timber'),
        values=values_html(), root=root, groups=groups, prem=prem, secret=secret, tel=TEL, phone=PHONE,
        img_sofa=img(root, 'linen-sofa-and-stone-vase', 'Detail of a linen sofa with a woven throw beside a stone vase', sizes='(min-width: 861px) 38vw, 92vw'),
        dl_prep=download(root, 'preparing-your-home-to-sell-checklist.pdf', 'Preparing Your Home to Sell checklist', '6.5 MB'),
        dl_prem=download(root, 'realestate-com-au-premiere-plus-brochure.pdf', 'Premiere+ brochure', '5.3 MB'),
        q1=quote('mason-court'), q2=quote('azure-court-sellers'), q3=quote('hilton-esplanade-sellers'),
        form=form(root, 'appraisal', 'ap'))


# ------------------------------------------------------------------ BUY
BUY_STEPS = [
    ('Understanding your brief', 'We take the time to understand your lifestyle, property requirements, budget and future plans, creating a tailored search around what matters most to you.'),
    ('Property search and opportunities', 'We source and identify suitable properties, including on-market and off-market opportunities, helping you discover properties you may otherwise overlook.'),
    ('Property assessment and guidance', 'We provide considered feedback, local market insight and comparable sales information to help you make informed purchasing decisions.'),
    ('Negotiation and representation', 'We represent your interests during negotiations, helping you navigate the purchasing process with confidence and a clear understanding of the opportunity.'),
    ('Support through to settlement', 'We coordinate with the relevant parties throughout the transaction, helping keep everything progressing towards settlement.'),
]
BUY_WHY = [
    ('Personal attention', 'A direct relationship with the person representing your interests.'),
    ('Local knowledge', 'Understanding the Noosa property market and the lifestyle that makes this region so desirable.'),
    ('Experienced negotiation', 'Decades of experience in sales, communication and achieving successful outcomes.'),
    ('Considered advice', 'Taking the time to assess opportunities rather than simply finding a property.'),
    ('Tailored service', 'Every buyer has different priorities, and our approach reflects that.'),
]
GUIDES = [
    dict(img='guide-first-home', alt='Cover of the guide Six Things to Consider When Buying Your First Home',
         kicker='Guide one', title='Six things to consider <em>when buying your first home</em>', intro='',
         points=[('Explore your entitlements', 'Find out what support may be available in Queensland, such as government grants, transfer duty concessions or eligible home deposit schemes.'),
                 ('Understand your budget', 'Know what you can comfortably afford, including your borrowing capacity, deposit, repayments and additional purchasing costs.'),
                 ('Set realistic expectations', 'Your first home doesn’t have to be your forever home. Consider what will suit your current lifestyle and future plans.'),
                 ('Define your priorities', 'Be clear on your must-haves, preferred locations and the features that are important to you, and where you’re happy to be flexible.'),
                 ('Surround yourself with the right people', 'A trusted mortgage broker, solicitor or conveyancer and a knowledgeable real estate agent can make the process considerably easier.'),
                 ('Take your time', 'Research the market, compare properties and make informed decisions with confidence.')],
         close='<strong>The right home begins with the right guidance.</strong> Whether you’re just starting to explore your options or ready to take the next step, I’d love to help you navigate the journey.',
         file='six-things-to-consider-when-buying-your-first-home.pdf', dl='Six Things to Consider When Buying Your First Home', size='12.4 MB'),
    dict(img='guide-choosing-an-apartment', alt='Cover of the guide Considerations When Choosing an Apartment',
         kicker='Guide two', title='Considerations <em>when choosing an apartment</em>',
         intro='Apartment ownership can offer an appealing way to enjoy a particular location or make a property investment. Before committing, it’s worth understanding how the building operates, what you’ll be responsible for and whether the property makes sense for your plans.',
         points=[('Know how the building is run', 'Review the body corporate arrangements, levies, financial position, maintenance plans and any upcoming major works.'),
                 ('Choose a location that works', 'Consider the neighbourhood, surrounding development, noise, transport and how easily you can access the places you visit regularly.'),
                 ('Look into the building’s security', 'Assess entry arrangements, visitor access, lighting, parking and the general condition of shared areas.'),
                 ('Consider how the apartment lives', 'Think about orientation, ventilation, privacy, storage, noise between apartments and how practical the layout will be day to day.'),
                 ('Do your investment homework', 'If renting the property is part of your plan, examine likely rental income, tenant demand, ongoing costs and the building’s longer-term appeal.')],
         close='<strong>A property choice worth considering.</strong> The right apartment is one that makes sense beyond the initial purchase. Take the time to understand the property, the building and the lifestyle it offers before deciding whether it’s the right fit.',
         file='considerations-when-choosing-an-apartment.pdf', dl='Considerations When Choosing an Apartment', size='3.0 MB'),
    dict(img='guide-before-you-make-an-offer', alt='Cover of the guide Before You Make an Offer, Key Things to Know',
         kicker='Guide three', title='Before you make an offer: <em>key things to know</em>',
         intro='Falling in love with a property is one thing, but taking a few practical steps before you make an offer can help you make a confident and well-informed decision.',
         points=[('Assess the property’s condition', 'Take a closer look at the home’s overall condition, age and any future maintenance that may be needed.'),
                 ('Check recent market activity', 'Review comparable sales in the area to get a clear understanding of current market value.'),
                 ('Arrange key inspections', 'Consider building and pest checks to uncover any potential structural or pest-related issues.'),
                 ('Get your finance in place', 'Confirm your borrowing capacity with a lender and, where possible, secure pre-approval so you’re ready to move forward.'),
                 ('Review the contract', 'Go through the contract details, including key dates and any conditions, so you know exactly what you’re agreeing to.')],
         close='<strong>Make your next move with confidence.</strong>',
         file='before-you-make-an-offer-key-things-to-know.pdf', dl='Before You Make an Offer', size='3.2 MB'),
]


def buy(root):
    crumbs = [('index.html', 'Home'), ('buy.html', 'Buying')]
    steps = ''.join('<li class="reveal"><div><h3>%s</h3><p>%s</p></div></li>' % s for s in BUY_STEPS)
    why = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % w for w in BUY_WHY)
    guides = ''
    for g in GUIDES:
        pts = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % p for p in g['points'])
        guides += '''<article class="guide">
      <div class="guide-aside reveal">
        {cover}
        <span class="label">{kicker}</span>
        {dl}
      </div>
      <div class="guide-main reveal">
        <h3>{title}</h3>
        {intro}
        <dl class="deflist">{pts}</dl>
        <p style="margin-top:1.4em">{close}</p>
      </div>
    </article>'''.format(cover=img(root, g['img'], g['alt'], sizes='250px', cls='guide-cover', default=320),
                         kicker=g['kicker'], title=g['title'], intro='<p class="body-l">%s</p>' % g['intro'] if g['intro'] else '',
                         pts=pts, close=g['close'], dl=download(root, g['file'], g['dl'], g['size']))
    return '''{head}

<section class="section">
  <div class="wrap split align-center">
    <div class="c-1-6 reveal">
      <p class="lede">Whether you’re relocating to Noosa, looking for a lifestyle change, purchasing an investment or searching for your next home, <em>buying property can be a significant decision.</em></p>
      <p style="margin-top:1.6em">At Olive &amp; Stone Property Noosa, we offer a personal, considered approach to buying. We take the time to understand what matters to you, identify opportunities that align with your needs and guide you through the process with experienced advice, local knowledge and skilled negotiation.</p>
      <p>From the initial search through to negotiations and settlement, our focus is on making your property purchase a more informed, considered and rewarding experience.</p>
      <p><a class="link" href="{root}guides/buyers-agent-noosa.html">Do you need a buyers agent in Noosa?</a></p>
      <div class="btn-row"><a class="btn" href="{root}contact.html?interest=buying#enquiry">Talk to Mandy about buying</a></div>
    </div>
    <figure class="figure c-8-12 ratio-45 framed-r reveal">{img_track}</figure>
  </div>
</section>

<section class="section-tight bg-ivory">
  <div class="wrap split">
    <div class="c-1-4 sticky-col reveal">
      <span class="label">Buyers agent service</span>
      <h2>What we can <em>do for you</em></h2>
    </div>
    <div class="c-6-12"><ol class="steps">{steps}</ol></div>
  </div>
</section>

<section class="section">
  <div class="wrap split">
    <div class="c-1-5 reveal">
      <span class="label">Why choose Olive &amp; Stone Property Noosa?</span>
      <h2>A more personal approach to <em>buying property</em></h2>
      <p class="body-l">“With more than 35 years of sales experience and 16 years of local knowledge, I bring a combination of communication, strategy, negotiation and a genuine understanding of property and lifestyle.”</p>
      <p class="muted">Mandy Arikan</p>
    </div>
    <div class="c-7-12 reveal">
      <dl class="deflist">{why}</dl>
      <p class="lede" style="margin-top:1.4em">Our focus is simple: to make your property journey feel <em>personal, informed and well considered.</em></p>
    </div>
  </div>
</section>

<section class="section bg-ivory" id="buying-journey">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(24px,4vw,48px)">
      <div class="c-1-6 reveal"><span class="label">Your buying journey</span><h2>Three guides for <em>buyers</em></h2></div>
      <div class="c-8-12 reveal"><p>Every property journey is different, and buying a home is about more than finding the right property. From understanding your finances and preparing for the search to navigating offers, contracts and settlement, we’re here to help you feel informed, prepared and confident at every step.</p>
      <p><a class="link" href="{root}guides/peregian-beach-vs-sunrise-beach-vs-tewantin.html">Choosing the right Noosa suburb</a></p></div>
    </div>
    {guides}
  </div>
</section>

<section class="section bg-stone" id="buyer-briefs">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(32px,5vw,60px)">
      <div class="c-1-6 reveal">
        <span class="label">For homeowners</span>
        <h2>Current <em>buyer briefs</em></h2>
      </div>
      <div class="c-8-12 reveal">
        <p>Our Buyer Briefs provide an insight into the genuine property requirements of buyers we are currently working with. Our hope is to create meaningful connections between buyers and homeowners who may be considering selling, including opportunities that may exist before a property is publicly marketed.</p>
        <p class="lede">Your property may be just what someone is looking for.</p>
      </div>
    </div>
    <article class="brief reveal">
      <div class="brief-head">
        <h3>Buyer: The Macdonald Family</h3>
        <span class="mini-label" style="margin:0">Date added: December 2026</span>
      </div>
      <p class="body-l"><span class="mini-label" style="display:block">Brief</span>Downsizing and relocating from NSW to be closer to son and grandchildren who live inland from Maroochydore.</p>
      <dl class="brief-grid">
        <div><dt>Preferred location</dt><dd>Maroochydore, Coolum, Peregian Beach, Sunrise Beach</dd></div>
        <div><dt>Budget</dt><dd>Up to $2M</dd></div>
        <div><dt>Property type</dt><dd>House, Duplex, Spacious Unit</dd></div>
        <div><dt>Bedrooms</dt><dd>3</dd></div>
      </dl>
      <span class="mini-label" style="display:block">Key requirements</span>
      <ul class="ticks">
        <li>View of ocean or water</li>
        <li>Walk to beach or canal</li>
        <li>Balcony or deck for BBQs and morning coffee</li>
        <li>Happy to undertake minor works, but not seeking a property that requires renovation.</li>
      </ul>
      <p class="note" style="margin-top:1.8em">If you are considering selling and have a property you think may suit our buyers, please get in touch with Mandy on <a href="{tel}">{phone}</a>.</p>
      <div class="btn-row"><a class="btn" href="{root}contact.html?interest=brief#enquiry">I may have a property</a></div>
    </article>
  </div>
</section>

<section class="section">
  <div class="wrap">
    <div class="split" style="margin-bottom:clamp(36px,5vw,72px)">
      <div class="c-1-6 reveal"><span class="label">Buyer reviews</span><h2>From people who have <em>bought with Mandy</em></h2></div>
    </div>
    <div class="quote-cols">{q1}{q2}{q3}{q4}</div>
    <p style="margin-top:clamp(40px,6vw,72px)"><a class="link" href="{root}reviews.html">Read all reviews</a></p>
  </div>
</section>

{cta}'''.format(
        head=page_head(root, crumbs, 'Buyers agency', 'Buyers Agent Service in Noosa',
                       '<p class="body-l">Finding the right property is about more than the search. It’s about making the right move.</p>',
                       'little-cove-noosa-through-trees', 'Little Cove at Noosa Heads seen through the trees of the headland'),
        root=root, steps=steps, why=why, guides=guides, tel=TEL, phone=PHONE,
        img_track=img(root, 'noosa-national-park-coastal-track', 'Paved coastal track through eucalyptus forest in Noosa National Park', sizes='(min-width: 861px) 38vw, 92vw', widths=[480, 800]),
        q1=quote('moorhen-place'), q2=quote('azure-court-buyer'), q3=quote('gibson-road'), q4=quote('hilton-esplanade-buyers'),
        cta=cta(root))
