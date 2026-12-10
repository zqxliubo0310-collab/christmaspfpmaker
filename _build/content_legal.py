# -*- coding: utf-8 -*-
"""FAQ and privacy pages."""
import components as C

FAQ_ITEMS = [
    ("What does PFP mean?",
     "<p>PFP is short for profile picture &mdash; the small image next to your name on Discord, TikTok, Instagram, "
     "X, WhatsApp and most other apps. A Christmas PFP is that picture dressed up for December.</p>"),
    ("Is the maker free?",
     "<p>Yes, and there is nothing to buy afterwards. No watermark, no credit pack, no account. The download "
     "button gives you the full-resolution file immediately.</p>"),
    ("Do I need to sign up?",
     "<p>No. There is no account system at all. Open the page, upload a photo, download.</p>"),
    ("Is my photo uploaded to a server?",
     "<p>No. The file is read by your browser, drawn on a local canvas and exported on your device. Nothing is "
     "sent anywhere, which also means there is nothing to delete afterwards. See the "
     "<a href=\"/privacy/\">privacy page</a> for the details.</p>"),
    ("What file types and size can I upload?",
     "<p>Any image your browser can open &mdash; JPG, PNG, WebP, HEIC where the device supports it. Square photos "
     "work best; anything else is centre-cropped inside the editor and you can see the crop before downloading.</p>"),
    ("What size is the download?",
     "<p>1024&times;1024 PNG. There is also a 512px option on the download row, and the hat can be exported on its "
     "own as a transparent PNG. 1024px is larger than any platform displays, so the file stays sharp after the "
     "platform downscales it.</p>"),
    ("Why does my picture look different in the circle?",
     "<p>Because most platforms crop square uploads to a circle. Turn on the safe-area ring in the editor (the "
     "◎ button) to see exactly what survives the crop before you download.</p>"),
    ("Can two people make a matching pair?",
     "<p>Yes. Turn on Matching pair mode, upload one photo on each tab, and both get the same hat and frame with "
     "the second hat mirrored. Download both halves &mdash; there are examples on the "
     "<a href=\"/matching-christmas-pfp/\">matching page</a>.</p>"),
    ("Can I use the result commercially?",
     "<p>The picture you make from your own photo is yours, including commercially. The overlay artwork on this "
     "site can be used in your own projects, but not resold as an asset pack. See "
     "<a href=\"/santa-hat-png/#license\">the license note</a>.</p>"),
    ("Is there an AI version?",
     "<p>Not on this site. There is a <a href=\"/ai-christmas-photo-generator/\">guide to AI Christmas portraits</a> "
     "that explains how to do it yourself with a prompt, and why the free sticker maker is a different (and "
     "cheaper) thing.</p>"),
    ("When should I switch to a Christmas PFP?",
     "<p>Whenever you feel festive &mdash; most people start in late November and switch back in the first week of "
     "January. The maker is free, so you can try a new look when the mood strikes.</p>"),
    ("Does this site work on a phone?",
     "<p>Yes, it is built mobile-first. Dragging works with a finger, the photo picker opens the camera roll, and "
     "the download goes to your device's downloads or photo library.</p>"),
]

FAQ_HTML, FAQ_SCHEMA = C.faq(FAQ_ITEMS)

FAQ_BODY = C.crumb([("Home", "/"), ("FAQ", None)]) + C.page_hero(
    "Questions",
    "Christmas PFP maker: the answers",
    "Everything about the maker, your photo, sizes, matching pairs and what you are allowed to do with the result.",
    ("12 questions", "Updated 10 December 2026"),
) + f"""
<section class="block">
  <div class="wrap">
    <div style="max-width:52rem">{FAQ_HTML}</div>
  </div>
</section>
<section class="block">
  <div class="wrap">
    {C.band("Still curious? Just try it.", "The maker is free, takes a photo, and tells you more than this page can.",
            "Open the maker", "/#maker")}
  </div>
</section>
"""

PRIVACY_BODY = C.crumb([("Home", "/"), ("Privacy", None)]) + C.page_hero(
    "Privacy",
    "Your photo does not leave your browser",
    "A short, specific privacy note. No accounts, no uploads, no cookies from us.",
    ("No account", "No upload", "No tracking pixels"),
) + """
<section class="block">
  <div class="wrap">
    <div class="prose">
      <h2>What happens to your photo</h2>
      <p>When you choose a photo, your browser reads the file from your device and draws it directly onto a canvas
      in the page. The editing, the preview and the download all happen on your device. The file is never sent to
      a server, and there is no account to attach it to.</p>
      <p>That also means there is no copy for us to delete: when you close the tab, the browser's memory is all
      that is left.</p>

      <h2>What we do not do</h2>
      <ul>
        <li>No sign-up, no email address, no password.</li>
        <li>No cookies set by this site and no advertising pixels.</li>
        <li>No analytics that identify you as a person.</li>
        <li>No storage of your images, thumbnails or edits.</li>
      </ul>

      <h2>What the hosting provider sees</h2>
      <p>Like every website, the server that delivers the files sees a standard request log: IP address, the page
      requested, and the browser's user agent. That is what any hosting provider collects in order to serve a
      site and keep it online. It is not linked to any photo, because the photos never reach the server.</p>

      <h2>Third parties</h2>
      <p>The pages load the <strong>Fraunces</strong> and <strong>Inter</strong> fonts from Google Fonts. That
      request goes to Google, which receives your IP address as part of serving the font files. Nothing else about
      you is sent, and no photo is involved.</p>
      <p>Outbound links (for example to Google AI Studio on the AI page) are plain links. Following one takes you
      to a site with its own privacy policy.</p>

      <h2>Children</h2>
      <p>The maker is suitable for all ages and collects nothing, so there is no age gate and no personal data to
      protect. If a teacher or parent wants a school-safe tool, nothing here leaves the device.</p>

      <h2>Changes</h2>
      <p>If this site ever adds analytics or ads, this page will say so before that happens, with the specific
      provider named. Last updated 10 December 2026.</p>
    </div>
  </div>
</section>
<section class="block">
  <div class="wrap">
    {C.band("Nothing to sign, nothing to opt out of.", "Because there is no account and no upload. Go give your photo a hat.",
            "Open the maker", "/#maker")}
  </div>
</section>
"""

PAGES = [
    {
        "path": "/faq/",
        "title": "Christmas PFP maker FAQ — sizes, privacy, matching pairs",
        "desc": "Answers about the free Christmas PFP maker: upload formats, sizes, the circle crop, matching "
                "pairs, commercial use and why photos never leave your browser.",
        "body": FAQ_BODY,
        "active": "/faq/",
        "priority": "0.7",
        "schema": [FAQ_SCHEMA, C.article_schema("Christmas PFP maker FAQ", "Frequently asked questions.", "/faq/")],
    },
    {
        "path": "/privacy/",
        "title": "Privacy — the photo never leaves your browser",
        "desc": "How the Christmas PFP maker handles your photo: processed locally, never uploaded, no account, "
                "no cookies. What the hosting provider and Google Fonts can see.",
        "body": PRIVACY_BODY,
        "active": "/privacy/",
        "priority": "0.5",
        "schema": C.article_schema("Privacy note", "Local-only photo processing.", "/privacy/"),
    },
]
