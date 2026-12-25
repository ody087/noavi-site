"""Builds the static NOAVI site (English) into this folder."""
UPDATED = "December 24, 2026"
CONTACT = "support@noavi.live"

def page(path, title, desc, body):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://noavi.live/assets/app-icon.png">
<meta name="theme-color" content="#0A0C0A">
<link rel="icon" href="/assets/favicon.png?v=4" type="image/png">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<link rel="stylesheet" href="/assets/site.css?v=5">
</head>
<body>
<header class="nav">
  <a class="brand" href="/" aria-label="NOAVI home"><img class="i" src="/assets/icon.png?v=6" alt=""><img class="w" src="/assets/wordmark.png?v=6" alt="NOAVI"></a>
  <nav class="links"><a href="/#features">Features</a><a href="/rules.html">Community rules</a><a href="/support.html">Support</a></nav>
</header>
{body}
<footer>
  <div class="wrap row">
    <div>© 2026 NOAVI · <a href="mailto:{CONTACT}">{CONTACT}</a></div>
    <div class="links">
      <a href="/privacy.html">Privacy Policy</a>
      <a href="/terms.html">Terms of Service</a>
      <a href="/rules.html">Community Rules</a>
      <a href="/child-safety.html">Child Safety</a>
      <a href="/delete-account.html">Delete account</a>
      <a href="/support.html">Support</a>
    </div>
  </div>
</footer>
</body>
</html>
"""
    open(path, "w").write(html)

ICONS = {
    "live": '<path d="M15 10l5-3v10l-5-3z"/><rect x="3" y="6" width="12" height="12" rx="3"/>',
    "party": '<circle cx="12" cy="8" r="3"/><path d="M6.5 19.5a5.5 5.5 0 0 1 11 0"/><circle cx="5" cy="10" r="2.2"/><circle cx="19" cy="10" r="2.2"/>',
    "pk": '<path d="M13 2L4 14h7l-1 8 9-12h-7z"/>',
    "gift": '<rect x="3" y="8" width="18" height="13" rx="2"/><path d="M12 8v13M3 12h18M12 8c-2-4-6-4-6-1s6 1 6 1zm0 0c2-4 6-4 6-1s-6 1-6 1z"/>',
    "gates": '<path d="M4 21V9a8 8 0 0 1 16 0v12"/><path d="M9 21v-7a3 3 0 0 1 6 0v7M2 21h20"/>',
    "shield": '<path d="M12 3l7.5 3v5.5c0 4.6-3.2 8.2-7.5 9.5-4.3-1.3-7.5-4.9-7.5-9.5V6z"/><path d="M8.5 12l2.4 2.4 4.6-4.8"/>',
}
def card(icon, title, text):
    return f'<div class="card"><div class="ic"><svg viewBox="0 0 24 24">{ICONS[icon]}</svg></div><h3>{title}</h3><p>{text}</p></div>'

APPLE = '<svg width="26" height="26" viewBox="0 0 24 24" fill="#0B0D33"><path d="M16.4 12.6c0-2.4 2-3.6 2.1-3.7-1.2-1.7-3-1.9-3.6-2-1.5-.2-3 .9-3.8.9-.8 0-2-.9-3.3-.9-1.7 0-3.3 1-4.1 2.5-1.8 3.1-.5 7.6 1.3 10.1.8 1.2 1.8 2.6 3.1 2.5 1.2 0 1.7-.8 3.2-.8s1.9.8 3.2.8c1.3 0 2.2-1.2 3-2.4.9-1.4 1.3-2.7 1.3-2.8 0 0-2.4-.9-2.4-4.2zM14 5.3c.7-.8 1.1-1.9 1-3-1 0-2.1.7-2.8 1.5-.6.7-1.2 1.8-1 2.9 1.1.1 2.1-.6 2.8-1.4z"/></svg>'
PLAY = '<svg width="24" height="26" viewBox="0 0 24 26"><path d="M1 1l13 12L1 25z" fill="#85C742"/><path d="M1 1l17 9.5-4 2.5z" fill="#4E9A22"/><path d="M1 25l17-9.5-4-2.5z" fill="#B5EB7A"/><path d="M18 10.5l4.5 2.5-4.5 2.5-4-2.5z" fill="#3F8A17"/></svg>'

# ---------- home ----------
page("index.html", "NOAVI — Go live, connect, and celebrate together",
     "NOAVI is a family-friendly live streaming app: go live, join video and audio parties, PK battles and send gifts.",
f"""
<main>
<div class="hero wrap">
  <img class="logo" src="/assets/icon.png?v=6" alt="">
  <img class="word" src="/assets/wordmark.png?v=6" alt="NOAVI">
  <h1>Go live. Connect. <span>Celebrate together.</span></h1>
  <p class="lead">NOAVI is a clean, family-friendly live streaming community. Go live, join video and audio parties, battle in PKs and support your favorite hosts with gifts.</p>
  <div class="stores">
    <span class="store soon" aria-label="App Store, coming soon">{APPLE}<span><small>Coming soon on the</small><b>App Store</b></span></span>
    <span class="store soon" aria-label="Google Play, coming soon">{PLAY}<span><small>Coming soon on</small><b>Google Play</b></span></span>
  </div>
  <p class="note">Launching soon on iPhone and Android.</p>
</div>

<section id="features"><div class="wrap">
  <h2>Everything you love about live</h2>
  <p class="sub">Built for creators and communities, with safety at the center.</p>
  <div class="grid">
    {card("live", "Go live in seconds", "Start a solo live with beauty tools, choose your audience, and save your best moments as VODs.")}
    {card("party", "Video & audio parties", "Invite up to 9 people on screen, or open an audio room with seats for your whole crew.")}
    {card("pk", "PK battles", "Challenge another host live. Fans tap and send gifts to help you win.")}
    {card("gift", "Gifts & rewards", "Animated gifts, daily missions, VIP perks and rankings that celebrate your community.")}
    {card("gates", "12 Gates & agencies", "Find your community by topic, from faith to business, music, family and more, or start your own agency.")}
    {card("shield", "Safe by design", "18+ only, identity checks for hosts, automatic content checks and simple reporting tools.")}
  </div>
</div></section>

<section><div class="wrap">
  <div class="band">
    <h2>One community, many languages</h2>
    <p class="sub" style="margin:0">Use NOAVI in the language you're most comfortable with.</p>
    <div class="chips">
      <span class="chip">English</span><span class="chip">Kreyòl</span><span class="chip">Français</span><span class="chip">Español</span><span class="chip">Português</span><span class="chip">العربية</span><span class="chip">Bahasa Indonesia</span><span class="chip">Türkçe</span><span class="chip">हिन्दी</span><span class="chip">Русский</span>
    </div>
  </div>
</div></section>
</main>
""")

# ---------- privacy ----------
page("privacy.html", "Privacy Policy — NOAVI", "How NOAVI collects, uses and protects your information.",
f"""
<main class="doc">
<h1>Privacy Policy</h1>
<p class="updated">Last updated: {UPDATED}</p>
<p>This Privacy Policy explains how NOAVI ("NOAVI", "we", "us") collects, uses and shares information when you use the NOAVI mobile app and website (the "Service"). If you have questions, contact us at <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>

<h2>1. Who can use NOAVI</h2>
<p>NOAVI is for people 18 and older. We do not knowingly collect information from anyone under 18. If we learn that an account belongs to someone under 18, we close it and delete its information.</p>

<h2>2. Information we collect</h2>
<ul>
  <li><b>Account information:</b> your email address, username, display name, profile photo, banner, bio, country, language and the topics (Gates) you choose.</li>
  <li><b>Content you create:</b> lives, recordings you choose to save (VODs), posts, photos, videos, comments, chat messages, gifts you send and receive, and reports you make.</li>
  <li><b>Identity verification:</b> to go live, sell or cash out, we ask you to verify that you are a real person aged 18+. Your ID photo and selfie are processed by our verification partner (Didit). We receive the result (approved or not), your age range, and a protected fingerprint of the document used, so the same person or ID can't verify several accounts. We do not store your ID number.</li>
  <li><b>Purchases and payouts:</b> coin purchases are processed by Apple, Google or Stripe. We receive a record of the purchase (amount, date, item), not your full card number. For payouts we keep the information needed to pay you and meet legal obligations.</li>
  <li><b>Usage and device information:</b> app version, device type, operating system, IP address, approximate location from the IP address, crash logs, and how you use features (for example lives watched, follows, likes and minutes on a seat), which powers rankings, rewards and recommendations.</li>
  <li><b>Camera and microphone:</b> used only while you go live, join a party or record content. Live video and audio are sent through our streaming provider to the people in the room.</li>
</ul>

<h2>3. How we use information</h2>
<ul>
  <li>To create and run your account, show your profile and deliver lives, parties, chat and gifts.</li>
  <li>To keep the community safe: identity checks, automatic checks of photos, videos and lives, handling reports, and enforcing our <a href="/rules.html">Community Rules</a>.</li>
  <li>To process purchases, coins, points, rewards and payouts.</li>
  <li>To send sign-in codes and important service messages by email.</li>
  <li>To recommend lives and people, show rankings, and improve and fix the Service.</li>
  <li>To comply with the law and respond to lawful requests.</li>
</ul>

<h2>4. What others can see</h2>
<p>Your profile, lives, posts, public chat messages, gifts and rankings are visible to other users. Private messages are visible to the people in the conversation. Saved VODs appear on your profile until you hide or delete them.</p>

<h2>5. How we share information</h2>
<p>We do not sell your personal information. We share it only with:</p>
<ul>
  <li><b>Service providers</b> who run parts of NOAVI for us: hosting and database (Supabase), live video and recordings (LiveKit), identity verification (Didit), payments (Apple, Google, Stripe), and email delivery (Resend). They may use the information only to provide their services to us.</li>
  <li><b>Agencies</b> you choose to join, which can see your host activity and earnings in that agency.</li>
  <li><b>Authorities</b> when required by law, or to protect the safety of users and the public.</li>
  <li><b>A buyer or successor</b> if NOAVI is involved in a merger, acquisition or sale of assets.</li>
</ul>

<h2>6. How long we keep information</h2>
<p>We keep your information while your account is active. When you delete your account we delete or anonymize your personal information within 30 days, except what we must keep for legal, tax, fraud-prevention or safety reasons (for example payment records and records of serious rule violations).</p>

<h2>7. Your choices and rights</h2>
<ul>
  <li>Edit your profile, hide or delete VODs and posts, and block people at any time in the app.</li>
  <li>Delete your account in the app or by following <a href="/delete-account.html">these steps</a>.</li>
  <li>Depending on where you live, you may have the right to access, correct, delete or get a copy of your information, or to object to some uses. Email <a href="mailto:{CONTACT}">{CONTACT}</a> and we'll respond within 30 days.</li>
</ul>

<h2>8. Security</h2>
<p>We use encryption in transit, access controls and row-level security on our database. No system is 100% secure, so please keep your email account safe and never share your sign-in codes.</p>

<h2>9. International users</h2>
<p>NOAVI is operated from the United States. Your information may be processed in the United States and other countries where our providers operate.</p>

<h2>10. Changes</h2>
<p>We may update this policy. If the changes are important, we'll tell you in the app or by email before they take effect.</p>

<h2>11. Contact</h2>
<p>NOAVI · Port St. Lucie, Florida, USA · <a href="mailto:{CONTACT}">{CONTACT}</a></p>
</main>
""")

# ---------- terms ----------
page("terms.html", "Terms of Service — NOAVI", "The rules for using NOAVI.",
f"""
<main class="doc">
<h1>Terms of Service</h1>
<p class="updated">Last updated: {UPDATED}</p>
<p>These Terms are an agreement between you and NOAVI. By creating an account or using the NOAVI app or website (the "Service"), you agree to them. If you don't agree, please don't use the Service.</p>

<h2>1. Eligibility</h2>
<p>You must be at least 18 years old to use NOAVI. You're responsible for your account and for keeping access to your email secure. One person may have one account; extra accounts may be closed.</p>

<h2>2. Community Rules</h2>
<p>NOAVI is a clean, family-friendly community. You agree to follow our <a href="/rules.html">Community Rules</a>. We may remove content, end a live, limit features, or suspend or close accounts that break the rules or put others at risk.</p>

<h2>3. Your content</h2>
<p>You own the content you create. By posting or streaming on NOAVI you give us a worldwide, non-exclusive, royalty-free license to host, show, distribute and promote that content inside and in connection with the Service. You confirm you have the rights to everything you share, including music and images.</p>

<h2>4. Coins, gifts and points</h2>
<ul>
  <li>Coins are a virtual item bought through the App Store, Google Play or other payment methods we offer. Coins have no cash value, can't be transferred outside the app, and are non-refundable except where required by law or by the store's policy.</li>
  <li>When you send a gift, the coins are spent and the gift can't be returned.</li>
  <li>Hosts earn points from gifts and rewards. Points can be cashed out under the payout rules shown in the app, after identity verification and above the minimum amount. We may hold or cancel points earned through fraud, abuse or rule violations.</li>
  <li>Prices, conversion rates and rewards may change. We'll show current values in the app.</li>
</ul>

<h2>5. Agencies</h2>
<p>Agencies are independent groups that hosts may join. NOAVI reviews new agencies but isn't responsible for agreements between a host and an agency, outside of the bonuses NOAVI itself pays.</p>

<h2>6. Prohibited use</h2>
<p>Don't use NOAVI to break the law, scam or harass people, collect others' data, spam, interfere with the Service, reverse-engineer the app, or create accounts by automated means.</p>

<h2>7. Termination</h2>
<p>You can delete your account at any time (see <a href="/delete-account.html">Delete account</a>). We may suspend or end your access if you break these Terms. Unused coins are lost when an account is deleted or closed for rule violations, except where the law says otherwise.</p>

<h2>8. Disclaimers</h2>
<p>The Service is provided "as is." We work to keep NOAVI running and safe, but we don't guarantee it will be uninterrupted or error-free, and we aren't responsible for content created by users.</p>

<h2>9. Limitation of liability</h2>
<p>To the fullest extent allowed by law, NOAVI won't be liable for indirect, incidental or consequential damages, and our total liability for any claim is limited to the amount you paid us in the 12 months before the claim.</p>

<h2>10. Governing law</h2>
<p>These Terms are governed by the laws of the State of Florida, USA, without regard to conflict-of-law rules, unless the law where you live requires otherwise.</p>

<h2>11. Changes</h2>
<p>We may update these Terms. If the changes are important we'll notify you in the app. Continuing to use NOAVI after changes take effect means you accept them.</p>

<h2>12. Contact</h2>
<p><a href="mailto:{CONTACT}">{CONTACT}</a></p>
</main>
""")

# ---------- rules ----------
page("rules.html", "Community Rules — NOAVI", "NOAVI is a clean, family-friendly community. These rules keep it that way.",
f"""
<main class="doc">
<h1>Community Rules</h1>
<p class="updated">NOAVI is a clean, family-friendly place. Everyone is welcome; these rules keep it that way.</p>
<div class="box"><ul>
  <li>No nudity or partial nudity, no underwear-only or see-through clothing, no sexual poses or content.</li>
  <li>No insults, cursing, hate, threats or harassment — in video, voice or chat.</li>
  <li>No one under 18 may use the app or appear on camera.</li>
  <li>No violence, weapons, drugs, gangs or dangerous acts.</li>
  <li>No scams: never ask for money outside the app, no links or phone numbers in chat.</li>
  <li>One person, one account. Don't impersonate anyone.</li>
  <li>Lives and posts are checked automatically. Breaking the rules can end your live, suspend or ban your account.</li>
</ul></div>
<p>See something wrong? Tap <b>Report</b> on the live, profile or message, or email <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</main>
""")

# ---------- child safety ----------
page("child-safety.html", "Child Safety Standards — NOAVI", "NOAVI's standards against child sexual abuse and exploitation (CSAE).",
f"""
<main class="doc">
<h1>Child Safety Standards</h1>
<p class="updated">Last updated: {UPDATED}</p>
<p>NOAVI has zero tolerance for child sexual abuse and exploitation (CSAE), including child sexual abuse material (CSAM), grooming, sextortion, and any sexual content involving a minor. These standards apply to every live, voice room, message, post, profile and gift on NOAVI.</p>

<h2>Who can use NOAVI</h2>
<ul>
  <li>NOAVI is for adults only. You must be 18 or older to create an account or appear on camera.</li>
  <li>Hosts must pass an identity check before they can cash out earnings.</li>
  <li>Accounts that appear to belong to a minor are suspended until the age is confirmed.</li>
</ul>

<h2>What is never allowed</h2>
<ul>
  <li>Any sexual or sexualized content involving a minor, real or fictional.</li>
  <li>Sharing, requesting or linking to CSAM.</li>
  <li>Grooming: contacting a minor to build trust for sexual purposes, or asking anyone to move a conversation off NOAVI for that purpose.</li>
  <li>Sextortion, or offering coins, gifts or money in exchange for sexual content.</li>
</ul>

<h2>How we prevent and detect it</h2>
<ul>
  <li>Lives, images and posts are checked automatically for nudity and sexual content.</li>
  <li>Links and phone numbers are blocked in chat and messages.</li>
  <li>Our moderators review reports and can end a live, remove content and ban accounts at once.</li>
</ul>

<h2>How to report</h2>
<p>In the app, tap <b>Report</b> on any live, profile or message and choose <b>Someone under 18</b> or <b>Sexual content</b>. You can also block the user. To report anything else without leaving the app, go to <b>Me → Settings → Safety &amp; help → Report a problem or safety concern</b>. You can email us at <a href="mailto:contactjulot@gmail.com">contactjulot@gmail.com</a>. Reports about child safety are reviewed first.</p>

<h2>What we do</h2>
<ul>
  <li>Remove the content and permanently ban the accounts involved.</li>
  <li>Keep the evidence needed by law enforcement.</li>
  <li>Report apparent CSAM to the National Center for Missing &amp; Exploited Children (NCMEC) and to the relevant regional and national authorities, as the law requires.</li>
  <li>Cooperate with law enforcement requests.</li>
</ul>

<h2>Child safety contact</h2>
<p>Our designated point of contact for child safety and CSAM prevention is reachable at <a href="mailto:contactjulot@gmail.com">contactjulot@gmail.com</a>.</p>
<p>If a child is in immediate danger, contact your local emergency services first.</p>
</main>
""")

# ---------- delete account ----------
page("delete-account.html", "Delete your NOAVI account", "How to delete your NOAVI account and data.",
f"""
<main class="doc">
<h1>Delete your NOAVI account</h1>
<p class="updated">You can delete your account and data at any time.</p>

<h2>In the app (fastest)</h2>
<ol class="steps">
  <li>Open NOAVI and tap <b>Me</b> (bottom right).</li>
  <li>Open <b>Settings</b>.</li>
  <li>Tap <b>Delete my account</b> and confirm.</li>
</ol>

<h2>By email</h2>
<p>If you can't open the app, email us from the address you use to sign in. Write "Delete my account" in the subject. We'll confirm and delete your account within 30 days.</p>
<p><a class="btn" href="mailto:{CONTACT}?subject=Delete%20my%20account">Email {CONTACT}</a></p>

<h2>What gets deleted</h2>
<div class="box"><ul>
  <li>Your profile, photos, posts, comments, saved VODs and recordings.</li>
  <li>Your follows, followers, chat history and agency membership.</li>
  <li>Your coins, points and rewards. Unused coins and points can't be recovered or refunded after deletion.</li>
</ul></div>
<h2>What we may keep</h2>
<p>We may keep limited records for up to the period required by law, such as payment and payout records, and records needed to prevent fraud or repeat rule violations (for example, a protected fingerprint of a verified ID so a banned person can't verify again). See our <a href="/privacy.html">Privacy Policy</a>.</p>
</main>
""")

# ---------- support ----------
page("support.html", "Support — NOAVI", "Get help with NOAVI.",
f"""
<main class="doc">
<h1>Support</h1>
<p class="updated">We're here to help.</p>
<div class="box">
  <p style="margin:0 0 12px">Email us and we'll reply as soon as we can, usually within 2 business days.</p>
  <a class="btn" href="mailto:{CONTACT}">{CONTACT}</a>
</div>

<h2>Common questions</h2>
<p><b>I didn't get my sign-in code.</b> Check your spam or promotions folder for an email from NOAVI (noreply@noavi.live), wait a minute, then tap "Send again".</p>
<p><b>Why do I need to verify my identity?</b> To keep NOAVI safe, hosts must be real people aged 18+. Verification takes about 2 minutes with a photo of your ID and a live selfie.</p>
<p><b>I bought coins but don't see them.</b> Close and reopen the app. If they're still missing, email us with your store receipt.</p>
<p><b>How do I report someone?</b> Tap the person's name or the ••• menu in a live, then <b>Report</b>.</p>
<p><b>How do I delete my account?</b> See <a href="/delete-account.html">Delete account</a>.</p>
</main>
""")

# ---------- 404 ----------
page("404.html", "Page not found — NOAVI", "Page not found.",
"""
<main class="doc" style="text-align:center">
<h1>Page not found</h1>
<p class="updated">This page doesn't exist.</p>
<p><a class="btn" href="/">Go to NOAVI</a></p>
</main>
""")
print("built")
