Ocean Paradise Resort & Spa Zanzibar: website redesign concept
==============================================================

Open index.html in Chrome, Safari or Edge with an internet connection.
Photos load live from the resort's current image server, and fonts and
animation libraries (GSAP, ScrollTrigger, Lenis) load from public CDNs.

Structure
  index.html                Home (scroll story)
  rooms.html                Rooms overview + comparison table
  room-*.html               6 room detail pages
  dining.html               Restaurants & bars overview
  dining-*.html             5 venue pages (hours, dress code, gallery)
  recreation.html           Health & recreation + spa + fitness
  weddings.html             Weddings & honeymoons
  conference.html           Conference & incentive groups
  offers.html               Special offers
  about.html, zanzibar.html, community.html, gallery.html,
  locate.html, contact.html, careers.html, privacy.html, terms.html
  assets/site.css           Shared design system
  assets/site.js            Shared motion and interactions
  _source/build.py          Generator holding all page content (python3 build.py)

Still needed before launch
  - Connect the contact form to the resort's mail system.
  - Swap in a vector logo and high-resolution photos.
  - Move the full privacy and terms text over from the current site.

Brand
  Uses the resort's current logo (opr-logo-new.png from their website, shown
  on a white panel as on their site), their turquoise / deep teal / sky blue /
  palm green colours, and their typeface (Barlow Condensed, with Barlow for
  body text). Their logo file is only 180 x 70 px: ask for the vector (SVG/EPS)
  version for sharp display on high-resolution screens.

Hero film
  0:00-0:14 of "Zanzibar Island 4K Drone | Tanzania Summer Vibes", then
  0:56-1:10 of "Paradise awaits", cross-faded and looping. Upscaled from 720p
  to 1080p with clean-up and sharpening; phones get 720p versions.
  The drone clip belongs to DroneProfs and carries their watermark, which has
  been kept. Before launch, license the clip from DroneProfs for a clean file,
  or replace it with the resort's own drone footage. Note the drone footage
  shows other beaches and hotels, not Ocean Paradise.

Booking
  Every Book / Reserve / Check availability button opens the resort's
  reservation page (oceanparadiseresort.securedreservations.com) with the
  visitor's dates, adults, children and children's ages. Without a search,
  it defaults to check-in in 14 days, 4 nights, 2 adults.

Photos
  Each photo uses the largest original on the resort's image server: 1024 px
  for most, and 4000-6000 px camera originals for the Seafront rooms and the
  conference room. Those large files are heavy; resize them to about 2400 px
  before launch. For sharper photos everywhere, ask the resort for its
  original high-resolution photography.

Media quality (Dec 2026 update)
  Hero videos and the 14 most prominent photos were AI-upscaled
  (Real-ESRGAN) and stored locally in assets/video and assets/img/hq.
  Other photos still load the largest original from the resort's server.
  Upscaling sharpens edges but cannot recover detail the source lacks:
  original high-resolution photography and footage will still look better.
