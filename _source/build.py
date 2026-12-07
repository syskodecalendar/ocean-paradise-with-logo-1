#!/usr/bin/env python3
"""Generates the Ocean Paradise redesign concept site into ../site"""
import os, html
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
B = 'https://s3.eu-central-2.wasabisys.com/oceanparadisezanzibar/wp-media-folder-ocean-paradise-resort-zanzibar/wp-content/uploads/'
import re as _re
_SPECIAL = {'Junior-Suite-820x600.jpg':'Junior-Suite.jpg','Junior-Suite-Lounge-820x600.jpg':'Junior-Suite-Lounge.jpg',
            'Superior-Exterior-3-820x600.jpg':'Superior-Exterior-3.jpg','Superior-Seafront-Exterior-820x600.jpg':'Superior-Seafront-Exterior.jpg',
            'meeting-room-1140x469.jpg':'2017/12/ATM_8069.jpg','2017/12/AMP_9066.jpg':'2017/12/ATM_8059.jpg'}
def best(p):
    """Swap each photo for the largest original on the resort's image server
    (checked: 1024px originals for most, 4000-6000px camera originals for the
    Seafront room set and the conference room)."""
    name = p.split('/')[-1] if p.startswith('2017/11/') else p
    if name in _SPECIAL: return _SPECIAL[name]
    q = _re.sub(r'\.-820x600\.jpg$', '..jpg', p)                # "X.-820x600.jpg" -> "X..jpg" (original)
    q = _re.sub(r'^(2017/11/)?(garden\d)-820x600\.jpg$', r'\1\2.jpg', q)
    q = _re.sub(r'-1140x469\.jpg$', '.jpg', q)
    return q
import os as _os
_HQ = {'garden6.jpg','Exterior-Standard-Superior-Garden-Rooms..jpg','All-Rooms-Interior-Twin..jpg','Superior-Exterior-3.jpg','Junior-Suite.jpg','restaurant6.jpg',
       'oc-rest1.jpg','jr1.jpg','mr1.jpg','bbl1.jpg','pb1-1.jpg','beach7.jpg','weddings2.jpg','beach5.jpg'}
def I(p):  # image url: AI-upscaled local copy where available, else largest original on the resort's server
    p = best(p)
    if '/' not in p and p in _HQ:
        return 'assets/img/hq/' + p.replace('..', '.')
    return B + (p if '/' in p else '2017/11/' + p)
E = html.escape
WA = 'https://wa.me/255774440990'
OLD = 'https://oceanparadisezanzibar.com/'

# ------------------------------------------------------------------ data
ROOMS = [
  dict(slug='standard-garden', name='Standard Garden', tag='Garden', card='Roundhouse rooms on the upper terrace, close to reception and the Bahari Bar, each with a seated balcony.',
       hero='Exterior-Standard-Superior-Garden-Rooms.-820x600.jpg', thumb='garden4-820x600.jpg',
       lead='Traditional African roundhouse rooms on the resort\'s higher terrace, a short walk from reception, the Bahari Bar, the Internet Café and the boardroom.',
       body=['Rooms sit on the ground and upper levels, and every one has a balcony with seating that looks over the gardens and the resort.',
             'It\'s around 250 metres down through the gardens to the beach and the pool. There are 32 rooms in this category.'],
       spec=[('Size','49 m² incl. balcony'),('Bedroom','21 m²'),('Max guests','3'),('Beds','King or twin'),('View','Gardens & resort'),('To the beach','≈ 250 m'),('Rooms','32')],
       notes=[('Extra bed','A third guest sleeps on an extra bed of 197 × 110 cm, shorter than a normal single and not recommended for tall guests.'),('Families','Interconnecting family rooms are not available in this category.')],
       gallery=['garden1-820x600.jpg','garden2-820x600.jpg','garden3-820x600.jpg','garden4-820x600.jpg','garden5-820x600.jpg','garden6-820x600.jpg','garden7-820x600.jpg']),
  dict(slug='superior-garden', name='Superior Garden', tag='Garden', card='Roundhouse rooms on the second terrace, a little closer to the sea, with interconnecting rooms on request.',
       hero='Exterior-Standard-Superior-Garden-Rooms.-820x600.jpg', thumb='All-Rooms-Interior-Double.-820x600.jpg',
       lead='A traditional African roundhouse room on the second-level terrace, towards the back of the resort near the Bahari Bar, the Internet Café and reception.',
       body=['Choose the ground or the upper level. Your balcony comes with seating and a view over the gardens and the resort.',
             'The beach and the pool are about 200 to 230 metres away. For families, a king room can be linked to a twin room on request.'],
       spec=[('Size','49 m² incl. balcony'),('Bedroom','≈ 21 m²'),('Max guests','3'),('Beds','King or twin'),('View','Gardens & resort'),('To the beach','≈ 200–230 m'),('Interconnecting','On request')],
       notes=[('From 2027','This category is being phased out from 2027.'),('Extra bed','A third guest sleeps on an extra bed of 197 × 110 cm, not recommended for tall guests.')],
       gallery=['All-Rooms-Interior-Double.-820x600.jpg','All-Rooms-Interior-Double_2.-820x600.jpg','All-Rooms-Interior-Twin.-820x600.jpg','All-Rooms-Interior-Facilities.-820x600.jpg','Superior-Garden-Interior-Bathroom.-820x600.jpg','Exterior-Standard-Superior-Garden-Rooms.-820x600.jpg']),
  dict(slug='superior-garden-family', name='Superior Garden Family Unit', tag='Family', card='Two interleading roundhouse rooms, a king and a twin, giving families 98 m² for up to five guests.',
       hero='All-Rooms-Interior-Twin.-820x600.jpg', thumb='All-Rooms-Interior-Twin.-820x600.jpg',
       lead='Two interleading roundhouse rooms make one family unit: a king room opening into a twin room, with 98 square metres between them.',
       body=['The unit sits on the second-level terrace near the Bahari Bar and reception, with a balcony or terrace balcony and seating over the gardens.',
             'The beach and the pool are about 200 to 230 metres away, and up to five guests can stay.'],
       spec=[('Size','98 m² (2 rooms)'),('Max guests','5'),('Beds','1 king + 1 twin'),('View','Gardens & resort'),('Outdoor','Balcony or terrace'),('To the beach','≈ 200–230 m')],
       notes=[('Children','Bookings with children under 13 are placed in ground-floor units only.'),('Extra bed','The fifth guest sleeps on an extra bed of 197 × 110 cm in the twin room.'),('From 2027','This category is being phased out from 2027.')],
       gallery=['All-Rooms-Interior-Twin.-820x600.jpg','All-Rooms-Interior-Double.-820x600.jpg','All-Rooms-Interior-Facilities.-820x600.jpg','Superior-Garden-Interior-Bathroom.-820x600.jpg','Exterior-Standard-Superior-Garden-Rooms.-820x600.jpg']),
  dict(slug='superior', name='Superior (Deluxe)', tag='Deluxe', card='Ground-level chalets on the lower terrace, 50 to 130 metres from the beach and the pool.',
       hero='Superior-Exterior-3-820x600.jpg', thumb='Superior-Interior-Double.-820x600.jpg',
       lead='A round, traditional African chalet on the ground level of the lower terrace, close to the beach, the pool, Jahazi Restaurant and the Pool Bar.',
       body=['Step out onto a seated terrace that looks over the gardens and the resort. The sand is only 50 to 130 metres away.',
             'Families can ask for a king room linked to a twin room, subject to availability.'],
       spec=[('Size','49 m² incl. terrace'),('Bedroom','≈ 21 m²'),('Max guests','3'),('Beds','King or twin'),('View','Gardens & resort'),('To the beach','≈ 50–130 m'),('Interconnecting','On request')],
       notes=[('From 2027','This category will be called Deluxe from 2027.'),('Extra bed','A third guest sleeps on an extra bed of 197 × 110 cm, not recommended for tall guests.')],
       gallery=['Superior-Interior-Double.-820x600.jpg','Superior-Interior-Double_2.-820x600.jpg','Superior-Interior-Twin.-820x600.jpg','Superior-Interior-Facilities.-820x600.jpg','Superior-Interior-Bathroom.-820x600.jpg','Superior-Exterior-3-820x600.jpg']),
  dict(slug='superior-seafront', name='Superior (Deluxe) Seafront', tag='Seafront', card='Just eight chalets, five to ten metres from the private beach, each with a terrace facing the ocean.',
       hero='Superior-Seafront-Exterior-820x600.jpg', thumb='Superior-Seafront-Interior-Double.-820x600.jpg',
       lead='Just eight ground-level roundhouse chalets on the lower terrace, five to ten metres from the private beach.',
       body=['Each has a terrace with seating that faces straight out over the beach and the Indian Ocean. The pool, Jahazi Restaurant and the Pool Bar are close by.',
             'Families can ask for a king room linked to a twin room, subject to availability.'],
       spec=[('Size','49 m² incl. terrace'),('Bedroom','≈ 21 m²'),('Max guests','3'),('Beds','King or twin'),('View','Ocean & beach'),('To the beach','≈ 5–10 m'),('Rooms','8')],
       notes=[('From 2027','This category will be called Deluxe Seafront from 2027.'),('Extra bed','A third guest sleeps on an extra bed of 197 × 110 cm, not recommended for tall guests.')],
       gallery=['Superior-Seafront-Interior-Double.-820x600.jpg','Superior-Seafront-Interior-Double_8.-820x600.jpg','Superior-Seafront-Interior-Twin.-820x600.jpg','Superior-Seafront-Interior-Facilities.-820x600.jpg','Superior-Seafront-Interior-Bathroom.-820x600.jpg','Superior-Seafront-Exterior-820x600.jpg']),
  dict(slug='junior-suite', name='Junior Suite', tag='Suite', card='Two connected chalets, a bedroom and a separate lounge, 20 to 40 metres from the beach.',
       hero='Junior-Suite-820x600.jpg', thumb='Junior-Suite-Lounge-820x600.jpg',
       lead='Two traditional round chalets joined together on the lower terrace: a main bedroom with its own bathroom, and a lounge with a guest bathroom.',
       body=['There\'s a flat-screen TV in each room, and a seated terrace with views over the gardens and a glimpse of the ocean.',
             'The suite totals 98 square metres including terraces, and sits 20 to 40 metres from the beach, close to the pool, Jahazi Restaurant and the Pool Bar.'],
       spec=[('Size','98 m² incl. terraces'),('Layout','Bedroom + lounge'),('Max guests','3'),('Beds','King'),('View','Gardens, limited ocean'),('To the beach','≈ 20–40 m'),('Bathrooms','En-suite + guest')],
       notes=[('Extra bed','A third guest sleeps on an extra bed of 197 × 110 cm, not recommended for tall guests.'),('Families','Interconnecting rooms are not available in this category.')],
       gallery=['Junior-Suite-Interior-Double.-820x600.jpg','Junior-Suite-Interior-Double_2.-820x600.jpg','Junior-Suite-Lounge-820x600.jpg','Junior-Suite-Facilities.-820x600.jpg','Junior-Suite-Bathroom.-820x600.jpg','Junior-Suite-820x600.jpg']),
]
AMEN = ['Private en-suite with shower','Minibar fridge','Hairdryer & shaver point','Digital safe','Ceiling fan','Individual air conditioning','Mosquito net','Separate clothing cupboard','Direct-dial phone','Complimentary Wi-Fi','Room service','Laundry service','Satellite flat-screen TV','Tea & coffee making','Dressing table & mirror','Two armchairs & coffee table']

VENUES = [
  dict(slug='ocean-restaurant', name='Ocean Restaurant', short='Breakfast · Two floors up', hero='oc-rest1-1140x469.jpg', thumb='restaurant1.jpg',
       lead='Two floors up at reception level, with panoramic views over the resort and out across the Indian Ocean.',
       body=['Every morning starts here with the breakfast buffet: fresh breads, croissants and Danish pastries, cereals, fresh juices, local fruit, cold cuts, cheeses and traditional cooked dishes.'],
       hours=[('Breakfast buffet','Daily','07:00 – 10:00')], location='Reception level', dress=('Casual','Casual, but please dress respectfully towards other guests and our local staff.'),
       meal='Breakfast buffet included in all meal plans', gallery=['oc-rest1s.jpg','oc-rest2s.jpg','oc-rest3s.jpg','oc-rest2-1140x469.jpg','oc-rest3-1140x469.jpg']),
  dict(slug='jahazi-restaurant', name='Jahazi Restaurant', short='Poolside · All day', hero='jr1-1140x469.jpg', thumb='jr.jpg',
       lead='Down at pool level, from lunch to the late-afternoon happy hour to themed buffet dinners under the stars, with local bands playing.',
       body=['Lunch is à la carte, with international and authentic Zanzibari dishes. Through the afternoon there\'s a light snack menu and wood-fired pizza, then complimentary tea or coffee with snacks and daily happy-hour specials.'],
       hours=[('Lunch','À la carte','12:30 – 15:00'),('Snack menu','Light bites & pizza','15:00 – 19:30'),('Afternoon tea','Complimentary','16:30 – 17:30'),('Dinner','Themed buffet','19:30 – 22:00')],
       location='Pool level', dress=('Smart casual at dinner','Lunch and afternoon tea are casual. At dinner, gentlemen wear knee-length shorts or trousers with a shirt that covers the shoulders. Ladies wear a non-transparent summer dress, or knee-length shorts with a top covering the shoulders. No bare feet, tank tops, swimwear or gym wear.'),
       meal='Buffet dinner included in meal plans', gallery=['jr1s.jpg','jr2s.jpg','jr3s.jpg','jr2-1140x469.jpg','jr3-1140x469.jpg']),
  dict(slug='mawimbi-restaurant', name='Mawimbi Restaurant', short='Beachfront · Swahili fusion', hero='mr1-1140x469.jpg', thumb='mr.jpg',
       lead='Right on the beach: Zanzibar seafood and Swahili fusion that blends local ingredients with Western influences.',
       body=['Lunch is à la carte, mixing international dishes with authentic Zanzibari food. On selected nights dinner turns to traditional Swahili cooking and seafood, and Mawimbi can also be set for a romantic candlelit dinner at an extra charge.',
             'Afternoon coffee or tea with a snack is served here too, weather permitting.'],
       hours=[('Lunch','À la carte','12:30 – 15:00'),('Dinner','Selected nights · reservation','19:30 – 22:00')],
       location='Beachfront', dress=('Smart casual at dinner','Lunch and afternoon tea are casual. Dinner is smart casual: knee-length shorts or trousers with a shirt covering the shoulders for gentlemen, and a non-transparent summer dress or knee-length shorts with a covered top for ladies. No bare feet, swimwear or gym wear, including for children.'),
       meal='Lunch buffet on Full Board & All Inclusive', reserve='No reservation needed for lunch unless you\'re six or more. For dinner and groups, visit the Guest Relations Office during your stay.',
       gallery=['mr1s.jpg','mr2s.jpg','mr3s.jpg','mr2-1140x469.jpg','mr3-1140x469.jpg']),
  dict(slug='bahari-bar-lounge', name='Bahari Bar & Lounge', short='Lounge · By the waterfall', hero='bbl1-1140x469.jpg', thumb='bbl.jpg',
       lead='Beside the waterfall at reception level, looking over the gardens and the resort to the ocean beyond.',
       body=['In the evening there\'s a movie every night and the big sporting events on the big screen, with the occasional karaoke night (with prizes). There\'s a complimentary Wi-Fi hotspot, too.'],
       hours=[('Bar & lounge','Daily','09:00 – 00:00')], location='Reception level', dress=('Casual','Come as you are.'),
       gallery=['bbl1s.jpg','bbl2s.jpg','bbl3s.jpg','bbl4s.jpg','bbl2-1140x469.jpg']),
  dict(slug='pool-bar', name='Pool Bar', short='Bar · Swim-up', hero='pb1-1-1140x469.jpg', thumb='pb.jpg',
       lead='Overlooking one of the island\'s largest pools, with a shaded swim-up bar for tropical cocktails without leaving the water.',
       body=['Order from the bar or swim up to it. There\'s a free Wi-Fi hotspot here too.'],
       hours=[('Pool Bar','Daily','09:00 – 23:00'),('Swim-up bar','Daily','09:00 – 18:00')], location='Poolside', dress=('Casual','Swimwear is welcome at the swim-up bar.'),
       gallery=['beach7.jpg','restaurant5.jpg','restaurant4.jpg','restaurant6.jpg','restaurant2.jpg','restaurant7.jpg']),
]

# ------------------------------------------------------------------ chrome
NAV = [
  ('Stay','rooms.html',[('All rooms & suites','rooms.html')]+[(r['name'],f"room-{r['slug']}.html") for r in ROOMS]),
  ('Dining','dining.html',[('Restaurants & bars','dining.html')]+[(v['name'],f"dining-{v['slug']}.html") for v in VENUES]),
  ('Experiences','recreation.html',[('Health & recreation','recreation.html'),('Weddings & honeymoons','weddings.html'),('Conference & groups','conference.html')]),
  ('Resort','about.html',[('About us','about.html'),('About Zanzibar','zanzibar.html'),('Community project','community.html'),('Gallery','gallery.html'),('Locate us','locate.html')]),
  ('Offers','offers.html',None),
  ('Contact','contact.html',None),
]
LOGO_IMG = '<img class="lc" src="assets/img/opr-logo-colour.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70">'
LOGO_BOTH = '<img class="lw" src="assets/img/opr-logo-white.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70"><img class="lc" src="assets/img/opr-logo-colour.png" alt="Ocean Paradise Resort &amp; Spa Zanzibar" width="180" height="70">'
LOGO = '<svg viewBox="0 0 40 40" fill="none" stroke="currentColor" stroke-width="1.2"><path d="M6 21 L20 9 L34 21"/><path d="M9 19v4a11 6 0 0 0 22 0v-4"/><path d="M4 31c4-3 8-3 12 0s8 3 12 0 6-2 8-1"/><path d="M4 35c4-3 8-3 12 0s8 3 12 0 6-2 8-1" opacity=".5"/></svg>'

def header(active):
    items = []
    for label, href, sub in NAV:
        cls = ' class="active"' if label == active else ''
        if sub:
            dd = ''.join(f'<a href="{h}">{E(t)}</a>' for t, h in sub)
            items.append(f'<div><a href="{href}"{cls}>{label} <span class="caret">▾</span></a><div class="dd">{dd}</div></div>')
        else:
            items.append(f'<div><a href="{href}"{cls}>{label}</a></div>')
    mob = ''
    for label, href, sub in NAV:
        if sub:
            mob += f'<h6>{label}</h6><div class="sub">' + ''.join(f'<a href="{h}">{E(t)}</a>' for t, h in sub) + '</div>'
        else:
            mob += f'<a href="{href}" style="margin-top:18px">{label}</a>'
    return f'''<div class="topbar"><div class="wrap">
  <span class="hide-m">Kiwengwa Road, Pwani Mchangani · North East Coast, Zanzibar</span>
  <div class="r"><a href="tel:+255245504000" class="hide-m">+255 24 550 4000</a><a href="{WA}" target="_blank" rel="noopener">WhatsApp +255 774 440 990</a></div>
</div></div>
<header class="site" id="hdr"><div class="wrap">
  <a class="brand" href="index.html" aria-label="Ocean Paradise home">{LOGO_BOTH}</a>
  <nav class="main">{''.join(items)}</nav>
  <a class="btn" href="#" data-book>Book a stay</a>
  <button class="burger" aria-label="Open menu"><svg viewBox="0 0 24 24" width="26" fill="none" stroke="currentColor" stroke-width="1.5"><path d="M3 7h18M3 12h18M3 17h18"/></svg></button>
</div></header>
<div id="mnav"><button class="close" aria-label="Close menu">×</button><a href="index.html">Home</a>{mob}<a class="btn" href="#" data-book style="margin-top:34px;font:600 13px var(--sans)">Book a stay</a></div>'''

def footer():
    return f'''<footer><div class="wrap">
  <div class="cols">
    <div>
      <a class="brand" href="index.html">{LOGO_IMG}</a>
      <p>Kiwengwa Road, Pwani Mchangani<br>North East Coast, Zanzibar, Tanzania</p>
      <div class="social">
        <a href="https://www.facebook.com/oceanparadisezanzibar" target="_blank" rel="noopener" aria-label="Facebook">Fb</a>
        <a href="https://www.instagram.com/oceanparadisezanzibar/" target="_blank" rel="noopener" aria-label="Instagram">Ig</a>
        <a href="https://twitter.com/OPRzanzibar" target="_blank" rel="noopener" aria-label="X">X</a>
        <a href="https://www.linkedin.com/company/2889367" target="_blank" rel="noopener" aria-label="LinkedIn">In</a>
        <a href="https://www.youtube.com/channel/UCmcEpdFY7DHeXuQx_mKeOdw" target="_blank" rel="noopener" aria-label="YouTube">Yt</a>
        <a href="{WA}" target="_blank" rel="noopener" aria-label="WhatsApp">Wa</a>
      </div>
    </div>
    <div><h5>Stay</h5><ul><li><a href="rooms.html">Rooms &amp; suites</a></li><li><a href="offers.html">Special offers</a></li><li><a href="https://opr.one/info_wp" target="_blank" rel="noopener">On-site services directory</a></li><li><a href="{OLD}view-our-online-brochure/" target="_blank" rel="noopener">Online brochure</a></li><li><a href="gallery.html">Gallery</a></li></ul></div>
    <div><h5>Discover</h5><ul><li><a href="dining.html">Restaurants &amp; bars</a></li><li><a href="recreation.html">Health &amp; recreation</a></li><li><a href="weddings.html">Weddings &amp; honeymoons</a></li><li><a href="conference.html">Conference &amp; groups</a></li><li><a href="zanzibar.html">About Zanzibar</a></li><li><a href="community.html">Community project</a></li></ul></div>
    <div><h5>Contact</h5><ul><li><a href="tel:+255245504000">+255 24 550 4000</a></li><li><a href="{WA}" target="_blank" rel="noopener">WhatsApp +255 774 440 990</a></li><li><a href="mailto:info@oceanparadisezanzibar.com">info@oceanparadisezanzibar.com</a></li><li><a href="contact.html">Contact form</a></li><li><a href="locate.html">Locate us</a></li><li><a href="careers.html">Careers</a></li></ul></div>
  </div>
  <div class="base">
    <span>© 2026 Ocean Paradise Resort &amp; Spa Zanzibar · <a href="privacy.html">Privacy</a> · <a href="terms.html">Terms &amp; conditions</a></span>
    <span class="gulf">Partially owned &amp; managed by <a href="https://www.gulfhotelsgroup.com/" target="_blank" rel="noopener"><img src="{I('members.png')}" alt="Gulf Hotels Group"></a></span>
  </div>
</div></footer>'''

def page(fname, title, body, active='', desc='', bodycls='', home=False):
    loader = '<div id="loader"><div class="mark"><span class="logo-card">' + LOGO_IMG + '</span><div class="bar"><i></i></div></div></div>' if home else ''
    doc = f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(desc or 'Ocean Paradise Resort & Spa, a five-star roundhouse resort on Zanzibar\'s North East coast.')}">
<script>document.documentElement.classList.add('js')</script>
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Barlow+Condensed:ital,wght@0,300;0,400;0,500;0,600;1,300;1,400&family=Barlow:wght@300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/site.css">
</head>
<body class="{bodycls}{' home' if home else ''}">
{loader}<div id="curtain"><span class="logo-card">{LOGO_IMG}</span></div>
<div id="progress"></div>
{header(active)}
<main>
{body}
</main>
{footer()}
<div id="lb"><img alt=""><button class="x" aria-label="Close">×</button><button class="p" aria-label="Previous">‹</button><button class="n" aria-label="Next">›</button><div class="c"></div></div>
<div class="exp-float" id="expFloat"><img alt=""></div>
<div id="film" aria-hidden="true"><button class="x" aria-label="Close">×</button><div class="frame"></div></div>
<div class="concept">Redesign concept</div>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="https://cdn.jsdelivr.net/npm/lenis@1.1.13/dist/lenis.min.js"></script>
<script src="assets/site.js"></script>
</body>
</html>'''
    with open(os.path.join(OUT, fname), 'w', encoding='utf-8') as f:
        f.write(doc)
    PAGES.append(fname)
PAGES = []

# ------------------------------------------------------------------ components
def lines(t):
    return ''.join(f'<span class="line-mask"><span>{x}</span></span>' for x in t.split('|'))

def phero(img, title, sub='', crumbs=(), meta=(), short=False):
    cr = '<a href="index.html">Home</a>' + ''.join(f'<i>/</i><a href="{h}">{E(t)}</a>' if h else f'<i>/</i><span>{E(t)}</span>' for t, h in crumbs)
    mt = ''.join(f'<div>{k}<b>{v}</b></div>' for k, v in meta)
    return f'''<section class="phero{' short' if short else ''}" id="top"><div class="bg" style="background-image:url('{I(img)}')"></div>
<div class="wrap"><div class="crumbs hero-in">{cr}</div><h1>{lines(title)}</h1>{f'<p class="hero-in">{sub}</p>' if sub else ''}{f'<div class="meta hero-in">{mt}</div>' if mt else ''}</div></section>'''

def sec_head(kicker, title, text='', center=False, light=False):
    return f'<div class="sec-head{" center" if center else ""}"><div><span class="kicker{" light" if light else ""}">{kicker}</span><h2>{title}</h2></div>{f"<p>{text}</p>" if text else ""}</div>'

def strip(imgs, title='Gallery', caps=None):
    figs = ''.join(f'<figure data-lb><img src="{I(x)}" alt="" loading="lazy">{f"<figcaption>{caps[i]}</figcaption>" if caps else ""}</figure>' for i, x in enumerate(imgs))
    return f'''<section class="ch tight" data-lb-group><div class="wrap"><div class="strip-head"><h2 style="font-size:clamp(32px,3.4vw,50px)">{title}</h2><small>Hover to explore · Click to enlarge</small></div></div>
<div class="strip">{figs}</div></section>'''

def room_card(r, cls=''):
    return f'''<a class="room{cls}" href="room-{r['slug']}.html"><div class="ph"><img src="{I(r['thumb'])}" alt="" loading="lazy"><span class="tag">{r['tag']}</span></div>
<div class="body"><h3>{E(r['name'])}</h3><p>{r['card']}</p><div class="foot"><small>{dict(r['spec']).get('Size')}</small><span class="link">Explore <span>→</span></span></div></div></a>'''

def next_page(label, title, href, img):
    return f'<a class="next-page" href="{href}"><div class="bg" style="background-image:url(\'{I(img)}\')"></div><div class="wrap"><small>{label}</small><h3><span>{title} →</span></h3></div></a>'

def cta(title='Your room by the Indian Ocean is waiting', text='Book direct on our website for 10% off on qualifying nights, or message the reservations team on WhatsApp for help planning your stay.'):
    return f'''<section class="ch cta bg-sand" id="book"><div class="wrap">
<span class="kicker">Book direct</span><h2>{title}</h2><p>{text}</p>
<div class="ctas"><a class="btn" href="#" data-book>Check availability</a><a class="btn out" href="{WA}" target="_blank" rel="noopener">WhatsApp +255 774 440 990</a></div></div></section>'''

def amen_grid():
    return '<div class="amen">' + ''.join(f'<div>{a}</div>' for a in AMEN) + '</div>'

# ================================================================== PAGES
os.makedirs(OUT, exist_ok=True)

# ---------- HOME
rooms_cards = ''.join(room_card(r) for r in ROOMS)
venue_imgs = ''.join(f'<img{" class=\"on\"" if i==0 else ""} data-v="{i}" src="{I(v["thumb"])}" alt="">' for i, v in enumerate(VENUES))
venue_list = ''.join(f'''<div class="venue{' on' if i==0 else ''}" data-v="{i}" data-name="{E(v['name'])}"><small>{v['short']}</small><h3>{E(v['name'])}</h3><p>{v['lead']}</p>{f'<span class="meal">{v["meal"]}</span>' if v.get('meal') else ''}<a class="link" href="dining-{v['slug']}.html">Discover <span>→</span></a></div>''' for i, v in enumerate(VENUES))
EXPS = [
  ('Diving','A PADI-accredited dive company on site runs supervised trips, with full tuition and certification for beginners.','On site · PADI','recration-1.jpg'),
  ('Windsurf, sail &amp; kayak','Take to the water on a windsurfer, a sailing boat or a kayak, right off the beach.','Water sports','activities2.jpg'),
  ('Dolphin tours','Boat trips out along the coast to look for dolphins.','Boat outings','activities1.jpg'),
  ('Beach games','Volleyball on the sand, billiards and table tennis, with friendly competitions run by the animation team.','On land','recration-2.jpg'),
  ('Spice Island &amp; Stone Town','Visit the spice farms, then explore Stone Town for its history and shopping.','Tour office','resort4.jpg'),
  ('Jozani Forest','A trip into the island\'s forest to see the rare Red Colobus monkeys.','Tour office','resort2.jpg'),
]
exp_list = ''.join(f'<div class="exp rv" data-img="{I(img)}"><em>{i+1:02d}</em><h3>{t}</h3><p>{d}</p><small>{s}</small></div>' for i, (t, d, s, img) in enumerate(EXPS))

home = f'''
<section class="hero" id="top">
  <div class="bg" style="background-image:url('assets/video/intro-poster.jpg')"></div>
  <div class="video" data-seq aria-hidden="true"><video class="sv on intro" autoplay muted playsinline preload="auto" disablepictureinpicture tabindex="-1" poster="assets/video/intro-poster.jpg"><source src="assets/video/intro-720.mp4" type="video/mp4" media="(max-width: 900px)"><source src="assets/video/intro-1080.mp4" type="video/mp4"></video><video class="sv" muted playsinline preload="auto" disablepictureinpicture tabindex="-1" poster="assets/video/hero-poster.jpg"><source src="assets/video/hero-720.mp4" type="video/mp4" media="(max-width: 900px)"><source src="assets/video/hero-1080.mp4" type="video/mp4"></video></div>
  <div class="shade"></div>
  <div class="content wrap">
    <span class="kicker light hero-in">Zanzibar · Indian Ocean · <span class="stars">★★★★★</span></span>
    <h1>{lines('A dream is closer|than you think…')}</h1>
    <p class="lead hero-in" style="max-width:520px">Impressive, intimate and instantly inviting. Discover a touch of unconventional, a touch of Ocean Paradise.</p>
    <div class="ctas hero-in"><a class="btn" href="rooms.html">Explore the rooms</a></div>
  </div>
  <div class="scroll">Scroll<i></i></div>
  <div class="booking hero-in"><div class="wrap"><form class="bookform">
    <label><span>Check in</span><input type="date" name="ci" required></label><label><span>Check out</span><input type="date" name="co" required></label>
    <label><span>Adults</span><select name="ad"><option>1</option><option selected>2</option><option>3</option><option>4</option></select></label>
    <label><span>Children</span><select name="ch"><option selected>0</option><option>1</option><option>2</option><option>3</option></select></label>
    <button class="btn" type="submit">Check availability</button>
    <div class="ages">Ages of children at check-in: <span class="ages-in"></span></div>
  </form></div></div>
</section>

<section class="ch welcome" id="welcome"><div class="wrap grid">
  <div>
    <span class="kicker">Welcome to Ocean Paradise</span>
    <p class="reveal-text" data-words>Built in the style of a traditional African roundhouse, with every modern comfort inside, on Zanzibar's best beach.</p>
    <p class="muted" style="max-width:520px">Ninety-eight rooms and suites sit in six and a half hectares of tropical gardens that run down to a white-sand beach. Large patio doors open onto balconies beneath thatched makuti roofs.</p>
    <div class="stats">
      <div><b data-count="98">98</b><small>Rooms &amp; suites</small></div><div><b data-count="6.5" data-dec="1">6.5</b><small>Hectares of gardens</small></div>
      <div><b data-count="45">45</b><small>Minutes from the airport</small></div><div><b data-count="5">5</b><small>Star resort &amp; spa</small></div>
    </div>
    <a class="link" href="about.html">Our story <span>→</span></a>
  </div>
  <div class="collage">
    <figure class="a"><img data-speed="-12" src="{I('garden6-820x600.jpg')}" alt="Thatched roundhouse chalets"></figure>
    <figure class="b"><img data-speed="-22" src="{I('beach1.jpg')}" alt="Palms and parasols by the sea"></figure>
    <div class="badge"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><circle cx="12" cy="9" r="6"/><path d="M8.5 14 7 22l5-3 5 3-1.5-8"/></svg><div><b>Gulf Hotels Group</b><small>Partially owned &amp; managed</small></div></div>
  </div>
</div></section>

<section class="arrival" id="journey">
  <div class="intro"><div class="wrap"><div><span class="kicker light">The walk in</span><h2>Forty-five minutes, then the sea.</h2></div>
  <p>The road from Zanzibar Airport runs through unspoilt countryside and traditional villages to the North East coast. Here is what waits at the end of it.</p></div></div>
  <div class="track-wrap"><div class="track" id="track">
    <div class="panel"><div class="ph"><img src="{I('resort1.jpg')}" alt=""></div><div class="cap"><em>01</em><div><h3>A sea view at reception</h3><p>The first thing you see is the Indian Ocean through the palms.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('garden6-820x600.jpg')}" alt=""></div><div class="cap"><em>02</em><div><h3>Round chalets under makuti thatch</h3><p>Traditional African roundhouses set among landscaped gardens.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('recration-3.jpg')}" alt=""></div><div class="cap"><em>03</em><div><h3>One of the island's largest pools</h3><p>Next to a waterfall feature and framed by palms, a few steps from the beach.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('recration-4.jpg')}" alt=""></div><div class="cap"><em>04</em><div><h3>And then, the white sand</h3><p>The gardens end where Zanzibar's best beach begins.</p></div></div></div>
    <div class="panel end"><span class="kicker light">Your turn</span><h3>Stay where the gardens meet the ocean.</h3><p>Choose a garden room, a seafront Superior or the Junior Suite.</p><a class="btn" href="rooms.html">See the rooms</a></div>
  </div></div>
</section>

<section class="ch bg-sand" id="rooms"><div class="wrap">
  {sec_head('Rooms &amp; suites','Rest beneath a makuti roof','Ninety-eight rooms and suites, each with patio doors onto a private balcony or terrace. Pick the garden, the family unit or a room facing the sea.')}
  <div class="room-grid">{rooms_cards}</div>
</div>
<div class="marquee" style="margin-top:80px"><div class="row">{''.join(f'<span>{a}</span>' for a in AMEN*2)}</div></div>
</section>

<section class="ocean"><div class="stick">
  <div class="frame"><img src="{I('activities1.jpg')}" alt=""></div>
  <div class="txt"><span class="kicker light">Health &amp; recreation</span><h2>Days shaped by the Indian Ocean</h2></div>
</div></section>

<section class="ch" id="experiences" style="padding-top:clamp(60px,8vw,110px)"><div class="wrap">
  {sec_head('Experiences','Under the water, on it, and beyond','Everything starts on the beach, at the dive centre or at the tour desk. The animation team keeps the afternoons lively.')}
  <div class="exp-list">{exp_list}</div>
  <div style="margin-top:44px"><a class="link" href="recreation.html">All activities &amp; the spa <span>→</span></a></div>
</div></section>

<section class="ch bg-navy" id="spa"><div class="wrap spa-grid">
  <div>
    <span class="kicker light">Spa &amp; wellness</span><h2>An African-themed spa</h2>
    <p class="lead">Slow down between a hot tub and a cold tub, then settle in for a massage, a facial or a full body treatment.</p>
    <div class="facts"><div><b data-count="4">4</b><small>Massage rooms</small></div><div><b data-count="2">2</b><small>Jacuzzis</small></div><div><b>Steam</b><small>Steam room</small></div><div><b>Sauna</b><small>Dry heat</small></div></div>
    <div class="chips"><span>Massages</span><span>Therapies</span><span>Facials</span><span>Body treatments</span><span>Hand &amp; foot care</span></div>
    <div style="margin-top:36px"><a class="btn ghost" href="recreation.html#spa">Visit the spa</a></div>
  </div>
  <div class="spa-stack">
    <figure class="s1"><img data-speed="-10" src="{I('Spa-Reception.jpg')}" alt=""></figure>
    <figure class="s2"><img data-speed="-20" src="{I('Spa-Jacuzzi.jpg')}" alt=""></figure>
    <figure class="s3"><img data-speed="-15" src="{I('Spa-Lounge-Area.jpg')}" alt=""></figure>
  </div>
</div></section>

<section class="ch" id="dining"><div class="wrap">
  {sec_head('Restaurants &amp; bars','From sunrise buffets to lantern-lit dinners','Three restaurants and two bars, from two floors up to the water\'s edge.')}
  <div class="dine-grid">
    <div class="dine-visual" id="dineVisual">{venue_imgs}<div class="lbl">Now showing<b id="dineName">{VENUES[0]['name']}</b></div></div>
    <div class="venues">{venue_list}</div>
  </div>
</div></section>

<section class="ch bg-sand" id="moments"><div class="wrap">
  {sec_head('Celebrate &amp; gather','For the moments that matter','Weddings on the sand, honeymoons with a few extras, and groups that need space to meet.')}
  <div class="m-grid">
    <a class="m-card rv" href="weddings.html"><img src="{I('weddings2.jpg')}" alt="" loading="lazy"><div class="in"><span class="kicker light">Weddings &amp; honeymoons</span><h3>Say yes on the sand</h3><p>A white-sand beach and the Indian Ocean behind you.</p><span class="link">Discover <span>→</span></span></div></a>
    <a class="m-card rv" href="conference.html"><img src="{I('2017/12/AMP_9066.jpg')}" alt="" loading="lazy"><div class="in"><span class="kicker light">Conference &amp; incentives</span><h3>Groups &amp; events</h3><p>A 415 m² conference room for up to 145.</p><span class="link">Plan an event <span>→</span></span></div></a>
    <a class="m-card rv" href="community.html"><img src="{I('photo.jpg')}" alt="" loading="lazy"><div class="in"><span class="kicker light">Community project</span><h3>Rooted in Pwani Mchangani</h3><p>A school, a mosque and a maternity clinic.</p><span class="link">Learn more <span>→</span></span></div></a>
  </div>
</div></section>

<section class="band"><div class="bg" style="background-image:url('{I('beach7.jpg')}')"></div><div class="wrap">
  <span class="kicker light">Special offers</span><h2>Stay seven nights, save up to 19%</h2>
  <p>Plus 10% off when you book direct on our website, and an All Inclusive upgrade with no wristbands.</p>
  <a class="btn ghost" href="offers.html">See all offers</a>
</div></section>
{cta()}
'''
page('index.html', 'Ocean Paradise Resort & Spa · Zanzibar', home, home=True)

# ---------- ROOMS OVERVIEW
compare_rows = ''.join(f"<tr><td><a href='room-{r['slug']}.html'>{E(r['name'])}</a></td><td>{dict(r['spec']).get('Size')}</td><td>{dict(r['spec']).get('Max guests')}</td><td>{dict(r['spec']).get('Beds')}</td><td>{dict(r['spec']).get('View')}</td><td>{dict(r['spec']).get('To the beach')}</td></tr>" for r in ROOMS)
rooms_page = f'''{phero('garden6-820x600.jpg','Rooms|&amp; suites','Ninety-eight roundhouse rooms and suites under thatched makuti roofs, from the garden terraces down to the sea.',[('Rooms & suites',None)],[('Rooms & suites','98'),('Categories','6'),('Gardens','6.5 ha')])}
<section class="ch"><div class="wrap intro-grid">
  <div><span class="kicker">Where you'll sleep</span></div>
  <div><p class="reveal-text" data-words>Every room is a traditional African roundhouse, with large patio doors opening onto a balcony or terrace.</p>
  <div class="prose"><p>The higher terraces sit among the gardens near reception and the Bahari Bar. The lower terrace is closer to the pool and the beach, and the Seafront chalets are just steps from the sand.</p></div></div>
</div></section>
<section class="ch bg-sand" style="padding-top:clamp(70px,8vw,110px)"><div class="wrap">
  {sec_head('Choose your room','Six ways to stay','Garden rooms on the upper terraces, Deluxe chalets near the pool, or a Seafront room on the beach.')}
  <div class="room-grid">{''.join(room_card(r) for r in ROOMS)}</div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('At a glance','Compare the rooms','Sizes include the entrance, cupboard, bathroom, room and balcony or terrace.')}
  <div class="tbl-wrap"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Guests</th><th>Beds</th><th>View</th><th>To the beach</th></tr></thead><tbody>{compare_rows}</tbody></table></div>
</div></section>
<section class="ch bg-navy"><div class="wrap">
  {sec_head('In every room','The comforts that come as standard','All categories share the same in-room amenities.',light=True)}
  <div class="amen" style="border-color:var(--line-l)">{''.join(f'<div style="border-color:var(--line-l)">{a}</div>' for a in AMEN)}</div>
</div></section>
{cta()}
{next_page('Next', 'Restaurants &amp; bars', 'dining.html', 'jr1-1140x469.jpg')}'''
page('rooms.html', 'Rooms & Suites · Ocean Paradise Zanzibar', rooms_page, active='Stay')

# ---------- ROOM DETAIL
for i, r in enumerate(ROOMS):
    nxt = ROOMS[(i + 1) % len(ROOMS)]
    others = [x for x in ROOMS if x is not r][:3]
    spec = ''.join(f'<li><span>{k}</span><b>{v}</b></li>' for k, v in r['spec'])
    notes = ''.join(f'<div class="note"><b>{k}</b><span>{v}</span></div>' for k, v in r['notes'])
    sd = dict(r['spec'])
    body = f'''{phero(r['hero'], r['name'].replace(' (Deluxe) ', '|(Deluxe) ').replace('Family Unit','|Family Unit'), r['lead'], [('Rooms & suites','rooms.html'),(r['name'],None)], [('Size',sd.get('Size')),('Guests','Up to '+sd.get('Max guests')),('View',sd.get('View'))])}
<section class="ch"><div class="wrap room-detail">
  <div>
    <span class="kicker">The room</span>
    <p class="serif-lg" style="margin:24px 0 26px">{r['lead']}</p>
    <div class="prose">{''.join(f'<p>{p}</p>' for p in r['body'])}</div>
    <h3 class="h3-sec">In the room</h3>
    {amen_grid()}
    <h3 class="h3-sec">Good to know</h3>
    <div class="notes" style="margin-top:20px">{notes}</div>
  </div>
  <aside class="spec-card"><h4>{E(r['name'])}</h4><div class="sub">Roundhouse · {r['tag']}</div><ul class="spec">{spec}</ul>
    <a class="btn block" href="#" data-book>Book this room</a><a class="btn out block" href="{WA}" target="_blank" rel="noopener">Ask on WhatsApp</a></aside>
</div></section>
{strip(r['gallery'], 'Inside the ' + E(r['name']))}
<section class="ch bg-sand"><div class="wrap">
  {sec_head('Other rooms','You may also like')}
  <div class="room-grid">{''.join(room_card(o, ' on-cream') for o in others)}</div>
</div></section>
{next_page('Next room', E(nxt['name']), f"room-{nxt['slug']}.html", nxt['hero'])}'''
    page(f"room-{r['slug']}.html", f"{r['name']} · Ocean Paradise Zanzibar", body, active='Stay', desc=r['lead'])

# ---------- DINING OVERVIEW
dining = f'''{phero('restaurant6.jpg','Restaurants|&amp; bars','Three restaurants and two bars, from panoramic breakfasts two floors up to seafood dinners on the beach.',[('Restaurants & bars',None)],[('Restaurants','3'),('Bars','2'),('All Inclusive drinks','10:00 – 23:00')])}
<section class="ch"><div class="wrap intro-grid">
  <div><span class="kicker">Eat &amp; drink</span></div>
  <div><p class="reveal-text" data-words>Fresh seafood bought each day from the village fishermen, Swahili spice, wood-fired pizza and cocktails in the pool.</p>
  <div class="prose"><p>The day moves around the resort: breakfast at the Ocean Restaurant, lunch on the beach at Mawimbi, happy hour at Jahazi by the pool, and a film or the big match at Bahari in the evening.</p></div></div>
</div></section>
<section class="ch" style="padding-top:0"><div class="wrap">
  <div class="dine-grid">
    <div class="dine-visual" id="dineVisual">{venue_imgs}<div class="lbl">Now showing<b id="dineName">{VENUES[0]['name']}</b></div></div>
    <div class="venues">{venue_list}</div>
  </div>
</div></section>
<section class="ch bg-navy"><div class="wrap split">
  <div>
    <span class="kicker light">All Inclusive</span><h2>Sign the docket. No wristbands.</h2>
    <p class="lead">Upgrade from Half Board and everything from the buffets to the house cocktails is on the docket, 100% discounted.</p>
    <div class="facts"><div><b>USD 46</b><small>Per adult, per night</small></div><div><b>USD 23</b><small>Children 3–12, per night</small></div><div><b>Free</b><small>Infants 0–2</small></div><div><b>10–23h</b><small>Drinks served daily</small></div></div>
    <div style="margin-top:36px"><a class="btn ghost" href="offers.html#all-inclusive">Offer details</a></div>
  </div>
  <div class="media"><img data-speed="-12" src="{I('beach5.jpg')}" alt=""></div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Good to know','Dress codes','We ask guests to dress respectfully towards one another and our local staff.')}
  <details class="acc"><summary>Breakfast, lunch &amp; afternoon tea</summary><div class="acc-b">Casual, but respectful of other guests and staff.</div></details>
  <details class="acc"><summary>Dinner: gentlemen</summary><div class="acc-b">Knee-length cargo shorts or trousers, with a shirt that covers the shoulders. No bare feet, tank tops, swimwear or gym wear.</div></details>
  <details class="acc"><summary>Dinner: ladies</summary><div class="acc-b">A non-transparent summer dress, or knee-length shorts with a top that covers the shoulders and upper body. No bare feet, transparent clothing, mini skirts or shorts, swimwear or gym wear.</div></details>
  <details class="acc"><summary>Children</summary><div class="acc-b">Children are also asked not to come to dinner barefoot.</div></details>
</div></section>
{cta('Reserve a table or plan your stay', 'Call +255 774 440 990 or message us on WhatsApp. For Mawimbi dinners and groups, visit Guest Relations during your stay.')}
{next_page('Next', 'Health &amp; recreation', 'recreation.html', 'beach7.jpg')}'''
page('dining.html', 'Restaurants & Bars · Ocean Paradise Zanzibar', dining, active='Dining')

# ---------- VENUE DETAIL
for i, v in enumerate(VENUES):
    nxt = VENUES[(i + 1) % len(VENUES)]
    hours = ''.join(f'<li><div><b>{a}</b><span>{b}</span></div><time>{c}</time></li>' for a, b, c in v['hours'])
    others = [x for x in VENUES if x is not v]
    oc = ''.join(f'''<a class="room on-cream" href="dining-{o['slug']}.html"><div class="ph"><img src="{I(o['thumb'])}" alt="" loading="lazy"><span class="tag">{o['short'].split(' · ')[0]}</span></div><div class="body"><h3>{E(o['name'])}</h3><p>{o['lead']}</p><div class="foot"><small>{o['location']}</small><span class="link">Discover <span>→</span></span></div></div></a>''' for o in others[:3])
    extra = f'<div class="note" style="margin-top:20px"><b>Reservations</b><span>{v["reserve"]}</span></div>' if v.get('reserve') else ''
    meal = f'<div class="note" style="margin-top:14px"><b>Meal plan</b><span>{v["meal"]}</span></div>' if v.get('meal') else ''
    body = f'''{phero(v['hero'], v['name'].replace(' & ', '|&amp; ').replace(' Restaurant','|Restaurant'), v['lead'], [('Restaurants & bars','dining.html'),(v['name'],None)], [('Where',v['location']),('Open',v['hours'][0][2]),('Dress',v['dress'][0])])}
<section class="ch"><div class="wrap split" style="align-items:start">
  <div>
    <span class="kicker">{v['short']}</span>
    <p class="serif-lg" style="margin:24px 0 26px">{v['lead']}</p>
    <div class="prose">{''.join(f'<p>{p}</p>' for p in v['body'])}</div>
    {meal}{extra}
  </div>
  <div>
    <h3 class="h3-sec" style="margin-top:0">Opening hours</h3>
    <ul class="hours" style="margin-top:20px">{hours}</ul>
    <h3 class="h3-sec" style="margin-top:50px">Dress code</h3>
    <p class="muted" style="margin-top:14px">{v['dress'][1]}</p>
    <div style="margin-top:34px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="tel:+255774440990">Call to reserve</a><a class="btn out" href="{WA}" target="_blank" rel="noopener">WhatsApp</a></div>
  </div>
</div></section>
{strip(v['gallery'], 'At ' + v['name'])}
<section class="ch bg-sand"><div class="wrap">{sec_head('More places to eat &amp; drink','Elsewhere at the resort')}<div class="room-grid">{oc}</div></div></section>
{next_page('Next', E(nxt['name']), f"dining-{nxt['slug']}.html", nxt['hero'])}'''
    page(f"dining-{v['slug']}.html", f"{v['name']} · Ocean Paradise Zanzibar", body, active='Dining', desc=v['lead'])

# ---------- RECREATION + SPA
rec = f'''{phero('beach7.jpg','Health|&amp; recreation','Dive the reef, sail the lagoon, explore Stone Town, then come back to a hot tub, a cold tub and a massage.',[('Health & recreation',None)],[('Dive centre','PADI accredited'),('Spa','4 treatment rooms'),('Tours','From the tour office')])}
<section class="ocean"><div class="stick">
  <div class="frame"><img src="{I('activities2.jpg')}" alt=""></div>
  <div class="txt"><span class="kicker light">On the water</span><h2>The lagoon is your playground</h2><p>Windsurfing, sailing and kayaking from the beach, and dolphin tours further out.</p></div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Things to do','Under the water, on it, and beyond','The animation team runs friendly competitions, and the tour office can book every excursion.')}
  <div class="exp-list">{exp_list}</div>
</div></section>
<section class="ch bg-sand"><div class="wrap split">
  <div class="media"><img data-speed="-12" src="{I('recration-1.jpg')}" alt="Diving"></div>
  <div>
    <span class="kicker">Diving</span><h2>Learn to dive on the North East coast</h2>
    <div class="prose"><p>A PADI-accredited dive company on site runs and supervises every dive trip. Beginners can take full tuition and certification with qualified instructors.</p>
    <p>For the best visibility, come in July, August, February or March.</p></div>
    <div style="margin-top:30px"><a class="link" href="https://www.zanzibaroneocean.com" target="_blank" rel="noopener">One Ocean dive centre <span>→</span></a></div>
  </div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Excursions','Beyond the resort','Book at the on-site tour office.')}
  <div class="info-grid">
    <div class="info"><em>01</em><h3>Spice Island tour</h3><p>Visit the plantations that gave Zanzibar its nickname, the Spice Island.</p></div>
    <div class="info"><em>02</em><h3>Stone Town</h3><p>The old city and cultural heart of Zanzibar: winding alleys, bazaars, mosques and grand Arab houses.</p></div>
    <div class="info"><em>03</em><h3>Jozani Forest</h3><p>See the rare Red Colobus monkeys in the island's forest.</p></div>
  </div>
</div></section>
<section class="ch bg-navy" id="spa"><div class="wrap spa-grid">
  <div>
    <span class="kicker light">Spa &amp; wellness</span><h2>An African-themed spa</h2>
    <p class="lead">Move between the hot tub and the cold tub, then choose a massage, a facial or a body, hand or foot treatment.</p>
    <div class="facts"><div><b data-count="4">4</b><small>Massage rooms</small></div><div><b data-count="2">2</b><small>Jacuzzis</small></div><div><b>Steam</b><small>Steam room</small></div><div><b>Sauna</b><small>Dry heat</small></div></div>
    <div class="chips"><span>Massages</span><span>Therapies</span><span>Facials</span><span>Body treatments</span><span>Hand treatments</span><span>Foot treatments</span><span>Hot &amp; cold tubs</span></div>
  </div>
  <div class="spa-stack">
    <figure class="s1"><img data-speed="-10" src="{I('Spa-Reception.jpg')}" alt=""></figure>
    <figure class="s2"><img data-speed="-20" src="{I('Spa-Jacuzzi.jpg')}" alt=""></figure>
    <figure class="s3"><img data-speed="-15" src="{I('Spa-Lounge-Area.jpg')}" alt=""></figure>
  </div>
</div></section>
<section class="ch"><div class="wrap split rev">
  <div class="media wide"><img data-speed="-12" src="{I('Spa-Fitness-Centre.jpg')}" alt="Fitness centre"></div>
  <div><span class="kicker">Fitness centre</span><h2>Keep moving</h2><div class="prose"><p>The fitness centre is set up for light exercise, with dumbbells up to 14 kg. Or swap the gym for a game of beach volleyball, billiards or table tennis.</p></div></div>
</div></section>
<section class="ch bg-sand"><div class="wrap split">
  <div class="media"><img data-speed="-12" src="{I('activities3.jpg')}" alt="Live band"></div>
  <div><span class="kicker">Evenings</span><h2>Live music under the stars</h2><div class="prose"><p>Local bands play at the themed buffet dinners at Jahazi, and there are movies and the big sporting events on the screen at Bahari Bar every night.</p></div><div style="margin-top:30px"><a class="link" href="dining.html">Restaurants &amp; bars <span>→</span></a></div></div>
</div></section>
{strip(['recration-1.jpg','recration-2.jpg','recration-3.jpg','recration-4.jpg','activities2.jpg','activities4.jpg','Spa-Jacuzzi.jpg','Spa-Lounge-Area.jpg'],'Moments at the resort')}
{next_page('Next', 'Weddings &amp; honeymoons', 'weddings.html', 'weddings2.jpg')}'''
page('recreation.html', 'Health & Recreation · Ocean Paradise Zanzibar', rec, active='Experiences')

# ---------- WEDDINGS
wed = f'''{phero('weddings2.jpg','Weddings|&amp; honeymoons','Tie the knot on a white-sand beach, with the Indian Ocean behind you.',[('Weddings & honeymoons',None)])}
<section class="ch"><div class="wrap intro-grid">
  <div><span class="kicker">Your day</span></div>
  <div><p class="reveal-text" data-words>Say yes barefoot on the sand, then celebrate as the sun sets over the gardens.</p>
  <div class="prose"><p>Our sales team looks after everything from the ceremony to the celebrations afterwards, so you can simply enjoy it.</p><p>Then slow down: a lounger by the pool, or a hammock under a shady tree.</p></div>
  <div style="margin-top:34px"><a class="btn" href="contact.html">Talk to our wedding team</a></div></div>
</div></section>
<section class="ch bg-navy"><div class="wrap">
  {sec_head('Honeymoon extras','Three gifts for newlyweds','Show your official wedding certificate (dated within the last six months) and these are on us.',light=True)}
  <div class="info-grid">
    <div class="info"><em>01</em><h3>Fruit &amp; flowers</h3><p>A basket of fruit and flowers waiting in your room when you arrive.</p></div>
    <div class="info"><em>02</em><h3>Lobster on the beach</h3><p>A romantic lobster dinner on the beach during your stay, with a bottle of sparkling wine.</p></div>
    <div class="info"><em>03</em><h3>Couples foot ritual</h3><p>A foot ritual massage for two at the spa.</p></div>
  </div>
</div></section>
<section class="ch"><div class="wrap split">
  <div class="media"><img data-speed="-12" src="{I('weddings1.jpg')}" alt=""></div>
  <div><span class="kicker">Good to know</span><h2>How the honeymoon extras work</h2>
  <div class="prose"><p>To receive the extras, please bring an official wedding certificate dated no more than six months before your stay. Photos, invitations, social media albums and engraved rings can't be accepted as proof.</p>
  <p>Without the certificate, the resort may decline the extras. They can't be exchanged for other services, items, discounts, money or credit.</p></div></div>
</div></section>
{strip(['weddings2.jpg','weddings1.jpg','mr2s.jpg','mr1s.jpg','recration-4.jpg','Junior-Suite-Interior-Double.-820x600.jpg'],'Love on the North East coast')}
{cta('Start planning your Zanzibar wedding','Tell us your dates and ideas and our sales team will come back to you.')}
{next_page('Next', 'Conference &amp; groups', 'conference.html', '2017/12/AMP_9066.jpg')}'''
page('weddings.html', 'Weddings & Honeymoons · Ocean Paradise Zanzibar', wed, active='Experiences')

# ---------- CONFERENCE
conf = f'''{phero('meeting-room-1140x469.jpg','Conference|&amp; groups','A 415 m² round conference room for up to 145, a boardroom for breakouts, and the beach for everything after.',[('Conference & groups',None)],[('Main room','415 m²'),('Up to','145 theatre'),('Boardroom','42 m²')])}
<section class="ch"><div class="wrap intro-grid">
  <div><span class="kicker">Meet by the ocean</span></div>
  <div><p class="reveal-text" data-words>Work in a fully air-conditioned round room with a built-in screen and projector, then take the team to the beach.</p>
  <div class="prose"><p>Our sales team gives hands-on support with both the conference and the social side of your event, from AV technicians to gala dinners.</p></div></div>
</div></section>
<section class="ch bg-sand"><div class="wrap">
  {sec_head('Capacities','Two rooms, every layout','Seating by layout.')}
  <div class="tbl-wrap"><table class="tbl"><thead><tr><th>Room</th><th>Size</th><th>Theatre</th><th>Dining</th><th>Classroom</th><th>Boardroom</th><th>U-shape</th></tr></thead><tbody>
  <tr><td>Conference room</td><td>415 m²</td><td class="num">145</td><td class="num">110</td><td class="num">100</td><td class="num">42</td><td class="num">45</td></tr>
  <tr><td>Boardroom</td><td>42 m²</td><td class="num">25</td><td class="num">–</td><td class="num">12</td><td class="num">16</td><td class="num">10</td></tr>
  </tbody></table></div>
  <p class="muted" style="margin-top:16px;font-size:14px">The conference room also seats 100 in a U-shape with chairs only.</p>
</div></section>
<section class="ch"><div class="wrap split">
  <div>
    <span class="kicker">Packages</span><h2>Full day or half day</h2>
    <ul class="hours" style="margin-top:20px">
      <li><div><b>Full-day package</b><span>Conference room &amp; boardroom, AV, Wi-Fi, flip charts, notepads &amp; pens, mints, water, lunch, 2 tea/coffee breaks</span></div><time>Full day</time></li>
      <li><div><b>Half-day package</b><span>All of the above, with 1 tea/coffee break</span></div><time>Half day</time></li>
    </ul>
    <h3 class="h3-sec" style="margin-top:50px">On request</h3>
    <div class="chips" style="margin-top:18px"><span>Additional AV</span><span>Accommodation</span><span>Welcome dinner &amp; cocktail</span><span>Gala dinner</span><span>Team excursions</span><span>Spa treatments</span><span>Coffee bar</span></div>
  </div>
  <div class="media"><img data-speed="-12" src="{I('2017/12/AMP_9066.jpg')}" alt=""></div>
</div></section>
<section class="ch bg-navy"><div class="wrap">
  {sec_head('Equipment','Everything on hand','Supported by trained audio-visual technicians.',light=True)}
  <div class="info-grid four">
    <div class="info"><em>01</em><h3>Screen &amp; projector</h3><p>Built-in screen and LCD projector in the main room.</p></div>
    <div class="info"><em>02</em><h3>AV &amp; podium</h3><p>Audio-visual equipment and a podium, with technical support.</p></div>
    <div class="info"><em>03</em><h3>Wi-Fi</h3><p>In both the conference room and the boardroom.</p></div>
    <div class="info"><em>04</em><h3>Flip charts</h3><p>Two flip charts with marker pens.</p></div>
  </div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Incentives','Make the evenings unforgettable','Entertainment for private dinners.')}
  <div class="chips" style="margin-top:0"><span>Acrobats</span><span>DJ</span><span>Maasai show</span><span>Local dance group</span><span>Live band</span></div>
</div></section>
{strip(['2017/12/AMP_9066.jpg','meeting-room-1140x469.jpg','activities3.jpg','restaurant7.jpg','recration-2.jpg'],'Events at Ocean Paradise')}
{cta('Plan your conference or incentive trip','Send us your dates, group size and ideas, and our sales team will put together a proposal.')}
{next_page('Next', 'Special offers', 'offers.html', 'beach5.jpg')}'''
page('conference.html', 'Conference & Incentive Groups · Ocean Paradise Zanzibar', conf, active='Experiences')

# ---------- OFFERS
periods = '<div class="periods"><span>1 Jun – 15 Jul 2026</span><span>21 Aug – 22 Dec 2026</span><span>10 Jan – 31 Mar 2027</span></div>'
offers = f'''{phero('beach5.jpg','Special|offers','We guarantee the best rates all year. Book direct for these offers.',[('Special offers',None)],short=True)}
<section class="ch"><div class="wrap">
  <div class="offer" id="direct"><div class="o-img"><img src="{I('resort7.jpg')}" alt=""><span class="big">10%</span></div><div class="o-body">
    <span class="kicker">Book direct</span><h3>10% off direct website bookings</h3>
    <p>Book through our official website and save 10% on qualifying nights, in every room category.</p>
    <p class="muted" style="margin-top:18px;font:600 11px var(--sans);letter-spacing:.16em;text-transform:uppercase">Valid for stays</p>{periods}
    <a class="btn" href="#" data-book>Book direct</a>
    <p class="fine">Direct online bookings only. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability. The discount applies to qualifying nights only.</p>
  </div></div>
  <div class="offer" id="all-inclusive"><div class="o-img"><img src="{I('beach5.jpg')}" alt=""><span class="big">AI</span></div><div class="o-body">
    <span class="kicker">All Inclusive</span><h3>All Inclusive, no wristbands</h3>
    <p>An upgrade on top of the Half Board rate. Sign the order docket for everything; included items are 100% discounted.</p>
    <div class="price-row"><div><b>USD 46</b><small>Adults (13+), per night</small></div><div><b>USD 23</b><small>Children 3–12, per night</small></div><div><b>Free</b><small>Infants 0–2</small></div></div>
    <ul class="ticks"><li>Buffet breakfast, buffet lunch &amp; themed buffet dinner</li><li>Afternoon coffee or tea with a snack</li><li>Soft drinks, bottled water &amp; fresh juices</li><li>Local beer, house wine &amp; local spirits</li><li>Daily cocktail specials, coffee &amp; tea</li></ul>
    <a class="btn" href="#" data-book>Book with All Inclusive</a>
    <p class="fine">Runs from 12:00 on arrival to 12:00 on departure, with drinks served daily from 10:00 to 23:00. Must cover the whole booking and every night. Valid 6 January 2026 to 5 January 2028.</p>
  </div></div>
  <div class="offer" id="long-stay"><div class="o-img"><img src="{I('Superior-Seafront-Exterior-820x600.jpg')}" alt=""><span class="big">7=6</span></div><div class="o-body">
    <span class="kicker">Long stay</span><h3>Stay 7 nights, save up to 19%</h3>
    <p>Stay seven nights or more and the last night is on us, in the Deluxe, Deluxe Seafront and Junior Suite categories.</p>
    <p class="muted" style="margin-top:18px;font:600 11px var(--sans);letter-spacing:.16em;text-transform:uppercase">Valid for stays</p>{periods}
    <a class="btn" href="#" data-book>Plan a long stay</a>
    <p class="fine">Direct website bookings only. Minimum 7 nights within the stay periods. Not valid on Full Board or All Inclusive upgrades or holiday supplements. Subject to availability.</p>
  </div></div>
</div></section>
{cta()}
{next_page('Next', 'About the resort', 'about.html', 'resort5.jpg')}'''
page('offers.html', 'Special Offers · Ocean Paradise Zanzibar', offers, active='Offers')

# ---------- ABOUT
about = f'''{phero('resort5.jpg','A touch of|the unconventional','A leading five-star resort on Zanzibar\'s North East coast, facing the Indian Ocean.',[('About us',None)])}
<section class="ch welcome"><div class="wrap grid">
  <div><span class="kicker">Our story</span>
    <p class="reveal-text" data-words>Impressive, intimate and instantly inviting: a roundhouse resort where the gardens run all the way down to the sea.</p>
    <div class="prose"><p>Ocean Paradise Resort &amp; Spa is built in the style of a traditional African roundhouse, with modern comforts inside. Round chalets with thatched makuti roofs sit among landscaped gardens, around a waterfall feature and one of the largest pools on the island.</p>
    <p>The resort is partially owned and managed by Gulf Hotels Group.</p></div>
    <div class="stats"><div><b data-count="98">98</b><small>Rooms &amp; suites</small></div><div><b data-count="6.5" data-dec="1">6.5</b><small>Hectares</small></div><div><b data-count="2004">2004</b><small>Year opened</small></div><div><b data-count="45">45</b><small>Min. from airport</small></div></div>
  </div>
  <div class="collage">
    <figure class="a"><img data-speed="-12" src="{I('resort2.jpg')}" alt=""></figure>
    <figure class="b"><img data-speed="-22" src="{I('garden6-820x600.jpg')}" alt=""></figure>
    <div class="badge"><svg width="30" height="30" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.3"><circle cx="12" cy="9" r="6"/><path d="M8.5 14 7 22l5-3 5 3-1.5-8"/></svg><div><b>Gulf Hotels Group</b><small>Partially owned &amp; managed</small></div></div>
  </div>
</div></section>
<section class="arrival">
  <div class="intro"><div class="wrap"><div><span class="kicker light">Arrival</span><h2>The first walk through</h2></div>
  <p>About 45 minutes from Zanzibar Airport, through unspoilt scenery and traditional villages.</p></div></div>
  <div class="track-wrap"><div class="track" id="track">
    <div class="panel"><div class="ph"><img src="{I('resort3.jpg')}" alt=""></div><div class="cap"><em>01</em><div><h3>Reception, and the sea</h3><p>You're welcomed with a view of the ocean.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('resort1.jpg')}" alt=""></div><div class="cap"><em>02</em><div><h3>Palm-lined grounds</h3><p>Paths lead through landscaped gardens.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('Superior-Exterior-3-820x600.jpg')}" alt=""></div><div class="cap"><em>03</em><div><h3>Makuti-roofed chalets</h3><p>Round chalets under traditional thatch.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('beach4.jpg')}" alt=""></div><div class="cap"><em>04</em><div><h3>The great pool</h3><p>One of the largest on the island, with a waterfall feature.</p></div></div></div>
    <div class="panel"><div class="ph"><img src="{I('beach3.jpg')}" alt=""></div><div class="cap"><em>05</em><div><h3>The white-sand beach</h3><p>The Indian Ocean, at the end of the garden.</p></div></div></div>
    <div class="panel end"><span class="kicker light">Explore</span><h3>See how you'll spend your days.</h3><p>Rooms, restaurants, the spa and the reef.</p><a class="btn" href="rooms.html">Rooms &amp; suites</a></div>
  </div></div>
</section>
<section class="ch"><div class="wrap">
  {sec_head('Since 2004','Part of the village','From the day the resort opened, the owners have worked with the neighbouring village of Pwani Mchangani.')}
  <div class="timeline">
    <div class="t"><em>2004</em><h3>The resort opens</h3><p>Ocean Paradise welcomes its first guests on the North East coast.</p></div>
    <div class="t"><em>The early years</em><h3>A mosque, a school and a dispensary</h3><p>The first community projects in Pwani Mchangani.</p></div>
    <div class="t"><em>23 December 2013</em><h3>A maternity clinic</h3><p>Built by the project and handed to the Ministry of Health.</p></div>
    <div class="t"><em>Today</em><h3>Local by design</h3><p>Seafood from village fishermen, local produce, and neighbours on the team.</p></div>
  </div>
  <div style="margin-top:20px"><a class="link" href="community.html">Our community project <span>→</span></a></div>
</div></section>
{cta()}
{next_page('Next', 'About Zanzibar', 'zanzibar.html', 'beach3.jpg')}'''
page('about.html', 'About Us · Ocean Paradise Zanzibar', about, active='Resort')

# ---------- ZANZIBAR
months = ['Jan','Feb','Mar','Apr','May','Jun','Jul','Aug','Sep','Oct','Nov','Dec']
# relative "comfort" bar heights, illustrative from the page's text (cooler Jun–Oct, dry hot Dec–Feb, long rains Apr–May, short rains Nov)
heights = [80,85,75,35,35,95,100,100,100,95,60,80]
tags = {0:[], 1:['dive'], 2:['dive'], 3:['rain'], 4:['rain'], 5:['kite'], 6:['dive','kite'], 7:['dive','kite'], 8:['kite'], 9:['kite'], 10:['rain'], 11:[]}
tagname = {'dive':'Dive','kite':'Kite','rain':'Rains'}
clim = ''.join(f'<div class="m"><div class="bar"><i style="height:{h}%"></i></div><small>{m}</small><div class="tags">{"".join(f"<span class=tg-{t}>{tagname[t]}</span>" for t in tags[i])}</div></div>' for i, (m, h) in enumerate(zip(months, heights)))
zan = f'''{phero('beach3.jpg','About|Zanzibar','Turquoise water, spice-scented markets and a stone city that has barely changed in 200 years.',[('About Zanzibar',None)],[('Temperature','25 – 28°C'),('Sunshine','7 – 8 hrs a day'),('Languages','Kiswahili &amp; English')])}
<section class="ch"><div class="wrap split">
  <div><span class="kicker">Stone Town</span><h2>The island's cultural heart</h2>
  <div class="prose"><p>Stone Town, the old city, has stayed largely unchanged for about 200 years. Lose yourself in its winding alleys, bazaars, mosques and grand Arab houses.</p><p>Our tour office can arrange a visit for history and shopping.</p></div></div>
  <div class="media"><img data-speed="-12" src="{I('resort4.jpg')}" alt=""></div>
</div></section>
<section class="ch bg-navy"><div class="wrap">
  {sec_head('When to come','Holiday weather most of the year','Long rains fall in April and May, and short rains can come in November. June to October is cooler and less humid; December to February is dry but hot.',light=True)}
  <div class="climate">{clim}</div>
  <div class="legend"><span><i style="background:linear-gradient(var(--peach),var(--rust))"></i>Relative conditions (illustrative)</span><span><i class="tg-dive"></i>Best diving</span><span><i class="tg-kite"></i>Kitesurf season</span><span><i class="tg-rain"></i>Rains</span></div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Before you go','Good to know')}
  <div class="info-grid">
    <div class="info"><em>01</em><h3>Dress &amp; culture</h3><p>Zanzibar is predominantly Muslim. In towns and villages, please cover shoulders and knees. Beach and resort areas are more relaxed. Breaking the dress code can bring fines of US$700 to US$5,000.</p></div>
    <div class="info"><em>02</em><h3>Currency</h3><p>The Tanzanian Shilling is the official currency, and US dollars, euros and pounds are widely accepted. Exchange money at a bank or registered bureau, not at hotels.</p></div>
    <div class="info"><em>03</em><h3>Language</h3><p>Kiswahili and English are spoken. A friendly "Jambo" goes a long way.</p></div>
  </div>
</div></section>
<section class="band"><div class="bg" style="background-image:url('{I('activities2.jpg')}')"></div><div class="wrap">
  <span class="kicker light">On the water</span><h2>Dive Jul–Aug &amp; Feb–Mar. Kite Jun–Oct.</h2>
  <p>Our PADI dive centre and water-sports team are on the beach all year.</p><a class="btn ghost" href="recreation.html">Health &amp; recreation</a>
</div></section>
{cta()}
{next_page('Next', 'Community project', 'community.html', 'photo1.jpg')}'''
page('zanzibar.html', 'About Zanzibar · Ocean Paradise Zanzibar', zan, active='Resort')

# ---------- COMMUNITY
com = f'''{phero('resort2.jpg','Community|project','Since 2004 the resort has worked with the neighbouring village of Pwani Mchangani: a mosque, a school, a dispensary and a maternity clinic.',[('Community project',None)])}
<section class="ch"><div class="wrap intro-grid">
  <div><span class="kicker">How it began</span></div>
  <div><p class="reveal-text" data-words>The owners visited the village during construction, and after the resort opened in 2004 they began building with it.</p>
  <div class="prose"><p>The first project was a mosque, then a school, then a shared dispensary, which is still the only health clinic for the people nearby.</p></div></div>
</div></section>
<section class="ch bg-navy"><div class="wrap">
  {sec_head('The village today','Pwani Mchangani in numbers','The figures behind the project.',light=True)}
  <div class="stats" style="grid-template-columns:repeat(3,1fr)">
    <div><b data-count="2500">2,500</b><small>Residents</small></div><div><b data-count="638">638</b><small>Children at the village school</small></div><div><b data-count="35" data-suf="%">35%</b><small>Adult literacy</small></div>
    <div><b data-count="3" data-pre="&lt; $">&lt; $3</b><small>Average income per person, per month</small></div><div><b data-count="6">6</b><small>Average family size</small></div><div><b data-count="5" data-suf="%">5%</b><small>Go on to further education</small></div>
  </div>
</div></section>
<section class="ch"><div class="wrap split">
  <div class="media"><img data-speed="-12" src="{I('photo1.jpg')}" alt=""></div>
  <div><span class="kicker">Maternal health</span><h2>A maternity clinic for the village</h2>
  <div class="prose"><p>Many women still travel long distances, at real cost, to give birth, and some deliver at home without medical help.</p><p>The project built a maternity clinic, which opened on 23 December 2013 and was handed over to the Ministry of Health.</p></div></div>
</div></section>
<section class="ch bg-sand"><div class="wrap split rev">
  <div class="media"><img data-speed="-12" src="{I('photo.jpg')}" alt=""></div>
  <div><span class="kicker">Education</span><h2>638 children, one school</h2>
  <div class="prose"><p>About 415 primary pupils (ages 6 to 15) and 223 secondary pupils (ages 15 to 20) are enrolled. The goals are better literacy, computer skills and languages, and long-term scholarship funds for capable students who can't afford further study.</p></div></div>
</div></section>
<section class="ch"><div class="wrap">
  {sec_head('Responsible tourism','How the resort gives back every day')}
  <div class="info-grid four">
    <div class="info"><em>01</em><h3>Local sourcing</h3><p>Most of the seafood is bought daily from village fishermen, and fresh produce is sourced locally.</p></div>
    <div class="info"><em>02</em><h3>Local jobs</h3><p>Villagers work as gardeners, room stewards, cooks and maintenance staff.</p></div>
    <div class="info"><em>03</em><h3>Water</h3><p>No bathtubs, to save water, and resort water is recycled for the gardens.</p></div>
    <div class="info"><em>04</em><h3>Plastic</h3><p>Bottles are recycled, the village collects plastic waste, and staff and pupils clean the beach together.</p></div>
  </div>
</div></section>
<section class="band"><div class="bg" style="background-image:url('{I('photo4_preview.jpeg')}')"></div><div class="wrap">
  <span class="kicker light">Get involved</span><h2>Take a free village tour</h2>
  <p>Ask our staff about the programmes, or speak to Management about donations, which are always welcome.</p><a class="btn ghost" href="contact.html">Get in touch</a>
</div></section>
{next_page('Next', 'Gallery', 'gallery.html', 'beach4.jpg')}'''
page('community.html', 'Community Project · Ocean Paradise Zanzibar', com, active='Resort')

# ---------- GALLERY
G = {
 'resort':['resort1.jpg','resort2.jpg','resort3.jpg','resort5.jpg','resort7.jpg','garden6-820x600.jpg','Superior-Exterior-3-820x600.jpg','Superior-Seafront-Exterior-820x600.jpg','Junior-Suite-820x600.jpg','resort6.jpg'],
 'rooms':['rooms1.jpg','rooms2.jpg','rooms3.jpg','Junior-Suite-Lounge-820x600.jpg','Superior-Seafront-Interior-Double.-820x600.jpg','All-Rooms-Interior-Twin.-820x600.jpg','Superior-Interior-Bathroom.-820x600.jpg','garden3-820x600.jpg'],
 'beach':['beach1.jpg','beach2.jpg','beach3.jpg','beach4.jpg','beach5.jpg','beach6.jpg','beach7.jpg','recration-3.jpg','recration-4.jpg'],
 'activities':['activities1.jpg','activities2.jpg','activities3.jpg','activities4.jpg','recration-1.jpg','recration-2.jpg','Spa-Jacuzzi.jpg','Spa-Lounge-Area.jpg','Spa-Reception.jpg'],
 'dining':['restaurant1.jpg','restaurant2.jpg','restaurant4.jpg','restaurant5.jpg','restaurant6.jpg','restaurant7.jpg','mr2s.jpg','oc-rest3s.jpg','bbl2s.jpg','jr1s.jpg'],
}
labels = [('all','All'),('resort','Resort'),('rooms','Rooms'),('beach','Beach &amp; pool'),('activities','Activities &amp; spa'),('dining','Restaurants &amp; bars')]
figs = []
order = []
for k, lst in G.items():
    for x in lst: order.append((k, x))
# interleave categories for a nicer "All" view
inter = []
mx = max(len(v) for v in G.values())
for n in range(mx):
    for k, lst in G.items():
        if n < len(lst): inter.append((k, lst[n]))
figs = ''.join(f'<figure data-cat="{k}" data-lb><img src="{I(x)}" alt="" loading="lazy"></figure>' for k, x in inter)
gal = f'''{phero('recration-3.jpg','Gallery','The resort, the rooms, the beach and the pool, the activities and the restaurants.',[('Gallery',None)],short=True)}
<section class="ch"><div class="wrap">
  <div class="filters">{''.join(f'<button data-f="{k}"{" class=on" if k=="all" else ""}>{l}</button>' for k, l in labels)}</div>
  <div class="masonry" data-lb-group>{figs}</div>
</div></section>
<section class="ch tight bg-sand cta"><div class="wrap"><span class="kicker">Watch</span><h2 style="font-size:clamp(36px,4.6vw,64px)">Take it with you</h2><p>Everything about the resort in one place, ready to share.</p><div class="ctas"><a class="btn out" href="{OLD}view-our-online-brochure/" target="_blank" rel="noopener">Online brochure</a></div></div></section>
{next_page('Next', 'Locate us', 'locate.html', 'resort5.jpg')}'''
page('gallery.html', 'Gallery · Ocean Paradise Zanzibar', gal, active='Resort')

# ---------- LOCATE
loc = f'''{phero('resort5.jpg','Find|your way here','Kiwengwa Road, Pwani Mchangani, on the North East coast of Zanzibar.',[('Locate us',None)],[('Latitude','5°56′11.88″ S'),('Longitude','39°21′38.48″ E'),('From the airport','≈ 45 min')],short=True)}
<section class="ch"><div class="wrap contact-grid">
  <div>
    <div class="c-block"><small>Address</small><p>Kiwengwa Road, Pwani Mchangani<br>North East Coast of Zanzibar, Tanzania</p></div>
    <div class="c-block"><small>GPS</small><p>5.936632 S, 39.360688 E</p></div>
    <div class="c-block"><small>Getting here</small><p style="font:400 16px/1.7 var(--sans);color:var(--muted)">About 45 minutes by road from Zanzibar Airport. Satellite navigation (GPS) is the easiest way to find us. In Google Maps, enter "5.936632S 39.360688E".</p></div>
    <div style="margin-top:30px;display:flex;gap:12px;flex-wrap:wrap"><a class="btn" href="https://www.google.com/maps/search/?api=1&query=-5.936632,39.360688" target="_blank" rel="noopener">Open in Google Maps</a><a class="btn out" href="{WA}" target="_blank" rel="noopener">Arrange a transfer</a></div>
  </div>
  <div class="rv"><iframe class="map" loading="lazy" src="https://www.google.com/maps?q=-5.936632,39.360688&z=12&output=embed" title="Map of Ocean Paradise Resort"></iframe></div>
</div></section>
{next_page('Next', 'Contact us', 'contact.html', 'beach2.jpg')}'''
page('locate.html', 'Locate Us · Ocean Paradise Zanzibar', loc, active='Resort')

# ---------- CONTACT
countries = ['Bahrain','Kuwait','Oman','Qatar','Saudi Arabia','United Arab Emirates','—','Austria','Belgium','France','Germany','Italy','Netherlands','Spain','Sweden','Switzerland','United Kingdom','—','Kenya','South Africa','Tanzania','United States','Other']
opts = ''.join('<option disabled>──────</option>' if c == '—' else f'<option>{c}</option>' for c in countries)
contact = f'''{phero('beach2.jpg','We\'d like to|hear from you','We\'re at your service 24 hours a day, 7 days a week.',[('Contact us',None)],short=True)}
<section class="ch"><div class="wrap contact-grid">
  <div>
    <div class="c-block"><small>Phone</small><a href="tel:+255245504000">+255 24 550 4000</a></div>
    <div class="c-block"><small>WhatsApp</small><a href="{WA}" target="_blank" rel="noopener">+255 774 440 990</a></div>
    <div class="c-block"><small>Email</small><a href="mailto:info@oceanparadisezanzibar.com">info@oceanparadisezanzibar.com</a></div>
    <div class="c-block"><small>Address</small><p>Kiwengwa Road, Pwani Mchangani<br>North East Coast, Zanzibar, Tanzania</p></div>
  </div>
  <div>
    <span class="kicker">Enquiries &amp; reservations</span>
    <h2 style="font-size:clamp(34px,3.6vw,52px);margin:18px 0 34px">Send us a message</h2>
    <form class="form">
      <label>First name *<input required name="first"></label>
      <label>Last name *<input required name="last"></label>
      <label>Email address *<input required type="email" name="email"></label>
      <label>Mobile<input type="tel" name="mobile"></label>
      <label>Country<select name="country"><option value="">Select…</option>{opts}</select></label>
      <label>Address<input name="address"></label>
      <label class="full">Your message *<textarea required name="comments" placeholder="Dates, room type, number of guests…"></textarea></label>
      <div class="full"><button class="btn" type="submit">Send enquiry</button></div>
      <div class="ok">Thank you. Your message has been received and our team will be in touch shortly. <em>(Concept: connect this form to the resort's mail or booking system.)</em></div>
    </form>
  </div>
</div></section>
<section style="padding:0"><iframe class="map" loading="lazy" src="https://www.google.com/maps?q=-5.936632,39.360688&z=12&output=embed" title="Map"></iframe></section>'''
page('contact.html', 'Contact Us · Ocean Paradise Zanzibar', contact, active='Contact')

# ---------- CAREERS
car = f'''{phero('resort3.jpg','Careers','Join the team at one of Zanzibar\'s leading five-star resorts.',[('Careers',None)],short=True)}
<section class="ch"><div class="wrap split">
  <div><span class="kicker">Work with us</span><h2>Send us your CV</h2>
  <div class="prose"><p>If you'd like to work at Ocean Paradise, we'd love to hear from you. Email your CV and tell us which area of the resort interests you.</p>
  <p>Many of our team come from the neighbouring village of Pwani Mchangani, working as gardeners, room stewards, cooks and maintenance staff.</p></div>
  <div style="margin-top:30px"><a class="btn" href="mailto:info@oceanparadisezanzibar.com?subject=Careers%20at%20Ocean%20Paradise">Email your CV</a></div></div>
  <div class="media"><img data-speed="-12" src="{I('restaurant7.jpg')}" alt=""></div>
</div></section>
<section class="ch bg-sand"><div class="wrap">{sec_head('Departments','Where you could work')}
  <div class="info-grid four"><div class="info"><h3>Rooms</h3><p>Front office, housekeeping and guest relations.</p></div><div class="info"><h3>Food &amp; beverage</h3><p>Three restaurants, two bars and the kitchens.</p></div><div class="info"><h3>Spa &amp; recreation</h3><p>Therapists, animation and activities.</p></div><div class="info"><h3>Operations</h3><p>Gardens, maintenance and administration.</p></div></div>
</div></section>'''
page('careers.html', 'Careers · Ocean Paradise Zanzibar', car)

# ---------- LEGAL
for slug, title, src in [('privacy', 'Privacy policy', 'privacy-policy/'), ('terms', 'Terms &amp; conditions', 'terms-conditions/')]:
    body = f'''<section class="ch"><div class="wrap narrow">
  <div class="crumbs" style="color:var(--muted)"><a href="index.html">Home</a><i>/</i><span>{title}</span></div>
  <h1 style="font-size:clamp(44px,6vw,80px);margin:10px 0 30px">{title}</h1>
  <div class="note"><b>Concept</b><span>The full legal text from the current website will be moved here when the site is built. You can read the current version <a href="{OLD}{src}" target="_blank" rel="noopener" style="text-decoration:underline">here</a>.</span></div>
</div></section>'''
    page(f'{slug}.html', f"{html.unescape(title)} · Ocean Paradise Zanzibar", body, bodycls='no-hero')

print(len(PAGES), 'pages:', ' '.join(PAGES))
