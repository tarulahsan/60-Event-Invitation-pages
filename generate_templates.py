#!/usr/bin/env python3
import os
import textwrap
from datetime import datetime, timedelta

ROOT = "/workspace/event-templates"


def ensure_dirs():
    os.makedirs(ROOT, exist_ok=True)


niches = [
    {"slug": "ai-summit", "title": "AI Innovation Summit", "emoji": "🤖", "tag": "AI"},
    {"slug": "startup-pitch", "title": "Startup Pitch Night", "emoji": "🚀", "tag": "SP"},
    {"slug": "product-launch", "title": "Product Launch Gala", "emoji": "✨", "tag": "PL"},
    {"slug": "tech-meetup", "title": "Tech Community Meetup", "emoji": "🛠️", "tag": "TM"},
    {"slug": "music-festival", "title": "Indie Music Festival", "emoji": "🎵", "tag": "MF"},
    {"slug": "art-exhibition", "title": "Contemporary Art Exhibition", "emoji": "🎨", "tag": "AE"},
    {"slug": "fashion-show", "title": "Avant-Garde Fashion Show", "emoji": "👗", "tag": "FS"},
    {"slug": "fitness-bootcamp", "title": "Outdoor Fitness Bootcamp", "emoji": "💪", "tag": "FB"},
    {"slug": "food-tasting", "title": "Gourmet Food Tasting", "emoji": "🍽️", "tag": "FT"},
    {"slug": "wine-tasting", "title": "Artisanal Wine Tasting", "emoji": "🍷", "tag": "WT"},
    {"slug": "coffee-meet", "title": "Specialty Coffee Meetup", "emoji": "☕", "tag": "CM"},
    {"slug": "book-club", "title": "Literary Book Club", "emoji": "📚", "tag": "BC"},
    {"slug": "photo-walk", "title": "Urban Photography Walk", "emoji": "📸", "tag": "PW"},
    {"slug": "film-screening", "title": "Indie Film Screening", "emoji": "🎬", "tag": "FS"},
    {"slug": "theatre-premiere", "title": "Theatre Premiere Night", "emoji": "🎭", "tag": "TP"},
    {"slug": "charity-gala", "title": "Charity Gala & Auction", "emoji": "💝", "tag": "CG"},
    {"slug": "fundraising-dinner", "title": "Fundraising Dinner", "emoji": "🍽️", "tag": "FD"},
    {"slug": "volunteer-day", "title": "Community Volunteer Day", "emoji": "🤝", "tag": "VD"},
    {"slug": "edu-workshop", "title": "Education Skills Workshop", "emoji": "🧠", "tag": "EW"},
    {"slug": "coding-bootcamp", "title": "Coding Bootcamp Day", "emoji": "💻", "tag": "CB"},
    {"slug": "ux-workshop", "title": "UI/UX Design Workshop", "emoji": "🖌️", "tag": "UX"},
    {"slug": "marketing-summit", "title": "Digital Marketing Summit", "emoji": "📈", "tag": "MS"},
    {"slug": "seo-masterclass", "title": "SEO Masterclass", "emoji": "🔎", "tag": "SEO"},
    {"slug": "ad-consult", "title": "Ad Strategy Consultation", "emoji": "📣", "tag": "AD"},
    {"slug": "realestate-open", "title": "Real Estate Open House", "emoji": "🏡", "tag": "RE"},
    {"slug": "architecture-expo", "title": "Architecture & Design Expo", "emoji": "🏛️", "tag": "AR"},
    {"slug": "interior-showcase", "title": "Interior Design Showcase", "emoji": "🛋️", "tag": "ID"},
    {"slug": "gardening-workshop", "title": "Urban Gardening Workshop", "emoji": "🌿", "tag": "GW"},
    {"slug": "pet-adoption", "title": "Pet Adoption Day", "emoji": "🐾", "tag": "PA"},
    {"slug": "car-show", "title": "Classic Car Show", "emoji": "🚗", "tag": "CS"},
    {"slug": "motorcycle-rally", "title": "Motorcycle Rally", "emoji": "🏍️", "tag": "MR"},
    {"slug": "esports-tournament", "title": "eSports Tournament", "emoji": "🎮", "tag": "ES"},
    {"slug": "boardgame-night", "title": "Board Game Night", "emoji": "🎲", "tag": "BG"},
    {"slug": "chess-tourney", "title": "Chess Tournament", "emoji": "♟️", "tag": "CH"},
    {"slug": "science-fair", "title": "Community Science Fair", "emoji": "🔬", "tag": "SF"},
    {"slug": "astronomy-night", "title": "Astronomy Star Party", "emoji": "🌌", "tag": "AS"},
    {"slug": "space-con", "title": "NewSpace Conference", "emoji": "🚀", "tag": "SC"},
    {"slug": "climate-rally", "title": "Climate Action Rally", "emoji": "🌍", "tag": "CR"},
    {"slug": "sustainability", "title": "Sustainability Summit", "emoji": "♻️", "tag": "SS"},
    {"slug": "health-conf", "title": "Global Health Conference", "emoji": "🩺", "tag": "HC"},
    {"slug": "mental-health", "title": "Mental Health Seminar", "emoji": "🧘", "tag": "MH"},
    {"slug": "yoga-retreat", "title": "Yoga & Wellness Retreat", "emoji": "🧘", "tag": "YR"},
    {"slug": "meditation", "title": "Guided Meditation Session", "emoji": "🕊️", "tag": "MD"},
    {"slug": "crypto-meet", "title": "Crypto & Web3 Meetup", "emoji": "🪙", "tag": "CW"},
    {"slug": "fintech-forum", "title": "Fintech Leaders Forum", "emoji": "🏦", "tag": "FF"},
    {"slug": "vc-summit", "title": "Venture Capital Summit", "emoji": "💼", "tag": "VC"},
    {"slug": "angel-dinner", "title": "Angel Investor Dinner", "emoji": "🍷", "tag": "AI"},
    {"slug": "networking-night", "title": "Pro Networking Night", "emoji": "🤝", "tag": "NN"},
    {"slug": "hackathon", "title": "48h Hackathon", "emoji": "⌨️", "tag": "H4"},
    {"slug": "robotics-expo", "title": "Robotics & Automation Expo", "emoji": "🤖", "tag": "RB"},
    {"slug": "drone-racing", "title": "Drone Racing League", "emoji": "🛸", "tag": "DR"},
    {"slug": "3dprint-expo", "title": "3D Printing Expo", "emoji": "🧩", "tag": "3D"},
    {"slug": "ar-vr-con", "title": "AR/VR Immersion Con", "emoji": "🕶️", "tag": "XR"},
    {"slug": "data-science", "title": "Data Science Day", "emoji": "📊", "tag": "DS"},
    {"slug": "cybersec-workshop", "title": "Cybersecurity Workshop", "emoji": "🛡️", "tag": "CY"},
    {"slug": "devops-day", "title": "DevOps Day", "emoji": "⚙️", "tag": "DO"},
    {"slug": "cloud-summit", "title": "Cloud Computing Summit", "emoji": "☁️", "tag": "CC"},
    {"slug": "travel-expo", "title": "Global Travel Expo", "emoji": "✈️", "tag": "TR"},
    {"slug": "wedding-invite", "title": "Wedding Invitation", "emoji": "💍", "tag": "W"},
    {"slug": "birthday-bash", "title": "Birthday Bash", "emoji": "🎉", "tag": "B"},
    {"slug": "baby-shower", "title": "Baby Shower", "emoji": "🍼", "tag": "BS"},
]


palettes = [
    ("#8A2BE2", "#00E5FF", "#111217"),
    ("#FF6B6B", "#FFD93D", "#121212"),
    ("#6A00F4", "#FF4D6D", "#0F1226"),
    ("#00C2FF", "#7CFFCB", "#0D1B2A"),
    ("#FF7A18", "#AF002D", "#0C0C0C"),
    ("#22C1C3", "#FDBB2D", "#0A0A0A"),
    ("#12C2E9", "#C471ED", "#0B132B"),
    ("#F7971E", "#FFD200", "#101010"),
    ("#00DBDE", "#FC00FF", "#09101A"),
    ("#A1FFCE", "#FAFFD1", "#0E0E0E"),
]


fonts = [
    ("Poppins:wght@400;600;800", "Poppins"),
    ("Inter:wght@400;600;800", "Inter"),
    ("Manrope:wght@400;600;800", "Manrope"),
    ("Space+Grotesk:wght@400;600;800", "Space Grotesk"),
    ("Nunito:wght@400;700;900", "Nunito"),
    ("Montserrat:wght@400;700;900", "Montserrat"),
    ("Rubik:wght@400;700;900", "Rubik"),
    ("Figtree:wght@400;700;900", "Figtree"),
    ("Plus+Jakarta+Sans:wght@400;700;800", "Plus Jakarta Sans"),
    ("Sora:wght@400;600;800", "Sora"),
]


icons_cdn = "https://cdn.jsdelivr.net/npm/remixicon@3.5.0/fonts/remixicon.css"


def html_template(title, niche, colors, font, variant, event_date_iso):
    gfont, gfont_name = font
    c1, c2, c_bg = colors
    # Build body class and inline CSS vars
    body_class = f"variant-{variant}"
    css_vars = f"--c1:{c1};--c2:{c2};--bg:{c_bg};--txt:#EAF2FF;--muted:#B8C1D9;--card:rgba(255,255,255,0.06);--cardStroke:rgba(255,255,255,0.12)"

    # Simple inline SVG logo using gradient
    logo_svg = f'''<svg class="logo" width="42" height="42" viewBox="0 0 64 64" xmlns="http://www.w3.org/2000/svg" aria-label="{niche['title']} logo">
      <defs>
        <linearGradient id="g" x1="0" y1="0" x2="1" y2="1">
          <stop offset="0%" stop-color="{c1}"/>
          <stop offset="100%" stop-color="{c2}"/>
        </linearGradient>
        <filter id="s" x="-20%" y="-20%" width="140%" height="140%">
          <feDropShadow dx="0" dy="4" stdDeviation="4" flood-color="{c2}" flood-opacity="0.4"/>
        </filter>
      </defs>
      <rect x="4" y="4" rx="14" ry="14" width="56" height="56" fill="url(#g)" filter="url(#s)"/>
      <text x="32" y="39" text-anchor="middle" font-size="22" font-weight="800" font-family="{gfont_name}" fill="#0b0f1a">{niche['tag']}</text>
    </svg>'''

    html = f"""<!DOCTYPE html>
<html lang=\"en\">
<head>
  <meta charset=\"UTF-8\" />
  <meta name=\"viewport\" content=\"width=device-width, initial-scale=1\" />
  <meta name=\"theme-color\" content=\"{c1}\" />
  <title>{title}</title>
  <link rel=\"icon\" type=\"image/svg+xml\" href=\"favicon.svg\" />
  <link rel=\"preconnect\" href=\"https://fonts.googleapis.com\">
  <link rel=\"preconnect\" href=\"https://fonts.gstatic.com\" crossorigin>
  <link href=\"https://fonts.googleapis.com/css2?family={gfont}&display=swap\" rel=\"stylesheet\">
  <link rel=\"stylesheet\" href=\"{icons_cdn}\" />
  <link rel=\"stylesheet\" href=\"styles.css\" />
  <meta name=\"description\" content=\"{niche['title']} invitation page\" />
</head>
<body class=\"{body_class}\" style=\"{css_vars}\" data-event-date=\"{event_date_iso}\">
  <div class=\"bg\" aria-hidden=\"true\"></div>
  <header class=\"site-header\">
    <div class=\"brand\">{logo_svg}<span class=\"brand-name\">{niche['title']}</span></div>
    <nav class=\"actions\">
      <a class=\"btn ghost\" href=\"#details\"><i class=\"ri-information-line\"></i><span>Details</span></a>
      <button class=\"btn glow\" id=\"rsvpBtn\"><i class=\"ri-ticket-2-line\"></i><span>RSVP</span></button>
    </nav>
  </header>

  <main class=\"container\">
    <section class=\"hero\">
      <div class=\"kicker\">{niche['emoji']} You're Invited</div>
      <h1 class=\"title\">{niche['title']}</h1>
      <p class=\"subtitle\">A modern, elegant gathering you won't forget. Join us for an unforgettable experience.</p>
      <div class=\"meta\">
        <div class=\"pill\"><i class=\"ri-calendar-event-line\"></i><span class=\"date-label\">Date</span> <strong id=\"dateText\"></strong></div>
        <div class=\"pill\"><i class=\"ri-time-line\"></i><span class=\"time-label\">Starts</span> <strong id=\"timeText\"></strong></div>
      </div>
      <div class=\"cta\">
        <a id=\"addToCal\" class=\"btn primary\" target=\"_blank\" rel=\"noopener\"><i class=\"ri-calendar-2-line\"></i><span>Add to Calendar</span></a>
        <a href=\"#join\" class=\"btn secondary\"><i class=\"ri-live-line\"></i><span>Join Online</span></a>
      </div>
    </section>

    <section class=\"countdown\" aria-label=\"Countdown timer\">
      <div class=\"timebox\"><span id=\"days\">00</span><label>Days</label></div>
      <div class=\"timebox\"><span id=\"hours\">00</span><label>Hours</label></div>
      <div class=\"timebox\"><span id=\"minutes\">00</span><label>Minutes</label></div>
      <div class=\"timebox\"><span id=\"seconds\">00</span><label>Seconds</label></div>
    </section>

    <section id=\"details\" class=\"details\">
      <article class=\"card\">
        <h2><i class=\"ri-map-pin-line\"></i> Venue</h2>
        <p><strong>Neon Hall</strong><br/> 88 Aurora Ave, Skyline City, SC 10088</p>
        <p class=\"inline\"><a class=\"link\" href=\"https://www.google.com/maps/search/?api=1&query=88+Aurora+Ave+Skyline+City\" target=\"_blank\" rel=\"noopener\"><i class=\"ri-external-link-line\"></i> Open in Maps</a></p>
      </article>
      <article id=\"join\" class=\"card\">
        <h2><i class=\"ri-live-line\"></i> Online</h2>
        <p>Join via <strong>Zoom</strong>. Link will open 10 minutes before the event.</p>
        <p class=\"inline\"><a id=\"joinLink\" class=\"btn ghost\" href=\"https://zoom.us/j/123456789\" target=\"_blank\" rel=\"noopener\"><i class=\"ri-video-chat-line\"></i><span>Join Meeting</span></a></p>
      </article>
      <article class=\"card\">
        <h2><i class=\"ri-information-line\"></i> About</h2>
        <p id=\"aboutText\">Explore insights, connect with leaders, and experience cutting-edge demos tailored for {niche['title'].lower()}.</p>
        <ul class=\"bullets\">
          <li><i class=\"ri-sparkling-2-line\"></i> Curated sessions and live Q&A</li>
          <li><i class=\"ri-team-line\"></i> Premium networking lounge</li>
          <li><i class=\"ri-customer-service-2-line\"></i> Dedicated support desk</li>
        </ul>
      </article>
    </section>

    <section class=\"agenda\">
      <h2><i class=\"ri-timeline-view\"></i> Agenda</h2>
      <ol class=\"timeline\">
        <li><span>00:00</span> Doors open & registration</li>
        <li><span>00:30</span> Keynote & welcome</li>
        <li><span>01:15</span> Breakout sessions</li>
        <li><span>02:45</span> Networking & lounge</li>
        <li><span>03:30</span> Closing remarks</li>
      </ol>
    </section>
  </main>

  <footer class=\"site-footer\">
    <div class=\"share\">
      <a class=\"icon\" id=\"shareBtn\" title=\"Share\"><i class=\"ri-share-line\"></i></a>
      <a class=\"icon\" href=\"#\" title=\"Twitter\"><i class=\"ri-twitter-x-line\"></i></a>
      <a class=\"icon\" href=\"#\" title=\"Instagram\"><i class=\"ri-instagram-line\"></i></a>
      <a class=\"icon\" href=\"#\" title=\"LinkedIn\"><i class=\"ri-linkedin-line\"></i></a>
    </div>
    <small>© <span id=\"year\"></span> {niche['title']}. All rights reserved.</small>
  </footer>

  <script defer src=\"script.js\"></script>
</body>
</html>"""
    return html


def css_template(font_family):
    css = """
    :root {
      --radius: 18px;
      --radiusSmall: 12px;
      --shadow: 0 10px 30px -10px rgba(0,0,0,.5), inset 0 1px 0 0 rgba(255,255,255,.06);
    }
    * { box-sizing: border-box; }
    html, body { height: 100%; }
    body {
      margin: 0;
      font-family: '<<FONT>>', system-ui, -apple-system, Segoe UI, Roboto, Helvetica, Arial, 'Apple Color Emoji', 'Segoe UI Emoji';
      color: var(--txt);
      background: var(--bg);
      line-height: 1.5;
      -webkit-font-smoothing: antialiased;
      -moz-osx-font-smoothing: grayscale;
      overflow-x: hidden;
    }
    .bg {
      position: fixed;
      inset: 0;
      background: radial-gradient(1200px 800px at 10% -10%, color-mix(in srgb, var(--c1) 45%, transparent) 0%, transparent 60%),
                  radial-gradient(900px 700px at 100% 0%, color-mix(in srgb, var(--c2) 35%, transparent) 0%, transparent 60%),
                  radial-gradient(1000px 600px at 50% 120%, color-mix(in srgb, var(--c1) 25%, transparent) 0%, transparent 60%),
                  linear-gradient(180deg, #0a0f1f, var(--bg));
      filter: saturate(120%);
      z-index: -1;
    }
    .variant-2 .bg {
      background: conic-gradient(from 180deg at 50% 50%, color-mix(in srgb, var(--c1) 40%, transparent), color-mix(in srgb, var(--c2) 30%, transparent), transparent) fixed,
                  radial-gradient(800px 500px at 10% 10%, color-mix(in srgb, var(--c1) 40%, transparent) 0%, transparent 60%),
                  linear-gradient(160deg, #0a0f1f, var(--bg));
      animation: swirl 20s linear infinite;
    }
    .variant-3 .bg {
      background: repeating-conic-gradient(from 0deg, color-mix(in srgb, var(--c1) 8%, transparent) 0 12deg, transparent 12deg 24deg),
                  radial-gradient(1000px 600px at 80% -10%, color-mix(in srgb, var(--c2) 30%, transparent) 0%, transparent 60%),
                  linear-gradient(180deg, #0a0f1f, var(--bg));
      mask: radial-gradient(100% 60% at 50% 50%, #000 60%, transparent 100%);
    }
    .variant-4 .bg {
      background: linear-gradient(120deg, color-mix(in srgb, var(--c1) 45%, transparent), color-mix(in srgb, var(--c2) 45%, transparent)), var(--bg);
      filter: blur(60px) saturate(130%);
      opacity: .5;
    }
    .variant-5 .bg {
      background: radial-gradient(800px 400px at 0% 100%, color-mix(in srgb, var(--c2) 25%, transparent), transparent 60%),
                  radial-gradient(600px 600px at 100% 0%, color-mix(in srgb, var(--c1) 25%, transparent), transparent 60%),
                  linear-gradient(180deg, #0c0f1a, var(--bg));
      animation: float 26s ease-in-out infinite;
    }
    .variant-6 .bg { background: radial-gradient(1200px 500px at 50% -10%, color-mix(in srgb, var(--c1) 28%, transparent), transparent 60%), var(--bg); }
    .variant-7 .bg { background: conic-gradient(from 45deg, color-mix(in srgb, var(--c1) 22%, transparent), transparent, color-mix(in srgb, var(--c2) 22%, transparent)), var(--bg); }
    .variant-8 .bg { background: radial-gradient(1000px 1000px at 110% 10%, color-mix(in srgb, var(--c2) 30%, transparent), transparent), radial-gradient(700px 600px at -10% 80%, color-mix(in srgb, var(--c1) 25%, transparent), transparent), var(--bg); }
    .variant-9 .bg { background: repeating-linear-gradient(135deg, color-mix(in srgb, var(--c1) 10%, transparent) 0 30px, transparent 30px 60px), var(--bg); opacity: .6; }
    .variant-10 .bg { background: radial-gradient(1400px 800px at 50% 200%, color-mix(in srgb, var(--c1) 30%, transparent), transparent), var(--bg); }

    @keyframes swirl { to { transform: rotate(1turn); } }
    @keyframes float { 0% { transform: translateY(0px); } 50% { transform: translateY(20px); } 100% { transform: translateY(0px); } }

    .site-header {
      max-width: 1100px;
      margin: 24px auto 0;
      padding: 12px 20px;
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      background: color-mix(in srgb, var(--card) 100%, transparent);
      border: 1px solid var(--cardStroke);
      border-radius: var(--radius);
      backdrop-filter: blur(10px);
      box-shadow: var(--shadow);
    }
    .brand { display: flex; align-items: center; gap: 12px; font-weight: 800; letter-spacing: .2px; }
    .brand-name { font-size: 16px; color: var(--txt); }
    .logo { flex: 0 0 auto; display: block; }
    .actions { display: flex; align-items: center; gap: 8px; }

    .container { max-width: 1100px; margin: 0 auto; padding: 40px 20px 80px; }
    .hero { text-align: center; margin-top: 20px; }
    .kicker { display: inline-flex; align-items: center; gap: 8px; padding: 6px 12px; border: 1px solid var(--cardStroke); border-radius: 999px; background: color-mix(in srgb, var(--card) 100%, transparent); color: var(--muted); font-weight: 600; }
    .title { font-size: clamp(28px, 6vw, 52px); margin: 14px 0 8px; line-height: 1.1; }
    .subtitle { color: var(--muted); max-width: 800px; margin: 0 auto; }
    .meta { display: flex; flex-wrap: wrap; align-items: center; justify-content: center; gap: 10px; margin: 18px 0 8px; }
    .pill { display: inline-flex; gap: 8px; align-items: center; padding: 8px 12px; border-radius: 999px; background: #0b1120; border: 1px solid var(--cardStroke); color: var(--muted); }
    .pill strong { color: var(--txt); }
    .cta { display: flex; gap: 10px; align-items: center; justify-content: center; margin-top: 16px; flex-wrap: wrap; }

    .btn {
      display: inline-flex; align-items: center; gap: 10px; padding: 12px 16px;
      border-radius: 14px; border: 1px solid var(--cardStroke); color: var(--txt);
      background: color-mix(in srgb, var(--card) 100%, transparent);
      text-decoration: none; font-weight: 700; letter-spacing: .2px;
      transition: all .2s ease; cursor: pointer;
    }
    .btn:hover { transform: translateY(-2px); box-shadow: 0 12px 30px -14px color-mix(in srgb, var(--c1) 40%, transparent); }
    .btn.primary { background: linear-gradient(135deg, var(--c1), var(--c2)); color: #0a0f1a; border: none; }
    .btn.secondary { background: linear-gradient(135deg, color-mix(in srgb, var(--c1) 24%, #000), color-mix(in srgb, var(--c2) 24%, #000)); border: 1px solid var(--cardStroke); }
    .btn.ghost { background: transparent; }
    .btn.glow { box-shadow: 0 0 0 0 rgba(255,255,255,0); }
    .btn.glow:hover { box-shadow: 0 0 0 6px color-mix(in srgb, var(--c1) 20%, transparent); }
    button.btn:disabled { opacity: .7; cursor: not-allowed; }

    .countdown { display: grid; grid-template-columns: repeat(4, minmax(0, 1fr)); gap: 14px; margin: 36px auto; max-width: 900px; }
    .timebox {
      display: grid; place-items: center; gap: 6px; padding: 20px 10px; border-radius: var(--radius);
      background: color-mix(in srgb, var(--card) 100%, transparent);
      border: 1px solid var(--cardStroke); box-shadow: var(--shadow);
    }
    .timebox span { font-size: clamp(28px, 6vw, 48px); font-weight: 800; background: linear-gradient(180deg, #fff, #c9d6ff); -webkit-background-clip: text; background-clip: text; color: transparent; }
    .timebox label { color: var(--muted); font-weight: 700; text-transform: uppercase; letter-spacing: 1px; font-size: 12px; }

    .details { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 14px; margin: 40px 0; }
    .card { padding: 18px; border-radius: var(--radius); background: color-mix(in srgb, var(--card) 100%, transparent); border: 1px solid var(--cardStroke); box-shadow: var(--shadow); }
    .card h2 { display: flex; align-items: center; gap: 10px; margin: 0 0 8px; font-size: 18px; }
    .card p { margin: 0 0 8px; color: var(--muted); }
    .card .inline { display: flex; gap: 10px; align-items: center; }
    .link { color: var(--txt); text-decoration: none; border-bottom: 1px dashed var(--cardStroke); }
    .bullets { list-style: none; padding: 0; margin: 8px 0 0; display: grid; gap: 6px; }
    .bullets li { display: flex; gap: 10px; align-items: center; color: var(--muted); }

    .agenda { margin-top: 10px; }
    .agenda h2 { display: flex; align-items: center; gap: 10px; font-size: 18px; }
    .timeline { list-style: none; padding: 0; margin: 10px 0 0; display: grid; gap: 12px; }
    .timeline li { background: color-mix(in srgb, var(--card) 100%, transparent); padding: 14px; border-radius: var(--radiusSmall); border: 1px solid var(--cardStroke); display: grid; grid-template-columns: 80px 1fr; gap: 10px; align-items: center; }
    .timeline li span { display: inline-flex; justify-content: center; align-items: center; height: 28px; border-radius: 999px; background: linear-gradient(135deg, var(--c1), var(--c2)); color: #0a0f1a; font-weight: 800; }

    .site-footer { max-width: 1100px; margin: 20px auto 40px; display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 12px 20px; background: color-mix(in srgb, var(--card) 100%, transparent); border: 1px solid var(--cardStroke); border-radius: var(--radius); box-shadow: var(--shadow); }
    .share { display: flex; gap: 10px; }
    .icon { display: inline-flex; width: 36px; height: 36px; border-radius: 10px; align-items: center; justify-content: center; background: #0b1120; border: 1px solid var(--cardStroke); color: var(--txt); text-decoration: none; }
    .icon:hover { transform: translateY(-2px); box-shadow: 0 12px 30px -14px color-mix(in srgb, var(--c2) 40%, transparent); }

    @media (max-width: 900px) {
      .details { grid-template-columns: 1fr; }
      .countdown { grid-template-columns: repeat(2, 1fr); }
      .timeline li { grid-template-columns: 70px 1fr; }
      .site-footer { flex-direction: column; gap: 14px; text-align: center; }
    }
    """
    return textwrap.dedent(css).replace("<<FONT>>", font_family)


def js_template():
    return textwrap.dedent(
        """
        (function(){
          const root = document.body;
          const dateIso = root.getAttribute('data-event-date');
          const eventDate = new Date(dateIso);
          const daysEl = document.getElementById('days');
          const hoursEl = document.getElementById('hours');
          const minutesEl = document.getElementById('minutes');
          const secondsEl = document.getElementById('seconds');
          const yearEl = document.getElementById('year');
          const dateText = document.getElementById('dateText');
          const timeText = document.getElementById('timeText');
          const addToCal = document.getElementById('addToCal');
          const rsvpBtn = document.getElementById('rsvpBtn');
          const joinLink = document.getElementById('joinLink');
          const shareBtn = document.getElementById('shareBtn');

          function pad(n){ return n.toString().padStart(2,'0'); }
          function fmt(dt){
            return dt.toLocaleDateString(undefined, { weekday: 'short', year: 'numeric', month: 'short', day: 'numeric' });
          }
          function fmtTime(dt){
            return dt.toLocaleTimeString(undefined, { hour: '2-digit', minute: '2-digit' });
          }

          function updateAddToCalendar(){
            try {
              const start = eventDate.toISOString().replace(/[-:]|\.\d{3}/g, '');
              const end = new Date(eventDate.getTime() + 2*60*60*1000).toISOString().replace(/[-:]|\.\d{3}/g, '');
              const title = document.title;
              const details = document.getElementById('aboutText')?.textContent || 'Event';
              const location = 'Neon Hall, 88 Aurora Ave, Skyline City';
              const href = `https://www.google.com/calendar/render?action=TEMPLATE&text=${encodeURIComponent(title)}&dates=${start}/${end}&details=${encodeURIComponent(details)}&location=${encodeURIComponent(location)}`;
              addToCal.setAttribute('href', href);
            } catch(e) {}
          }

          function tick(){
            const now = new Date();
            let diff = Math.max(0, eventDate.getTime() - now.getTime());
            const d = Math.floor(diff / (1000*60*60*24)); diff -= d*24*60*60*1000;
            const h = Math.floor(diff / (1000*60*60)); diff -= h*60*60*1000;
            const m = Math.floor(diff / (1000*60)); diff -= m*60*1000;
            const s = Math.floor(diff / 1000);
            daysEl.textContent = pad(d);
            hoursEl.textContent = pad(h);
            minutesEl.textContent = pad(m);
            secondsEl.textContent = pad(s);
          }

          function init(){
            yearEl && (yearEl.textContent = new Date().getFullYear());
            dateText && (dateText.textContent = fmt(eventDate));
            timeText && (timeText.textContent = fmtTime(eventDate));
            updateAddToCalendar();
            tick();
            setInterval(tick, 1000);
          }

          // Public helpers for tutorial
          window.resetCountdown = function(newDateIso){
            if(!newDateIso) return;
            const nd = new Date(newDateIso);
            if(isNaN(nd)) return;
            root.setAttribute('data-event-date', newDateIso);
            dateText && (dateText.textContent = fmt(nd));
            timeText && (timeText.textContent = fmtTime(nd));
            updateAddToCalendar();
          }

          window.updateTheme = function(vars){
            if(!vars) return;
            Object.entries(vars).forEach(([k,v]) => document.body.style.setProperty(k, v));
          }

          rsvpBtn && rsvpBtn.addEventListener('click', () => {
            const name = prompt('Enter your name to RSVP:');
            if(name){
              const span = rsvpBtn.querySelector('span');
              const icon = rsvpBtn.querySelector('i');
              if(span) span.textContent = "RSVP'd";
              if(icon) icon.className = 'ri-checkbox-circle-line';
              rsvpBtn.disabled = true;
              alert(`Thanks, ${name}! See you there.`);
            }
          });

          shareBtn && shareBtn.addEventListener('click', async () => {
            const shareData = { title: document.title, text: 'Join me at this event!', url: location.href };
            if(navigator.share) { try { await navigator.share(shareData); } catch(e){} }
            else { navigator.clipboard && navigator.clipboard.writeText(location.href); alert('Link copied!'); }
          });

          init();
        })();
        """
    )


def favicon_svg(c1, c2):
    return f"""<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'>
  <defs>
    <linearGradient id='g' x1='0' y1='0' x2='1' y2='1'>
      <stop offset='0%' stop-color='{c1}'/>
      <stop offset='100%' stop-color='{c2}'/>
    </linearGradient>
  </defs>
  <rect x='4' y='4' width='56' height='56' rx='14' ry='14' fill='url(#g)'/>
  <path d='M18 33c0-7 6-13 13-13s13 6 13 13-6 13-13 13-13-6-13-13z' fill='rgba(0,0,0,.22)'/>
  <circle cx='32' cy='32' r='9' fill='#0b0f1a'/>
</svg>"""


def write_file(path, content):
    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)


def build_root_index(items):
    card_items = []
    for i, item in enumerate(items, start=1):
        href = f"./{item['slug']}/index.html"
        c1, c2, _ = palettes[i % len(palettes)]
        gradient = f"background: linear-gradient(135deg, {c1}, {c2});"
        card_items.append(
            f"""
        <a class=\"card\" href=\"{href}\" style=\"{gradient}\">
          <span class=\"num\">{i:02d}</span>
          <strong>{item['title']}</strong>
          <span class=\"slug\">{item['slug']}</span>
        </a>
            """
        )

    template = textwrap.dedent(
        """
        <!DOCTYPE html>
        <html lang="en">
        <head>
          <meta charset="UTF-8" />
          <meta name="viewport" content="width=device-width, initial-scale=1" />
          <title>Event Invitations Gallery (60 Templates)</title>
          <link rel="preconnect" href="https://fonts.googleapis.com">
          <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
          <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap" rel="stylesheet">
          <style>
            :root{ --bg:#0b0f1a; --txt:#e8f0ff; --muted:#9bb0cf; }
            *{ box-sizing:border-box } body{ margin:0; font-family:Inter, system-ui; background:var(--bg); color:var(--txt); }
            header{ max-width:1100px; margin:24px auto 0; padding:16px 20px; display:flex; align-items:center; justify-content:space-between; gap:10px; }
            .title{ font-size:18px; font-weight:900; letter-spacing:.3px; }
            .grid{ max-width:1100px; margin:0 auto; padding:20px; display:grid; grid-template-columns: repeat(auto-fill, minmax(240px,1fr)); gap:14px; }
            .card{ display:grid; gap:6px; padding:18px; border-radius:16px; color:#0b0f1a; text-decoration:none; min-height:140px; position:relative; overflow:hidden; box-shadow: 0 10px 30px -10px rgba(0,0,0,.6); }
            .card strong{ font-size:16px; } .card .slug{ opacity:.8; }
            .num{ position:absolute; right:12px; top:8px; font-weight:900; opacity:.2; font-size:40px; }
            .bar{ max-width:1100px; margin:0 auto; padding:0 20px 16px; }
            input[type=search]{ width:100%; padding:12px 14px; border-radius:12px; border:1px solid #1d2336; background:#0f1526; color:var(--txt); }
            footer{ max-width:1100px; margin:20px auto 30px; padding:0 20px; color:var(--muted);} a.btn{ color:#9fd1ff}
          </style>
        </head>
        <body>
          <header>
            <div class="title">Event Invitations Gallery <span style="opacity:.6">(60 Templates)</span></div>
            <a class="btn" href="./tutorial.html">Customization Tutorial</a>
          </header>
          <div class="bar"><input id="search" type="search" placeholder="Search templates by name or slug..."/></div>
          <div id="grid" class="grid">[[CARDS]]</div>
          <footer>Tip: Open multiple templates in new tabs to compare designs.</footer>
          <script>
            const search = document.getElementById('search');
            const cards = Array.from(document.querySelectorAll('.card'));
            search.addEventListener('input', () => {
              const q = search.value.toLowerCase();
              cards.forEach(c => {
                const text = c.textContent.toLowerCase();
                c.style.display = text.includes(q) ? '' : 'none';
              });
            });
          </script>
        </body>
        </html>
        """
    )
    return template.replace("[[CARDS]]", "".join(card_items))


def tutorial_page():
    return """<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="utf-8"/>
  <meta name="viewport" content="width=device-width, initial-scale=1"/>
  <title>Customization Tutorial</title>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;700;900&display=swap" rel="stylesheet">
  <style>
    :root{ --bg:#0b0f1a; --card:#0f1526; --stroke:#1d2336; --txt:#eaf2ff; --muted:#9bb0cf; }
    *{ box-sizing: border-box }
    body{ margin:0; font-family:Inter, system-ui; background:var(--bg); color:var(--txt); }
    .wrap{ max-width:1000px; margin: 24px auto; padding: 0 20px 40px; }
    header{ display:flex; align-items:center; justify-content:space-between; margin-bottom:16px; }
    h1{ font-size:28px; margin:0 0 6px; }
    .card{ background:var(--card); border:1px solid var(--stroke); border-radius:14px; padding:16px; margin:10px 0; }
    code, pre{ background:#0f1a2e; border:1px solid #1d2946; color:#cfe3ff; padding:10px; border-radius:10px; display:block; overflow:auto }
    ul{ margin: 8px 0 0 18px }
    a{ color:#9fd1ff; text-decoration:none }
    .grid{ display:grid; grid-template-columns: repeat(2, 1fr); gap:14px }
    @media(max-width:900px){ .grid{ grid-template-columns: 1fr } }
  </style>
  <meta name="description" content="How to customize the event invitation templates"/>
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%2300dbde'/%3E%3Cstop offset='100%25' stop-color='%23fc00ff'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect x='4' y='4' width='56' height='56' rx='14' ry='14' fill='url(%23g)'/%3E%3C/svg%3E"/>
</head>
<body>
  <div class="wrap">
    <header>
      <h1>Customization Tutorial</h1>
      <a href="./index.html">Back to Gallery</a>
    </header>

    <div class="card">
      <h2>Folder Structure</h2>
      <p>Each template is in its own folder, containing:</p>
      <ul>
        <li><code>index.html</code> — markup and inline SVG logo</li>
        <li><code>styles.css</code> — responsive styling and backgrounds</li>
        <li><code>script.js</code> — countdown, calendar, and interactions</li>
        <li><code>favicon.svg</code> — SVG favicon</li>
      </ul>
    </div>

    <div class="grid">
      <div class="card">
        <h3>Change Event Date/Time</h3>
        <p>Edit the date via the <code>data-event-date</code> attribute on <code>&lt;body&gt;</code> in <code>index.html</code>, or use JS.</p>
        <pre>&lt;body data-event-date="2026-06-12T18:00:00"&gt;</pre>
        <p>Programmatically:</p>
        <pre>resetCountdown('2026-06-12T18:00:00')</pre>
      </div>
      <div class="card">
        <h3>Reset the Counter</h3>
        <p>Call the exposed helper with a new ISO date:</p>
        <pre>resetCountdown('2025-12-31T23:59:59')</pre>
      </div>

      <div class="card">
        <h3>Change Colors / Theme</h3>
        <p>Update CSS variables on <code>&lt;body&gt;</code>:</p>
        <pre>style="--c1:#00dbde; --c2:#fc00ff; --bg:#0b0f1a"</pre>
        <p>Or programmatically:</p>
        <pre>updateTheme({ "--c1": "#ff7a18", "--c2": "#af002d", "--bg": "#0c0c0c" })</pre>
      </div>
      <div class="card">
        <h3>Swap Background Variant</h3>
        <p>Change the <code>variant-X</code> class on <code>&lt;body&gt;</code> to switch animations/patterns. Variants available: 1–10.</p>
        <pre>&lt;body class="variant-4"&gt; ...</pre>
      </div>

      <div class="card">
        <h3>Change the Logo</h3>
        <p>The logo is an inline <code>&lt;svg&gt;</code> in <code>index.html</code>. Replace the letters (center text) or paste your own SVG. To use an image-based logo, swap the SVG with an <code>&lt;img src="logo.svg" alt="..." /&gt;</code> and place the file in the same folder.</p>
      </div>
      <div class="card">
        <h3>Edit Favicon</h3>
        <p>Open <code>favicon.svg</code> and update gradient colors. Or replace the file while keeping the same name.</p>
      </div>

      <div class="card">
        <h3>Text, Titles, and Icons</h3>
        <ul>
          <li>Change the <code>&lt;h1 class="title"&gt;</code> and <code>.subtitle</code> in <code>index.html</code>.</li>
          <li>Replace icons by updating <code>&lt;i class="ri-..."&gt;</code> using Remix Icon names.</li>
          <li>Adjust agenda items in the <code>.timeline</code> list.</li>
        </ul>
      </div>
      <div class="card">
        <h3>Online Join Details</h3>
        <p>Update the platform and the <code>#joinLink</code> URL in <code>index.html</code>.</p>
      </div>
    </div>

    <div class="card">
      <h3>Background Animations</h3>
      <p>Backgrounds are CSS-only (no external libraries). Variants include animated conic gradients, floating radial glows, and geometric patterns. Tune timing by editing <code>@keyframes</code> durations and easing in <code>styles.css</code>.</p>
    </div>

    <div class="card">
      <h3>Troubleshooting</h3>
      <ul>
        <li>If countdown shows <code>NaN</code>, ensure your date is a valid ISO string.</li>
        <li>If fonts do not load, check the Google Fonts link in <code>&lt;head&gt;</code>.</li>
        <li>For darker/lighter themes, adjust <code>--bg</code>, <code>--txt</code>, and <code>--muted</code>.</li>
      </ul>
    </div>

  </div>
</body>
</html>
"""


def main():
    ensure_dirs()
    now = datetime.utcnow()
    items = niches
    total = len(items)
    # Extend to 60 if currently fewer
    if total < 60:
        extra_needed = 60 - total
        for i in range(extra_needed):
            base = niches[i % len(niches)]
            items.append({
                "slug": f"{base['slug']}-{i+1}",
                "title": f"{base['title']} — Edition {i+1}",
                "emoji": base['emoji'],
                "tag": base['tag'][:2]
            })

    for idx, item in enumerate(items[:60]):
        event_dt = now + timedelta(days=10 + idx * 2, hours=18)
        event_iso = event_dt.strftime("%Y-%m-%dT%H:%M:%S")
        colors = palettes[idx % len(palettes)]
        font = fonts[idx % len(fonts)]
        variant = (idx % 10) + 1

        dir_path = os.path.join(ROOT, item['slug'])
        os.makedirs(dir_path, exist_ok=True)

        write_file(os.path.join(dir_path, 'index.html'), html_template(item['title'], item, colors, font, variant, event_iso))
        write_file(os.path.join(dir_path, 'styles.css'), css_template(font[1]))
        write_file(os.path.join(dir_path, 'script.js'), js_template())
        write_file(os.path.join(dir_path, 'favicon.svg'), favicon_svg(colors[0], colors[1]))

    write_file(os.path.join(ROOT, 'index.html'), build_root_index(items[:60]))
    write_file(os.path.join(ROOT, 'tutorial.html'), tutorial_page())

    print(f"Generated {60} templates at {ROOT}")


if __name__ == '__main__':
    main()