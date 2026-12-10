# -*- coding: utf-8 -*-
"""Home page: the maker plus the entry points into the content."""
import components as C

FAQ = [
    ("Is the Christmas PFP maker free?",
     "<p>Yes, completely. Every hat, frame and banner is free, both download sizes are free, and there is no "
     "sign-up, no watermark and no upsell. The only thing that costs money on this site is nothing.</p>"),
    ("Does my photo get uploaded?",
     "<p>No. The photo is read by your browser, drawn on a local canvas and exported on your device. There is no "
     "upload step and no account, so there is nothing on a server to delete afterwards.</p>"),
    ("What size should my photo be?",
     "<p>Square is best, at least 512&times;512. Anything else is centre-cropped inside the editor, and you can see "
     "the crop before you download. Exports are 1024&times;1024, larger than any platform displays.</p>"),
    ("Which platforms does it work for?",
     "<p>All of them: Discord, Instagram, TikTok, X, WhatsApp, Telegram, Facebook, Steam, Slack. Each crops to a "
     "different shape, so the circle preview shows what survives. Discord and Instagram both use a circle.</p>"),
    ("Can I make a matching pair with a friend?",
     "<p>Yes &mdash; turn on Matching pair mode. Upload one photo per tab, pick a hat and frame once, and both "
     "pictures get the same look with the hat mirrored on the second one, so they lean towards each other. "
     "Download both halves and you are done.</p>"),
    ("Is there an AI version?",
     "<p>Not on this site yet. The <a href=\"/ai-christmas-photo-generator/\">AI Christmas photo page</a> explains "
     "how to get a generated portrait that still looks like you, using prompts you can run in Google AI Studio "
     "or any image model. It is a guide, not a paid generator.</p>"),
]

FAQ_HTML, FAQ_SCHEMA = C.faq(FAQ)

BODY = f"""
<div class="wrap">
  <section class="hero">
    <div>
      <p class="kicker">Christmas PFP maker</p>
      <h1>Your photo.<br>A Santa hat.<br><em>Thirty seconds.</em></h1>
      <p class="lede">Drop in a picture, drag a hat into place, add a name, download. Works in the browser, on
      your phone, and your photo never leaves the device.</p>
      <div class="trust">
        <span><svg width="13" height="13"><use href="#icon-lock"/></svg> No upload</span>
        <span><svg width="13" height="13"><use href="#icon-bolt"/></svg> No sign-up</span>
        <span>1024px PNG &middot; transparent hat</span>
      </div>
    </div>
    <div class="pair-mini" aria-hidden="true">
      <figure>
        <svg viewBox="0 0 800 800" preserveAspectRatio="xMidYMid slice"><use href="#avatar"/></svg>
        <figcaption>Your photo</figcaption>
      </figure>
      <div class="arrow">&rarr;</div>
      <figure style="border-color:var(--pine)">
        <svg viewBox="0 0 800 800" preserveAspectRatio="xMidYMid slice">
          <use href="#avatar"/>
          <use href="#frame-wreath"/>
          <g transform="translate(200 40)"><g transform="rotate(-6 200 150)"><use href="#hat-santa" width="400" height="300"/></g></g>
        </svg>
        <figcaption>Christmas PFP</figcaption>
      </figure>
    </div>
  </section>

  {C.maker()}

  <section class="block">
    <div class="sec-row">
      <div><span class="eyebrow">How it works</span>
        <h2 class="sec">Three taps, no account</h2>
        <p>The editor is the whole product. There is no checkout, no email step, no "download your preview" trap.</p></div>
    </div>
    <div class="grid grid-3">
      <div class="card"><div class="tag gold">Step 1</div><h3>Upload a photo</h3>
        <p>Any JPG, PNG or WebP. Pets, drawings and group photos work too &mdash; anything with a head in it.</p></div>
      <div class="card"><div class="tag gold">Step 2</div><h3>Pick a look</h3>
        <p>Santa hat, elf hat, antlers or a beard. Add a wreath, candy cane or lights frame, then snow or sparkles.</p></div>
      <div class="card"><div class="tag gold">Step 3</div><h3>Download</h3>
        <p>1024px PNG for the profile, 512px for a quick swap, or the hat on its own as a transparent PNG.</p></div>
    </div>
  </section>

  <section class="block" id="ideas">
    <div class="sec-row">
      <div><span class="eyebrow">Ideas</span>
        <h2 class="sec">Twenty-four looks, sorted by style</h2>
        <p>Cute, cats, anime, Discord, aesthetic and deliberately silly. Each one opens in the maker with the
        look already picked.</p></div>
      <a class="see-all" href="/christmas-pfp/">See all ideas</a>
    </div>
    <div class="examples">
      <figure class="example"><img src="/assets/examples/cute-1.png" alt="Cute Christmas PFP with a Santa hat and snow" width="800" height="800" loading="lazy"><figcaption><b>Cute</b><span><a href="/?style=cute#maker">use</a></span></figcaption></figure>
      <figure class="example"><img src="/assets/examples/cats-1.png" alt="Black cat Christmas PFP wearing a Santa hat" width="800" height="800" loading="lazy"><figcaption><b>Cats</b><span><a href="/christmas-pfp/#cats">see</a></span></figcaption></figure>
      <figure class="example"><img src="/assets/examples/anime-1.png" alt="Anime Christmas PFP with an elf hat under lights" width="800" height="800" loading="lazy"><figcaption><b>Anime</b><span><a href="/?style=anime#maker">use</a></span></figcaption></figure>
      <figure class="example"><img src="/assets/examples/discord-1.png" alt="Discord Christmas PFP inside a candy cane frame" width="800" height="800" loading="lazy"><figcaption><b>Discord</b><span><a href="/?style=discord#maker">use</a></span></figcaption></figure>
    </div>
  </section>

  <section class="block" id="matching">
    <div class="split">
      <div>
        <span class="eyebrow">Matching pairs</span>
        <h2 class="sec">Two photos. One look. Mirrored hats.</h2>
        <p class="lede" style="margin-top:14px">Couples, best friends, siblings and pets: turn on pair mode, put
        one photo on each tab, and both get the same hat and frame &mdash; with the second hat flipped so the two
        lean towards each other.</p>
        <p style="margin-top:18px;display:flex;gap:10px;flex-wrap:wrap">
          <a class="btn btn-primary" href="/?style=pair#maker">Make a matching pair</a>
          <a class="btn btn-ghost" href="/matching-christmas-pfp/">See six pairs</a>
        </p>
      </div>
      <div class="pair-big">
        <figure class="example" style="margin:0"><img src="/assets/examples/match-couples-1.png" alt="Matching Christmas PFP for a couple, first photo" width="800" height="800" loading="lazy"></figure>
        <figure class="example" style="margin:0"><img src="/assets/examples/match-couples-2.png" alt="Matching Christmas PFP for a couple, second mirrored photo" width="800" height="800" loading="lazy"></figure>
      </div>
    </div>
  </section>

  <section class="block">
    <div class="sec-row">
      <div><span class="eyebrow">Free downloads</span>
        <h2 class="sec">The hats on their own</h2>
        <p>Need a Santa hat PNG for Photoshop, Canva or a Discord emoji? Grab any of these transparent files.</p></div>
      <a class="see-all" href="/santa-hat-png/">All free PNGs</a>
    </div>
    <div class="dl-grid">
      <div class="dl-card"><div class="dl-preview"><img src="/assets/png/hat-santa.png" alt="Transparent Santa hat" loading="lazy"></div>
        <div class="name">Santa hat</div><a class="btn btn-ghost" href="/santa-hat-png/">Download PNG</a></div>
      <div class="dl-card"><div class="dl-preview"><img src="/assets/png/antlers.png" alt="Transparent reindeer antlers" loading="lazy"></div>
        <div class="name">Antlers</div><a class="btn btn-ghost" href="/santa-hat-png/">Download PNG</a></div>
      <div class="dl-card"><div class="dl-preview"><img src="/assets/png/frame-wreath.png" alt="Transparent Christmas wreath frame" loading="lazy"></div>
        <div class="name">Wreath frame</div><a class="btn btn-ghost" href="/santa-hat-png/">Download PNG</a></div>
    </div>
  </section>

  <section class="block" id="sizes">
    <div class="sec-head"><span class="eyebrow">Sizes</span>
      <h2 class="sec">What each platform actually displays</h2>
      <p>Every export is square, so one file works everywhere. These are the sizes the platforms recommend for
      uploads; 1024px covers all of them.</p></div>
    {C.table(
        ["Platform", "Upload size", "Crop", "Notes"],
        [["Discord", "200&times;200 min", "circle", "Also works as a server icon at 1024px"],
         ["Instagram", "320&times;320", "circle", "Circle makes the frame corners disappear"],
         ["TikTok", "200&times;200", "circle", "Shown next to every comment"],
         ["X (Twitter)", "400&times;400", "circle", "Crops tighter than Discord"],
         ["WhatsApp", "500&times;500", "circle", "Family groups see it daily"],
         ["Facebook", "320&times;320", "circle", "Page avatars crop to a circle too"]])}
  </section>

  <section class="block">
    <div class="split">
      <div>
        <span class="eyebrow">Privacy</span>
        <h2 class="sec">The photo never leaves your browser</h2>
        <p class="lede" style="margin-top:14px">There is no upload. The file is read with the browser's local file
        API, drawn straight onto a canvas and exported on your device. No server sees it, no account stores it,
        and closing the tab leaves nothing behind.</p>
        <p style="margin-top:16px"><a class="see-all" href="/privacy/">How this works</a></p>
      </div>
      <div class="callout" style="margin:0"><h4>Why it matters</h4>
        <p>Most "free PFP makers" upload your photo, generate a preview and then ask for an email before the
        download. This one has nothing to gate: the code runs in the page.</p></div>
    </div>
  </section>

  <section class="block" id="faq">
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Before you upload anything</h2></div>
    <div class="wrap-narrow" style="padding:0;max-width:52rem">{FAQ_HTML}</div>
    <p class="note" style="margin-top:22px;font-size:13px;color:var(--muted)">More questions:
      <a href="/faq/">the full FAQ</a>.</p>
  </section>

  <section class="block">
    {C.band("Give your profile a hat.",
            "Free, no account, no watermark. The editor works on a phone in the same tab, and the file you "
            "download is yours.",
            "Open the maker", "/#maker")}
  </section>
</div>
"""

PAGES = [{
    "path": "/",
    "title": "Christmas PFP Maker — add a Santa hat to your photo, free",
    "desc": "Free Christmas PFP maker: upload a photo, drag on a Santa hat or wreath, add a name and download "
            "a 1024px profile picture. No sign-up, no upload, no watermark.",
    "body": BODY,
    "active": "/",
    "priority": "1.0",
    "images": ["/assets/examples/cute-1.png", "/assets/examples/cats-1.png",
               "/assets/examples/anime-1.png", "/assets/examples/discord-1.png"],
    "schema": [
        {"@context": "https://schema.org", "@type": "WebSite", "name": "christmaspfpmaker",
         "url": C.DOMAIN + "/", "description": "Free browser Christmas profile picture maker."},
        C.app_schema("/"),
        FAQ_SCHEMA,
    ],
}]
