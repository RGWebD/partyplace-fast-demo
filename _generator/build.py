#!/usr/bin/env python3
# My Party Place — fast demo generator. Run: python3 build.py  (writes ../site)
import os, json, html, shutil
HERE=os.path.dirname(os.path.abspath(__file__)); OUT=os.path.join(HERE,'..','site') if os.path.isdir(os.path.join(HERE,'..','site')) else os.path.join(HERE,'..')
BASE='https://rgwebd.github.io/partyplace-fast-demo/'
CID='14435166513289632431'
GBP=f'https://www.google.com/maps?cid={CID}'
PHONE='(904) 813-8287'; TEL='+19048138287'; EMAIL='MyPartyPlaceInc@Yahoo.com'
FB='https://www.facebook.com/mypartyplaceinc'
NAME='My Party Place'
ADDR='11199 Lake Bluff Rd, Jacksonville, FL 32257'
EVENTGUARD='https://www.eventguard.ai/venues/my-party-place'
e=html.escape

IMG={ # key: (alt, w, h)
'lake':('Lakeside lawn with white ceremony chairs facing the spring-fed lake and gazebo at My Party Place',2000,1325),
'volleyball':('Guests playing on the sand volleyball court beside the BBQ pavilion',2000,1125),
'pool':('The clear blue pool and brick deck at My Party Place',1050,1400),
'pool2':('Guests enjoying the pool on a sunny day',1050,1400),
'tent':('White party tent set up on the lawn with tables underneath',1050,1400),
'playground':('Wooden playground with a yellow slide on the lawn',1600,1200),
'slide':('Child on the yellow playground slide',1050,1400),
'tables':('Round tables with black linens set on the lawn for a private party',1600,1200),
'w-table':('Wedding reception table with glassware, napkins and place settings',1600,1068),
'w-table2':('Set reception table with white linens and fans as favors',1600,1068),
'w-dress':('Wedding dress hanging in a window',1600,1068),
'w-aisle':('Bride walking across the brick patio by the pool on her wedding day',1600,1067),
'w-reception':('Wedding reception tables on the lawn in front of the gazebo',1600,1067),
'w-dance':('Wedding guests dancing on a dance floor beside the pool',1600,1067),
'w-couple':('Bride and groom smiling at their reception table',1400,933),
'w-couple2':('Bride and groom laughing with guests at the pool',1400,933),
'w-bw':('Black and white portrait of a couple among the reeds at My Party Place',1400,1143),
'w-arch':('Bride and groom under a red wedding arch decorated with white flowers',951,1000),
}
def img(k,cls='',eager=False,sizes='100vw'):
    a,w,h=IMG[k]
    return f'<img class="{cls}" src="img/{k}.webp" width="{w}" height="{h}" alt="{e(a)}" {"fetchpriority=high" if eager else "loading=lazy decoding=async"}>'

NAV=[('index.html','Home'),('events.html','Events'),('pricing.html','Pricing'),('gallery.html','Gallery'),('about.html','About'),('reviews.html','Reviews'),('contact.html','Contact')]

LOGO='''<svg class="logo-mark" viewBox="0 0 64 64" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6B94A"/><stop offset="1" stop-color="#E8643C"/></linearGradient></defs><circle cx="32" cy="32" r="30" fill="#0B3B3C"/><path d="M12 36a20 20 0 0 1 40 0z" fill="url(#lg)"/><path d="M8 40q6-4 12 0t12 0 12 0 12 0" fill="none" stroke="#9FD8CF" stroke-width="3" stroke-linecap="round"/><path d="M12 48q6-4 12 0t12 0 12 0 8-2" fill="none" stroke="#5FB3A8" stroke-width="3" stroke-linecap="round"/><path d="M14 18q18 8 36 0" fill="none" stroke="#FBF6EA" stroke-width="1.6"/><path d="M20 20.5l3 5 3-3.6zM30 22.3l3 5 3-4.6zM40 21.5l3 5 3-4z" fill="#F2B544"/></svg>'''

def logo_svg_file():
    return '''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><defs><linearGradient id="lg" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#F6B94A"/><stop offset="1" stop-color="#E8643C"/></linearGradient></defs><circle cx="32" cy="32" r="30" fill="#0B3B3C"/><path d="M12 36a20 20 0 0 1 40 0z" fill="url(#lg)"/><path d="M8 40q6-4 12 0t12 0 12 0 12 0" fill="none" stroke="#9FD8CF" stroke-width="3" stroke-linecap="round"/><path d="M12 48q6-4 12 0t12 0 12 0 8-2" fill="none" stroke="#5FB3A8" stroke-width="3" stroke-linecap="round"/><path d="M14 18q18 8 36 0" fill="none" stroke="#FBF6EA" stroke-width="1.6"/><path d="M20 20.5l3 5 3-3.6zM30 22.3l3 5 3-4.6zM40 21.5l3 5 3-4z" fill="#F2B544"/></svg>'''

HOURS_NOTE='Call to check availability'

def ld_base():
    return {"@context":"https://schema.org","@type":["EventVenue","LocalBusiness"],"@id":BASE+"#venue","name":"My Party Place, Inc","url":BASE,
     "telephone":"+1-904-813-8287","email":EMAIL,"image":BASE+"img/lake.webp","logo":BASE+"logo.svg",
     "description":"Lakeside outdoor event venue in Mandarin, Jacksonville, Florida on a 5-acre spring-fed lake with a pool, BBQ pavilion, sand volleyball court and playground. Weddings, company picnics and private parties.",
     "address":{"@type":"PostalAddress","streetAddress":"11199 Lake Bluff Rd","addressLocality":"Jacksonville","addressRegion":"FL","postalCode":"32257","addressCountry":"US"},
     "geo":{"@type":"GeoCoordinates","latitude":30.1694254,"longitude":-81.5680629},
     "hasMap":GBP,"sameAs":[GBP,FB],"areaServed":{"@type":"City","name":"Jacksonville"},
     "amenityFeature":[{"@type":"LocationFeatureSpecification","name":n,"value":True} for n in ["5-acre spring-fed lake","Pool","BBQ pavilion","Sand volleyball court","Playground","Catch-and-release fishing","Canoeing","Wheelchair accessible entrance","Wheelchair accessible parking","Wheelchair accessible restroom"]],
     "founder":[{"@type":"Person","name":"Bill Shrewsbury"},{"@type":"Person","name":"Reba Shrewsbury"}]}

REVIEWS=[
 ("If you\u2019re looking for a venue with character, warmth, and truly wonderful people to work with, I highly recommend this place.","Lauren Addison","Local Guide"),
 ("Just had our company summer party here and it was AMAZING!","Traci","Buehler A/C"),
 ("Unreal experience. Great hosts. Very friendly, welcoming and informative. 10/10 would recommend.","Paul Hewitt","Local Guide"),
 ("Very beautiful layout, multiple fun things to do and very friendly fun people who put this all together, would definitely like to come here again.","Morefiend74","Local Guide"),
]

def head(title,desc,page,extra_ld=None,crumbs=None):
    ld=[ld_base()]
    if crumbs:
        ld.append({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":BASE+u} for i,(n,u) in enumerate(crumbs)]})
    if extra_ld: ld+=extra_ld
    url=BASE+('' if page=='index.html' else page)
    ldh=''.join(f'<script type="application/ld+json">{json.dumps(x,ensure_ascii=False)}</script>' for x in ld)
    return f'''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title><meta name="description" content="{e(desc)}"><meta name="robots" content="noindex,nofollow"><link rel="canonical" href="{url}">
<meta property="og:type" content="website"><meta property="og:title" content="{e(title)}"><meta property="og:description" content="{e(desc)}"><meta property="og:url" content="{url}"><meta property="og:image" content="{BASE}img/lake.webp"><meta name="theme-color" content="#0B3B3C">
<link rel="icon" href="logo.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;700&family=Fraunces:opsz,wght@9..144,600;9..144,800;9..144,900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">{ldh}</head>'''

def header(page):
    nav=''.join(f'<a href="{u}"{" aria-current=page" if u==page else ""}>{t}</a>' for u,t in NAV)
    return f'''<body><a class="skip" href="#main">Skip to content</a>
<header class="site-header" id="top"><div class="wrap hdr"><a class="brand" href="index.html" aria-label="My Party Place home">{LOGO}<span class="brand-t"><b>My Party Place</b><small>Lakeside events · Mandarin</small></span></a>
<nav class="nav" id="nav" aria-label="Main">{nav}</nav>
<a class="btn btn-call hdr-call" href="tel:{TEL}"><span aria-hidden="true">&#9742;</span> {PHONE}</a>
<button class="burger" id="burger" aria-label="Menu" aria-expanded="false" aria-controls="nav"><i></i><i></i><i></i></button></div></header><main id="main">'''

def footer():
    nav=''.join(f'<li><a href="{u}">{t}</a></li>' for u,t in NAV)
    return f'''</main>
<footer class="foot"><div class="wrap fgrid"><div><a class="brand brand-f" href="index.html">{LOGO}<span class="brand-t"><b>My Party Place</b><small>THE place for your next event</small></span></a>
<p class="fsmall">A lakeside outdoor venue in the heart of Mandarin, Jacksonville. Weddings, company picnics and private parties.</p></div>
<div><h4>Pages</h4><ul>{nav}</ul></div>
<div><h4>Visit &amp; contact</h4><ul class="fc"><li>{ADDR}</li><li><a href="tel:{TEL}">{PHONE}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li><li>{HOURS_NOTE}</li><li><a href="{GBP}" target="_blank" rel="noopener">My Party Place on Google</a></li><li><a href="{FB}" target="_blank" rel="noopener">Facebook</a></li></ul></div></div>
<div class="wrap fbar"><span>&copy; 2026 My Party Place, Inc. All rights reserved.</span><span>Website design preview by RGWebD</span></div></footer>
<div class="callbar"><a href="tel:{TEL}">Call {PHONE}</a></div>
<a class="badge" id="badge" href="https://www.rgwebd.com" target="_blank" rel="noopener" aria-label="Design preview by RGWebD"><span>Design preview by RGWebD</span><button type="button" id="badgex" aria-label="Dismiss">&times;</button></a>
<div class="lb" id="lb" hidden role="dialog" aria-label="Photo viewer"><button class="lbx" id="lbx" aria-label="Close">&times;</button><button class="lbp" id="lbp" aria-label="Previous">&#8249;</button><img id="lbi" alt=""><button class="lbn" id="lbn" aria-label="Next">&#8250;</button></div>
<script src="site.js" defer></script></body></html>'''

def page(fn,title,desc,body,crumbs=None,extra_ld=None):
    h=head(title,desc,fn,extra_ld,crumbs)+header(fn)+body+footer()
    open(os.path.join(OUT,fn),'w').write(h)

def stars(): return '<span class="stars" aria-hidden="true">★★★★★</span>'
def trust():
    return f'<a class="trust" href="{GBP}" target="_blank" rel="noopener">{stars()}<b>4.8</b> on Google</a>'

def cta_band():
    return f'''<section class="cta"><div class="wrap cta-in rv"><h2>Let&rsquo;s plan your day at the lake.</h2><p>Call or send a note with your date and guest count. Bill &amp; Reba will check availability and help you plan.</p><div class="btns"><a class="btn btn-call" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-ghost" href="contact.html">Email your date</a></div></div></section>'''

def reviews_band(n=3):
    cards=''.join(f'<figure class="rcard rv"><blockquote>&ldquo;{e(q)}&rdquo;</blockquote><figcaption><b>{e(a)}</b> · {e(r)}</figcaption></figure>' for q,a,r in REVIEWS[:n])
    return f'''<section class="sec sec-sand"><div class="wrap"><div class="sec-h rv"><span class="eye">What guests say</span><h2>Loved by families, couples and companies</h2><p class="trustline">{trust()} <a class="lnk" href="{GBP}" target="_blank" rel="noopener">Read our reviews on Google</a></p></div><div class="rgrid">{cards}</div></div></section>'''

# ---------------- HOME ----------------
def home():
    marq=['Weddings','Company picnics','Birthday parties','Graduations','Team building','Holiday parties','Anniversaries','Welcome-back parties','Employee appreciation','Just because']
    mq=''.join(f'<span>{m}</span><i aria-hidden="true">✦</i>' for m in marq)
    feats=[('pool','Pool &amp; lawn','A beautiful pool with lounge chairs and bistro seating, steps from open lawn.'),
           ('volleyball','Games &amp; BBQ pavilion','Sand volleyball, corn hole, ping-pong and basketball, plus a BBQ pavilion for the cookout.'),
           ('playground','Playground','Room for the kids to run, slide and swing while the grown-ups visit.')]
    fh=''.join(f'<article class="fcard rv"><div class="fimg">{img(k)}</div><h3>{t}</h3><p>{d}</p></article>' for (k,t,d) in feats)
    ev=[('w-reception','Weddings','Budget-friendly, beautiful, and ready for your ceremony and reception.','events.html#weddings'),
        ('tables','Company events','Picnics, team building, holiday functions and employee appreciation.','events.html#corporate'),
        ('tent','Private parties','Birthdays, graduations, anniversaries and just-because celebrations.','events.html#parties')]
    evh=''.join(f'<a class="ecard rv" href="{u}">{img(k)}<div class="ecap"><h3>{t}</h3><p>{d}</p><span class="more">Explore &rarr;</span></div></a>' for k,t,d,u in ev)
    body=f'''<section class="hero"><div class="hero-bg">{img('lake','',True)}</div><div class="hero-shade"></div><div class="wrap hero-in">
<span class="eye eye-l">Lakeside event venue · Mandarin, Jacksonville</span>
<h1>A little bit of country, <em>right in the city.</em></h1>
<p class="lead">Host your wedding, company picnic or party on a 5-acre spring-fed lake with a pool, BBQ pavilion, sand volleyball and room to roam.</p>
<div class="btns"><a class="btn btn-call" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-ghost-l" href="pricing.html">See pricing</a></div>
<div class="chips">{trust()}<span class="chip">Wheelchair-accessible entrance</span><span class="chip">Owner-hosted</span></div></div></section>
<div class="marq" aria-hidden="true"><div class="marq-t">{mq}{mq}</div></div>
<section class="sec"><div class="wrap"><div class="sec-h rv"><span class="eye">The grounds</span><h2>One property. Endless ways to celebrate.</h2><p>Our beautiful property sits in the heart of Mandarin on a 5-acre spring-fed lake with rolling green hill and crystal clear, fresh water. Fish catch-and-release (bring your own poles) or take a canoe out.</p></div><div class="fgrid3">{fh}</div></div></section>
<section class="sec sec-deep"><div class="wrap"><div class="sec-h rv"><span class="eye eye-l">Events we host</span><h2 class="w">Your party. Our place.</h2></div><div class="egrid">{evh}</div></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><span class="eye">Why My Party Place</span><h2>Hosts who treat your event like family</h2>
<ul class="ticks"><li><b>Do it all, or let us help.</b> Rent just the place, or have us assist so your event is stress-free and seamless.</li><li><b>Room to spread out.</b> We&rsquo;re primarily an outdoor venue with lots of space for your guests.</li><li><b>Plenty to do.</b> Pool, lake, volleyball, corn hole, ping-pong, basketball and a playground on site.</li><li><b>Flexible for your event.</b> Approved outside licensed caterers and outside DJs and bands are welcome.</li></ul>
<div class="btns"><a class="btn btn-solid" href="about.html">Meet Bill &amp; Reba</a></div></div>
<div class="duo rv">{img('slide','d1')}{img('w-couple','d2')}</div></div></section>
{reviews_band(3)}
{cta_band()}'''
    page('index.html','My Party Place | Lakeside Event Venue in Mandarin, Jacksonville FL','Outdoor event venue in Mandarin, Jacksonville on a 5-acre spring-fed lake with a pool, BBQ pavilion and sand volleyball. Weddings, company picnics and private parties. Call (904) 813-8287.',body)

# ---------------- EVENTS ----------------
def events():
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Events</span></nav><span class="eye eye-l">Events &amp; rentals</span><h1>Every kind of celebration, one lakeside setting</h1><p class="lead">What kinds of events can you host at My Party Place? Weddings and receptions, company picnics and team-building days, and private parties of every kind.</p></div></section>
<section class="sec" id="weddings"><div class="wrap split"><div class="rv"><span class="eye">Weddings</span><h2>Can I get married at My Party Place?</h2><p class="qa">Yes. Our grounds are a fabulous wedding and reception location, set on a spring-fed lake with a pool and lawn.</p><p>Looking for a budget-friendly start to your happily-ever-after? My Party Place can provide just the place, or we can help with the fine details of your ceremony and/or reception. Contact us with specifics to learn more about our packages, and ask us about referrals for all your wedding needs.</p><p>Wedding extras you can rent: a wedding arch with linens, greenery and flowers, table centerpieces and flowers, a decorating service and a dance floor.</p><div class="btns"><a class="btn btn-call" href="tel:{TEL}">Call about your date</a></div></div><div class="duo rv">{img('w-arch','d1')}{img('w-aisle','d2')}</div></div></section>
<section class="sec sec-sand" id="corporate"><div class="wrap split rev"><div class="duo rv">{img('tent','d1')}{img('volleyball','d2')}</div><div class="rv"><span class="eye">Company events</span><h2>Do you host company picnics and team-building events?</h2><p class="qa">Yes. We host corporate picnics, employee appreciation events, holiday functions and team-building events.</p><p>Give your people a day outdoors they won&rsquo;t soon forget, with a pool, lake, volleyball, corn hole, ping-pong and basketball on site. It&rsquo;s fun, unique and convenient.</p><ul class="ticks"><li>BYO beer and wine; a licensed bartender is required for service</li><li>Approved outside licensed caterers are permitted</li><li>Outside DJs and bands are permitted</li></ul></div></div></section>
<section class="sec" id="parties"><div class="wrap"><div class="sec-h rv"><span class="eye">Private parties</span><h2>My Party Place is YOUR party place</h2><p class="qa">There&rsquo;s something for everyone. If you love the great outdoors and like thinking outside the box, we&rsquo;d love to host you.</p></div>
<ul class="pills rv"><li>Birthday parties for adults and children</li><li>Team sports parties</li><li>Anniversary parties</li><li>Going-away parties</li><li>Welcome-back parties</li><li>Graduation parties</li><li>Holiday parties</li><li>Just because you want to have a party!</li></ul>
<div class="trio rv">{img('tables')}{img('slide')}{img('pool')}</div><p class="center"><a class="btn btn-solid" href="tel:{TEL}">Call for pricing</a></p></div></section>
<section class="sec sec-deep" id="grounds"><div class="wrap"><div class="sec-h rv"><span class="eye eye-l">On the property</span><h2 class="w">What&rsquo;s on the grounds?</h2></div>
<ul class="gl rv"><li>5-acre spring-fed lake with rolling green hill</li><li>Beautiful pool and lawn area</li><li>Pool-side lounge chairs and bistro seating</li><li>Restroom facility</li><li>Sand volleyball court, corn hole, ping-pong and basketball</li><li>BBQ pavilion</li><li>Playground</li><li>Catch-and-release fishing (bring your own poles)</li><li>Canoeing</li><li>Wheelchair-accessible entrance, parking lot and restroom</li></ul></div></section>
<section class="sec"><div class="wrap"><div class="sec-h rv"><span class="eye">Available to rent</span><h2>Make it easy on yourself</h2></div><ul class="gl gl-l rv"><li>Table linens and table settings (plates, flatware, glasses, flutes)</li><li>Coffee percolator and beverage dispensers</li><li>Wedding arch with linens, greenery and flowers</li><li>Table centerpieces and flowers</li><li>Decorating service</li><li>Dance floor</li></ul></div></section>
{cta_band()}'''
    page('events.html','Weddings, Corporate Events & Private Parties | My Party Place Jacksonville','Host weddings, company picnics, team-building events and private parties on a lakeside property in Mandarin, Jacksonville. Rentals, outside caterers and DJs welcome.',body,[('Home',''),('Events','events.html')])

# ---------------- PRICING ----------------
FAQ=[("How much does it cost to rent My Party Place?","Pricing is based on the number of people and the hours requested. Up to 20 guests is $350, 21-40 guests $550, 41-60 guests $800, 61-80 guests $1,100 and 81-100 guests $1,500. An additional fee of $250 per hour applies, and holiday rates vary."),
 ("Is event insurance required?","Yes. Every booking requires day-of event insurance listing My Party Place as an additional insured. A copy is due no later than 30 days before your event date. Policies can be purchased through our insurance partner, EventGuard, and proof of coverage is automatically sent to us."),
 ("Can I bring my own caterer or alcohol?","Approved outside licensed caterers are permitted. For beer and wine, bring your own and have a licensed bartender serve it."),
 ("Can I bring a DJ or band?","Yes. Outside DJs and bands are permitted."),
 ("What can I rent for my event?","Table linens and table settings (plates, flatware, glasses, flutes), a coffee percolator, beverage dispensers, a wedding arch with linens, greenery and flowers, table centerpieces and flowers, a decorating service and a dance floor."),
 ("How do I check availability?","Call (904) 813-8287 or email MyPartyPlaceInc@Yahoo.com with your date, start time and estimated guest count.")]
def pricing():
    rows=[('Up to 20 guests','$350'),('21–40 guests','$550'),('41–60 guests','$800'),('61–80 guests','$1,100'),('81–100 guests','$1,500')]
    tr=''.join(f'<div class="prow"><span>{a}</span><b>{b}</b></div>' for a,b in rows)
    faq=''.join(f'<details class="faq"><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q,a in FAQ)
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Pricing</span></nav><span class="eye eye-l">Pricing</span><h1>Simple pricing, based on your guest count</h1><p class="lead">How much does it cost to host an event here? Pricing is based on the number of people and the hours requested.</p></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><span class="eye">Venue fees</span><h2>Choose your group size</h2><div class="ptable">{tr}</div><p class="note">In addition, an hourly fee of <b>$250 per hour</b> applies. Holiday rates vary. Call to check availability.</p><div class="btns"><a class="btn btn-call" href="tel:{TEL}">Call {PHONE}</a><a class="btn btn-solid" href="contact.html">Email your date</a></div></div>
<div class="rv"><div class="panel"><h3>Event insurance is required</h3><p>All of our guests purchase day-of event insurance listing My Party Place as an additional insured, and provide a copy no later than 30 days before the event date.</p><p>Policies are available through our insurance partner, EventGuard. Proof of coverage is automatically sent to us once purchased.</p><a class="btn btn-solid" href="{EVENTGUARD}" target="_blank" rel="noopener">Get event insurance</a></div>
<div class="panel panel2"><h3>Also available to rent</h3><p>Table linens and settings, coffee percolator, beverage dispensers, wedding arch, centerpieces and flowers, a decorating service and a dance floor.</p></div></div></div></section>
<section class="sec sec-sand"><div class="wrap narrow"><div class="sec-h rv"><span class="eye">Good to know</span><h2>Frequently asked questions</h2></div><div class="rv">{faq}</div></div></section>
{cta_band()}'''
    ld=[{"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in FAQ]}]
    page('pricing.html','Venue Pricing & Event Insurance | My Party Place Jacksonville','My Party Place pricing by guest count: $350 up to 20 guests to $1,500 for 81-100, plus $250 per hour. Event insurance required. Call (904) 813-8287.',body,[('Home',''),('Pricing','pricing.html')],ld)

# ---------------- GALLERY ----------------
def gallery():
    grounds=['lake','volleyball','pool','pool2','tent','playground','slide','tables']
    wed=['w-table','w-table2','w-dress','w-aisle','w-reception','w-dance','w-couple','w-couple2','w-bw','w-arch']
    def tile(k,cat): 
        return f'<button class="gt rv" data-cat="{cat}" data-full="img/{k}.webp" data-alt="{e(IMG[k][0])}" aria-label="Open photo: {e(IMG[k][0])}">{img(k)}</button>'
    tiles=''.join(tile(k,'grounds') for k in grounds)+''.join(tile(k,'weddings') for k in wed)
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Gallery</span></nav><span class="eye eye-l">Photo gallery</span><h1>See the lake, the lawn and the celebrations</h1><p class="lead">Real photos from real events at My Party Place.</p></div></section>
<section class="sec"><div class="wrap"><div class="filters" role="group" aria-label="Filter photos"><button class="on" data-f="all">All</button><button data-f="grounds">The grounds</button><button data-f="weddings">Weddings</button></div><div class="masonry" id="mas">{tiles}</div></div></section>
{cta_band()}'''
    page('gallery.html','Photo Gallery | My Party Place Event Venue Jacksonville','Photos of the lake, pool, lawn and weddings at My Party Place, a lakeside event venue in Mandarin, Jacksonville.',body,[('Home',''),('Gallery','gallery.html')])

# ---------------- ABOUT ----------------
def about():
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>About</span></nav><span class="eye eye-l">About us</span><h1>A bit of country right in the heart of a city</h1><p class="lead">We are delighted to offer you a unique and beautiful backdrop for your next special event.</p></div></section>
<section class="sec"><div class="wrap split"><div class="rv"><span class="eye">Welcome</span><h2>Meet Bill &amp; Reba</h2><p>Whether you&rsquo;re hosting a company picnic, a birthday party, a team-building event or looking for a unique place to &ldquo;tie the knot,&rdquo; My Party Place could be Your Party Place.</p><p>Our property is conveniently located in the heart of Mandarin. There&rsquo;s nothing quite like it: a bit of country right in the heart of a city. All of our guests have expressed how much they love the venue and how much they&rsquo;ve enjoyed spending time here with family and friends.</p><p>There are many options available, and we&rsquo;re excited to work with you in planning a safe, fun and memorable event. You can do it all, or we can assist you to make your event as stress-free and seamless as possible.</p><p class="sig">Our hope is that we will honor God while we honor you with a lovely place to make your event a happy and memorable one.<br><b>Bill &amp; Reba</b></p><div class="btns"><a class="btn btn-call" href="tel:{TEL}">Call {PHONE}</a></div></div><div class="rv">{img('lake','single')}</div></div></section>
<section class="sec sec-sand"><div class="wrap"><div class="sec-h rv"><span class="eye">The property</span><h2>Highlights</h2></div><ul class="gl gl-l rv"><li>5-acre spring-fed lake with rolling green hill</li><li>Beautiful pool and lawn area</li><li>Restroom facility</li><li>Sand volleyball court, corn hole, ping-pong and basketball</li><li>BBQ pavilion</li><li>Playground</li><li>Catch-and-release fishing (bring your own poles)</li><li>Canoeing</li><li>Crystal clear, fresh water</li><li>Wheelchair-accessible entrance, parking lot and restroom</li></ul></div></section>
{cta_band()}'''
    page('about.html','About My Party Place | Bill & Reba, Mandarin Event Venue','Meet Bill and Reba, the hosts of My Party Place, a lakeside outdoor event venue in the heart of Mandarin, Jacksonville.',body,[('Home',''),('About','about.html')])

# ---------------- REVIEWS ----------------
def reviews():
    cards=''.join(f'<figure class="rcard big rv"><blockquote>&ldquo;{e(q)}&rdquo;</blockquote><figcaption><b>{e(a)}</b> · {e(r)}</figcaption></figure>' for q,a,r in REVIEWS)
    ld=[{"@context":"https://schema.org","@type":"EventVenue","@id":BASE+"#venue","name":"My Party Place, Inc","review":[{"@type":"Review","reviewBody":q,"author":{"@type":"Person","name":a}} for q,a,r in REVIEWS]}]
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Reviews</span></nav><span class="eye eye-l">Reviews</span><h1>What our guests share on Google</h1><p class="lead">{trust()}</p></div></section>
<section class="sec"><div class="wrap"><div class="rgrid rg2">{cards}</div><p class="center rv"><a class="btn btn-solid" href="{GBP}" target="_blank" rel="noopener">Read all reviews on Google</a></p></div></section>
{cta_band()}'''
    page('reviews.html','Guest Reviews | My Party Place Jacksonville','Read what guests say about My Party Place, rated 4.8 on Google: a lakeside event venue in Mandarin, Jacksonville.',body,[('Home',''),('Reviews','reviews.html')],ld)

# ---------------- CONTACT ----------------
def contact():
    body=f'''<section class="phero"><div class="wrap"><nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Home</a> / <span>Contact</span></nav><span class="eye eye-l">Contact</span><h1>Check your date with Bill &amp; Reba</h1><p class="lead">The quickest way to check availability is to call. Prefer email? Fill in the form and your email app will open with your details ready to send.</p></div></section>
<section class="sec"><div class="wrap cgrid"><div class="rv"><div class="panel"><h3>My Party Place, Inc</h3><ul class="clist"><li><span>Call</span><a href="tel:{TEL}">{PHONE}</a></li><li><span>Email</span><a href="mailto:{EMAIL}">{EMAIL}</a></li><li><span>Visit</span>{ADDR}</li><li><span>Availability</span>{HOURS_NOTE}</li><li><span>Google</span><a href="{GBP}" target="_blank" rel="noopener">See us on Google</a></li><li><span>Facebook</span><a href="{FB}" target="_blank" rel="noopener">MyPartyPlaceInc</a></li></ul></div>
<form class="form" id="qf" autocomplete="on"><h3>Email us about your event</h3><label>Your name<input name="name" required></label><label>Phone number<input name="phone" type="tel" required></label><div class="row2"><label>Event date<input name="date" type="date"></label><label>Guests (approx.)<input name="guests" type="number" min="1"></label></div><label>Type of event<select name="type"><option>Wedding</option><option>Company event</option><option>Birthday party</option><option>Graduation</option><option>Other private party</option></select></label><label>Message<textarea name="msg" rows="4"></textarea></label><button class="btn btn-call" type="submit">Open email with my details</button><p class="fnote">This opens your email app. Nothing is sent from this page.</p></form></div>
<div class="rv"><div class="map"><iframe title="My Party Place on Google Maps" src="https://www.google.com/maps?cid={CID}&amp;output=embed" loading="lazy" referrerpolicy="no-referrer-when-downgrade"></iframe></div><p class="center"><a class="btn btn-solid" href="{GBP}" target="_blank" rel="noopener">Open in Google Maps</a></p></div></div></section>'''
    page('contact.html','Contact & Directions | My Party Place Jacksonville','Call (904) 813-8287 or email My Party Place to check availability. 11199 Lake Bluff Rd, Jacksonville, FL 32257.',body,[('Home',''),('Contact','contact.html')])

def p404():
    b='/partyplace-fast-demo/'
    s=head('Page not found | My Party Place','Page not found.','404.html').replace('href="style.css"',f'href="{b}style.css"').replace('href="logo.svg"',f'href="{b}logo.svg"')
    h=header('404.html').replace('href="index.html"',f'href="{b}index.html"')
    body=f'<section class="phero"><div class="wrap"><h1>This page wandered off.</h1><p class="lead">Let&rsquo;s get you back to the lake.</p><div class="btns"><a class="btn btn-call" href="{b}index.html">Home</a><a class="btn btn-ghost-l" href="tel:{TEL}">Call {PHONE}</a></div></div></section>'
    f=footer().replace('src="site.js"',f'src="{b}site.js"')
    for u,_ in NAV: h=h.replace(f'href="{u}"',f'href="{b}{u}"'); f=f.replace(f'href="{u}"',f'href="{b}{u}"')
    s=s.replace('src="img/',f'src="{b}img/')
    open(os.path.join(OUT,'404.html'),'w').write(s+h+body+f)

def seo_files():
    urls=[u for u,_ in NAV]
    sm='<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">'+''.join(f'<url><loc>{BASE}{"" if u=="index.html" else u}</loc></url>' for u in urls)+'</urlset>'
    open(os.path.join(OUT,'sitemap.xml'),'w').write(sm)
    open(os.path.join(OUT,'robots.txt'),'w').write(f'User-agent: *\nDisallow: /\n\nSitemap: {BASE}sitemap.xml\n')
    open(os.path.join(OUT,'llms.txt'),'w').write(f'''# My Party Place, Inc
> Lakeside outdoor event venue in Mandarin, Jacksonville, Florida. A bit of country right in the heart of a city: 5-acre spring-fed lake, pool and lawn, BBQ pavilion, sand volleyball, playground. Weddings, company picnics, private parties. (Design preview; not the live business site.)

- Address: {ADDR}
- Phone: {PHONE}
- Email: {EMAIL}
- Availability: call to check availability
- Google Business Profile: {GBP}
- Rating: 4.8 on Google
- Hosts: Bill & Reba

## Pages
- [Home]({BASE})
- [Events]({BASE}events.html): weddings, company events, private parties, rentals
- [Pricing]({BASE}pricing.html): $350 up to 20 guests, $550 for 21-40, $800 for 41-60, $1,100 for 61-80, $1,500 for 81-100, plus $250/hour; event insurance required
- [Gallery]({BASE}gallery.html)
- [About]({BASE}about.html)
- [Reviews]({BASE}reviews.html)
- [Contact]({BASE}contact.html)
''')
    open(os.path.join(OUT,'logo.svg'),'w').write(logo_svg_file())

if __name__=='__main__':
    os.makedirs(OUT,exist_ok=True)
    for fn in ['style.css','site.js']: shutil.copy(os.path.join(HERE,fn),os.path.join(OUT,fn))
    home();events();pricing();gallery();about();reviews();contact();p404();seo_files()
    print('built')
