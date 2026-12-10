# -*- coding: utf-8 -*-
"""Ideas hub (/christmas-pfp/) and matching pairs (/matching-christmas-pfp/)."""
import components as C


# ---------------------------------------------------------------- helpers
def style_section(anchor, eyebrow, heading, items, para, tips, style):
    bullets = "".join("<li>%s</li>" % t for t in tips)
    return f"""
  <section class="block">
    <span class="anchor" id="{anchor}"></span>
    <div class="sec-row">
      <div><span class="eyebrow">{eyebrow}</span>
        <h2 class="sec">{heading}</h2></div>
    </div>
    {C.examples(items)}
    <div class="prose" style="margin-top:22px">
      <p>{para}</p>
      <ul>{bullets}</ul>
      <p style="margin-top:20px">{C.deep(style)}</p>
    </div>
  </section>"""


def pair_figures(items):
    figs = ""
    for src, label, alt in items:
        figs += (f'<figure class="example"><img src="{src}" alt="{alt}" '
                 f'width="800" height="800" loading="lazy">'
                 f'<figcaption><b>{label}</b><span>free</span></figcaption></figure>')
    return '<div class="grid grid-2" style="gap:10px">' + figs + "</div>"


def pair_section(anchor, eyebrow, heading, good_for, tags, para, items, flip=False):
    tags_html = "".join(f'<span class="tag">{t}</span>' for t in tags)
    copy = f"""<div>
        <span class="eyebrow">{eyebrow}</span>
        <h2 class="sec">{heading}</h2>
        <p style="margin-top:12px"><strong>Good for:</strong> {good_for}</p>
        <div class="tags" style="margin:12px 0 14px">{tags_html}</div>
        <p style="color:var(--ink2)">{para}</p>
        <p style="margin-top:18px">{C.deep("pair", "Make a matching pair")}</p>
      </div>"""
    figures = pair_figures(items)
    inner = (figures + copy) if flip else (copy + figures)
    return f"""
  <section class="block">
    <span class="anchor" id="{anchor}"></span>
    <div class="split">{inner}</div>
  </section>"""


# ---------------------------------------------------------------- page 1
IDEAS_INTRO = """
  <div class="prose" style="padding:40px 0 8px">
      <p>At avatar size a photo keeps its outline and loses its detail, so the pictures that hold up are built
      around one prop: a hat, a wreath, a pair of antlers. Face near the centre, quiet edges, and the look
      survives the crop.</p>
      <p>Each section below is a working preset. The button opens the maker with the hat, frame, wording and tilt
      already set, so the only thing left is fitting it to your head.</p>
  </div>"""

IDEAS_STYLES = "".join([
    style_section(
        "cute", "Cute", "Cute: one hat, soft edges, nothing else",
        [
            ("/assets/examples/cute-1.png", "Santa + snow",
             "Cute Christmas PFP: illustrated portrait in a Santa hat with falling snow"),
            ("/assets/examples/cute-2.png", "Elf hat",
             "Cute Christmas PFP with a pointed elf hat"),
            ("/assets/examples/cute-3.png", "Antlers + sparkle",
             "Cute Christmas PFP with reindeer antlers and a gold sparkle"),
            ("/assets/examples/cute-4.png", "Santa in a wreath",
             "Cute Christmas PFP with a Santa hat inside a wreath ring"),
        ],
        "The safe first choice, and the one that changes least: the hat sits on the crown, the face stays as it "
        "is, and the white trim reads at any size. Suits family accounts and photos with a warm background.",
        [
            "Start at 100% Size, then drag the hat down until the trim sits above the eyebrows.",
            "Keep Tilt under 8 degrees; past 15 it looks dropped rather than worn.",
            "Leave the 24-character name ribbon off for a personal profile.",
        ],
        "cute"),
    style_section(
        "cats", "Cats", "Cats: the ears decide where the hat sits",
        [
            ("/assets/examples/cats-1.png", "Black cat, Santa",
             "Black cat Christmas PFP wearing a red Santa hat"),
            ("/assets/examples/cats-2.png", "White cat, antlers",
             "White cat Christmas PFP with reindeer antlers"),
            ("/assets/examples/cats-3.png", "Tabby, elf hat",
             "Tabby cat Christmas PFP in a striped elf hat"),
            ("/assets/examples/cats-4.png", "Grey cat, Santa",
             "Grey cat Christmas PFP wearing a Santa hat"),
        ],
        "Cat photos break the hat rules: the ears decide where it can sit. Settle the hat between them or just "
        "behind them, and tilt with the head rather than the horizon. Suits pet accounts and anyone who would "
        "rather not post a face.",
        [
            "Pull Size back until both ears show; a hat over the ears turns a cat into a loaf.",
            "Tilt with the head, not the horizon.",
            "Skip the frame; fur and leaves fight for the same pixels.",
        ],
        "cute"),
    style_section(
        "anime", "Anime", "Anime: a frame does the work",
        [
            ("/assets/examples/anime-1.png", "Elf under lights",
             "Anime Christmas PFP with an elf hat under a string of lights"),
            ("/assets/examples/anime-2.png", "Pastel Santa",
             "Anime Christmas PFP in a pastel Santa hat"),
            ("/assets/examples/anime-3.png", "Antlers + lights",
             "Anime Christmas PFP with antlers and Christmas lights"),
            ("/assets/examples/anime-4.png", "Santa in a wreath",
             "Anime Christmas PFP with a Santa hat inside a wreath"),
        ],
        "Drawn portraits have flat colour and clean outlines, so they can carry a busier composition than a photo "
        "can. A frame reads as part of the art rather than decoration on top. Suits gaming profiles and fan "
        "accounts.",
        [
            "Choose the frame first; a wreath is sized to sit inside the circle crop.",
            "Drop Size to about 85% before adding antlers; at 100% the tips reach the top edge.",
            "Skip the ribbon on full-body drawings; it covers where the chin sits.",
        ],
        "anime"),
    style_section(
        "discord", "Discord", "Discord: high contrast beats detail",
        [
            ("/assets/examples/discord-1.png", "Santa + candy",
             "Discord Christmas PFP with a Santa hat inside a candy cane frame"),
            ("/assets/examples/discord-2.png", "Cat + antlers",
             "Discord Christmas PFP of a cat with antlers in a candy cane frame"),
            ("/assets/examples/discord-3.png", "Elf in a wreath",
             "Discord Christmas PFP with an elf hat inside a wreath"),
            ("/assets/examples/discord-4.png", "Plain Santa",
             "Discord Christmas PFP with a plain high-contrast Santa hat"),
        ],
        "Discord renders avatars at 128px and crops to a circle, so frame corners are decoration for your screen "
        "only. One clear shape beats detail. More in the <a href=\"/christmas-pfp-for-discord/\">Discord PFP "
        "guide</a>.",
        [
            "Turn on the circle safe area; if the hat sits outside that ring, it is outside the avatar.",
            "Fine candy stripes blur at that size, so pair a striped frame with a plain hat.",
            "Download 1024px once and reuse it for your avatar and the server icon.",
        ],
        "discord"),
    style_section(
        "aesthetic", "Aesthetic", "Aesthetic: background first, hat second",
        [
            ("/assets/examples/aesthetic-1.png", "Wreath only",
             "Aesthetic Christmas PFP with a wreath and no hat"),
            ("/assets/examples/aesthetic-2.png", "Soft Santa",
             "Aesthetic Christmas PFP with a soft Santa hat and no frame"),
            ("/assets/examples/aesthetic-3.png", "Sparkles only",
             "Aesthetic Christmas PFP with gold sparkles and no hat"),
            ("/assets/examples/aesthetic-4.png", "Santa + lights",
             "Aesthetic Christmas PFP with a Santa hat under Christmas lights"),
        ],
        "The quiet end of the gallery: a wreath with no hat, a soft hat with no frame, sparkles instead of snow. "
        "For photos that already have a mood, and for people who want the look noted rather than announced.",
        [
            "Try the wreath alone first; it is sized to sit just inside the circle.",
            "Sparkles suit busy backgrounds; snow on a busy photo reads as noise.",
            "Frames stay square by design, so tilt the hat, not the ring.",
        ],
        "aesthetic"),
    style_section(
        "funny", "Funny", "Funny: commit to the one joke",
        [
            ("/assets/examples/funny-1.png", "Antlered cat",
             "Funny Christmas PFP with antlers on a cat"),
            ("/assets/examples/funny-2.png", "Santa beard",
             "Funny Christmas PFP of a portrait wearing a Santa beard"),
            ("/assets/examples/funny-3.png", "Elf cat",
             "Funny Christmas PFP of a cat in an elf hat and candy cane frame"),
            ("/assets/examples/funny-4.png", "Oversized hat",
             "Funny Christmas PFP with an oversized Santa hat under lights"),
        ],
        "The joke has to survive the thumbnail: one absurd element, a straight face, nothing competing for the "
        "same pixels. The examples use a beard on a formal portrait, antlers on an unimpressed cat, and a hat at "
        "twice the sensible size.",
        [
            "Push Size to 150&ndash;180% so the hat is clearly the joke.",
            "The beard sits at the chin, so keep scarves and hands away from the jaw.",
            "Keep the ribbon short: \"Naughty list\" fits the 24 characters.",
        ],
        "funny"),
])

IDEAS_BORDERS = f"""
  <section class="block">
    <span class="anchor" id="borders"></span>
    <div class="sec-head"><span class="eyebrow">Frames</span>
      <h2 class="sec">Three frames, and why round ones survive</h2>
      <p>Each frame is drawn around the edge of the square, close to the shape platforms crop to.</p></div>
    <div class="grid grid-3">
      <div class="card"><div class="tag gold">Wreath</div><h3>Wreath ring</h3>
        <p>A full ring of leaves and berries with a bow at the bottom. The softest frame; wear it with a plain
        hat.</p></div>
      <div class="card"><div class="tag gold">Candy cane</div><h3>Candy canes</h3>
        <p>Two thick striped canes standing in the bottom corners, angled inwards. The boldest of the three, and
        at avatar size the stripes blur into red shapes.</p></div>
      <div class="card"><div class="tag gold">Lights</div><h3>Lights, top and bottom</h3>
        <p>Garlands across the top and bottom, with thin wires and bulbs down the sides. Lighter around the
        cheeks than a wreath.</p></div>
    </div>
    <div class="prose" style="margin-top:24px">
      <p>Round frames match a circle crop better than a square border does. The wreath sits just inside the
      circle; the lights and candy canes lose their outer ends, which reads as decoration rather than damage.
      Press the ring button above the stage to see exactly what the crop keeps. The
      <a href="/santa-hat-png/">free PNG page</a> has all three on their own.</p>
    </div>
  </section>"""

IDEAS_BACKGROUNDS = """
  <section class="block">
    <span class="anchor" id="backgrounds"></span>
    <div class="split">
      <div>
        <span class="eyebrow">Backgrounds</span>
        <h2 class="sec">Snow and sparkles, with your photo underneath</h2>
        <p class="lede" style="margin-top:14px">There is no backdrop library because the photo is the background.
        Snow and sparkles are drawn over it.</p>
        <p style="margin-top:14px;color:var(--ink2)">Snow is a scatter of white flakes and reads as weather.
        Sparkles are a few gold four-point stars, quieter and better on a photo that already has lights. Neither
        puts anything behind the photo. If you have no photo you want to use, the
        <a href="/ai-christmas-photo-generator/">AI Christmas photo guide</a> covers generating a portrait that
        still looks like you.</p>
      </div>
      <div class="callout" style="margin:0"><h4>One sticker at a time</h4>
        <p>Hats and extras share a slot, so snow or sparkles replace the hat. Frames sit on their own layer: a hat
        plus a frame always works, a hat plus snow does not.</p></div>
    </div>
  </section>"""

IDEAS_PLATFORMS = """
  <section class="block">
    <span class="anchor" id="platforms"></span>
    <div class="sec-head"><span class="eyebrow">Platforms</span>
      <h2 class="sec">One square file, three small circles</h2>
      <p>Avatar crops differ in size more than in shape, which is why the same 1024px export works everywhere.</p>
    </div>
    <div class="grid grid-3">
      <div class="card"><h3>TikTok</h3>
        <p>The avatar appears as a small circle beside your name and comments, so a hat and a face are enough.</p>
      </div>
      <div class="card"><h3>Instagram</h3>
        <p>Profile pictures crop to a circle too. A wreath ring survives the crop; a square border loses its
        corners.</p></div>
      <div class="card"><h3>WhatsApp</h3>
        <p>Chat lists show the picture as a circle at thumbnail size. A single high-contrast hat is the most
        legible option.</p></div>
    </div>
    <p class="note" style="margin-top:18px">The full table of upload sizes and crops is on the
      <a href="/#sizes">home page</a>.</p>
  </section>"""

IDEAS_FAQ = [
    ("What makes a Christmas PFP work at avatar size?",
     "<p>One big prop and a face near the centre. A hat covering a third of the frame still reads when the "
     "picture is tiny; three small stickers do not.</p>"),
    ("Do I have to use one of the six styles?",
     "<p>No, the presets are starting points. Upload a photo and build from the Hats, Frames and Extras tabs in "
     "any order; Size and Tilt are yours to adjust.</p>"),
    ("Which style should I pick first?",
     "<p>Cute if the photo should stay recognisable, anime or aesthetic if the avatar is a drawing, funny if the "
     "profile is a joke account.</p>"),
    ("Can I make a matching pair from these looks?",
     "<p>Yes. Pair mode applies the same hat and frame to two photos, with the second hat mirrored. The "
     "<a href=\"/matching-christmas-pfp/\">matching pairs page</a> shows six examples.</p>"),
    ("What if my photo is not square?",
     "<p>The editor centre-crops it to a square before downloading, so the edges are lost. Crop tighter in your "
     "phone first if the face sits off-centre.</p>"),
    ("Can I add a name to the picture?",
     "<p>The name field adds a banner at the bottom, up to 24 characters. Short greetings work best; see "
     "<a href=\"/christmas-pfp-with-name/\">Christmas PFP with a name</a> for examples.</p>"),
    ("Is my photo uploaded anywhere?",
     "<p>No. The file is read and exported in your browser, so nothing reaches a server and there is nothing to "
     "delete. The <a href=\"/privacy/\">privacy page</a> has the detail.</p>"),
    ("Where do I get the hats on their own?",
     "<p>They are free as transparent PNG files on the <a href=\"/santa-hat-png/\">free PNG page</a>, "
     "for Canva, Photoshop or a Discord emoji.</p>"),
]
IDEAS_FAQ_HTML, IDEAS_FAQ_SCHEMA = C.faq(IDEAS_FAQ)

IDEAS_BODY = f"""
{C.crumb([("Home", "/"), ("Christmas PFP ideas", None)])}
{C.page_hero(
    "Ideas",
    "Christmas PFP ideas, sorted by the person you are",
    "Six looks, four examples each, and the settings that make them work at profile size. Every style here "
    "opens in the maker already selected.",
    ("6 styles", "24 examples", "3 frames", "free"))}
<div class="wrap">
{IDEAS_INTRO}
{IDEAS_STYLES}
{IDEAS_BORDERS}
{IDEAS_BACKGROUNDS}
{IDEAS_PLATFORMS}
  <section class="block">
    <span class="anchor" id="faq"></span>
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Questions about the looks</h2></div>
    <div style="max-width:52rem">{IDEAS_FAQ_HTML}</div>
    <p class="note" style="margin-top:22px">More questions: <a href="/faq/">the full FAQ</a>.</p>
  </section>

  <section class="block">
    {C.band("Your turn.",
            "Pick a look, upload a photo, adjust the hat, download. It takes about a minute, and the photo never "
            "leaves your browser.",
            "Open the maker", "/#maker")}
  </section>
</div>
"""

# ---------------------------------------------------------------- page 2
PAIR_INTRO = """
  <div class="prose" style="padding:40px 0 8px">
      <p>A matching pair works when the two pictures look like they were cut from the same card. The simplest
      way to get there is to mirror the prop: the editor draws the hat the same way on both photos, then flips it
      on the second one, so the two lean inward instead of repeating the same pose.</p>
      <p>Turn on matching pair mode, put one photo on each tab, choose a hat and a frame once, then download
      both halves. Every pairing below uses that same two-tab workflow, so the examples are the only thing you
      have to choose.</p>
  </div>"""

PAIR_GROUPS = "".join([
    pair_section(
        "couples", "Couples", "Two portraits, one hat",
        "partners, anniversaries, and the two people who keep the group chat running.",
        ["Santa hat", "No frame"],
        "The version with the least to argue about: a plain Santa hat on both photos, no frame around either "
        "face, and the second hat flipped so the bobbles point at each other. Works with photos from different "
        "years because there is nothing to match but the red.",
        [("/assets/examples/match-couples-1.png", "Photo 1",
          "Matching Christmas PFP for couples, first photo in a Santa hat"),
         ("/assets/examples/match-couples-2.png", "Photo 2",
          "Matching Christmas PFP for couples, second photo with the hat mirrored")]),
    pair_section(
        "friends", "Friends", "Antlers and candy canes",
        "best friends, roommates, and a group chat that wants one set for December.",
        ["Antlers", "Candy cane"],
        "Antlers sit high enough to survive a circle crop, and the candy canes add the same red at the bottom "
        "of both photos without hiding either face. A good fit when the two photos came from different phones.",
        [("/assets/examples/match-friends-1.png", "Photo 1",
          "Matching Christmas PFP for best friends, first photo with antlers in a candy cane frame"),
         ("/assets/examples/match-friends-2.png", "Photo 2",
          "Matching Christmas PFP for best friends, second photo with mirrored antlers in a candy cane frame")],
        flip=True),
    pair_section(
        "girls", "Girls", "Elf hats under lights",
        "sisters, best friends, and anyone who wants a pair that looks posed rather than pasted.",
        ["Elf hat", "Lights"],
        "The elf hat has the most distinctive shape of the four, so it needs a little more Size tuning per face. "
        "The lights frame keeps its weight at the top and bottom, with thin wires down the sides, so both faces "
        "stay visible under it.",
        [("/assets/examples/match-girls-1.png", "Photo 1",
          "Matching Christmas PFP for two girls, first photo with an elf hat under lights"),
         ("/assets/examples/match-girls-2.png", "Photo 2",
          "Matching Christmas PFP for two girls, second photo with a mirrored elf hat under lights")]),
    pair_section(
        "guys", "Guys", "Antlers, lights, no fuss",
        "brothers, teammates, and friends who would rather not explain the matching photo.",
        ["Antlers", "Lights"],
        "Antlers read as a joke at full size and as a shape at avatar size, which is what makes them work for "
        "people who are not going to pose. The lights frame adds a border without adding a colour clash.",
        [("/assets/examples/match-guys-1.png", "Photo 1",
          "Matching Christmas PFP for two guys, first photo with antlers under lights"),
         ("/assets/examples/match-guys-2.png", "Photo 2",
          "Matching Christmas PFP for two guys, second photo with mirrored antlers under lights")],
        flip=True),
    pair_section(
        "pets", "Pets", "Cats with candy canes",
        "two cats, a cat and a dog, and the human who owns both.",
        ["Santa hat", "Candy cane"],
        "Pets are the easiest pair to match because nobody expects the two photos to look alike. Put the hat "
        "between the ears, keep the candy cane frame on both, and let the cats look as unimpressed as they like.",
        [("/assets/examples/match-pets-1.png", "Photo 1",
          "Matching Christmas PFP for two cats, first photo with a Santa hat in a candy cane frame"),
         ("/assets/examples/match-pets-2.png", "Photo 2",
          "Matching Christmas PFP for two cats, second photo with a mirrored Santa hat in a candy cane frame")]),
    pair_section(
        "anime", "Anime", "The same drawing style, twice",
        "two game profiles, a fan account pair, and anyone whose avatar is already illustrated.",
        ["Santa hat", "Wreath"],
        "Drawings match more easily than photos because the lines carry the same weight. The wreath ties the "
        "two squares together and the mirrored hat does the rest; both sides can use a similar pastel "
        "background without looking cloned.",
        [("/assets/examples/match-anime-1.png", "Photo 1",
          "Matching anime Christmas PFP, first photo with a Santa hat in a wreath"),
         ("/assets/examples/match-anime-2.png", "Photo 2",
          "Matching anime Christmas PFP, second photo with a mirrored Santa hat in a wreath")],
        flip=True),
])

PAIR_HOW = """
  <section class="block">
    <span class="anchor" id="how"></span>
    <div class="sec-head"><span class="eyebrow">How it works</span>
      <h2 class="sec">Four steps, two downloads</h2>
      <p>Pair mode is part of the same editor, not a second tool, and it runs on your device like the single
      version does.</p></div>
    <ol class="steps">
      <li><div><b>Turn on pair mode</b>The stage splits into two squares and the Photo 1 and Photo 2 tabs appear
        under the upload button.</div></li>
      <li><div><b>One photo per tab</b>Upload the first photo on Photo 1, switch tabs, upload the second. Each
        tab keeps its own crop.</div></li>
      <li><div><b>Pick the look once</b>Choose a hat, then a frame if you want one. Both canvases update
        together, and the second hat is mirrored automatically.</div></li>
      <li><div><b>Download both</b>One click saves two 1024px PNGs, named for photo 1 and photo 2, so you can
        send one to each person.</div></li>
    </ol>
  </section>"""

PAIR_TIPS = """
  <section class="block">
    <div class="sec-head"><span class="eyebrow">Three tips</span>
      <h2 class="sec">Make the pair look intentional</h2></div>
    <div class="grid grid-3">
      <div class="card"><h3>Mind the light</h3>
        <p>Two photos with different white balance still read as a pair, but they read as two photos. If one was
        shot indoors and the other outdoors, let the hat colour carry the match.</p></div>
      <div class="card"><h3>Match the crop</h3>
        <p>Crop both heads to a similar size before uploading. The hat is a fixed size on the canvas, so a face
        that fills the square gets a small hat and a distant face gets a large one.</p></div>
      <div class="card"><h3>Switch on the same day</h3>
        <p>A pair is a moment, not a permanent state. Upload both halves together so one profile is not wearing
        last week's photo while the other has moved on.</p></div>
    </div>
  </section>"""

PAIR_FAQ = [
    ("How do matching Christmas PFPs work?",
     "<p>Turn on matching pair mode, put a photo on each tab and choose one hat and frame. The editor mirrors "
     "the hat on the second photo, then downloads two 1024px PNGs.</p>"),
    ("Do both people need the same photo?",
     "<p>No &mdash; that is the point. Each tab takes its own upload, and the only thing shared is the look. "
     "Photos with a similar crop and lighting pair up best.</p>"),
    ("Is the hat mirrored or just copied?",
     "<p>Mirrored. The hat on photo 2 is flipped horizontally, so the two point towards each other in a chat "
     "list. Frames are drawn the same way on both, which works because all three are symmetrical.</p>"),
    ("Can more than two people match?",
     "<p>Pair mode handles two at a time. For a group, make the first pair and download, then reload and put "
     "the third photo on tab 2 with the same settings. The look is repeatable.</p>"),
    ("Does this work on Discord, Instagram and WhatsApp?",
     "<p>Yes. All three crop profile pictures to a circle, and the mirrored hats still lean towards each other "
     "inside the crop. The <a href=\"/christmas-pfp/\">ideas hub</a> has platform notes.</p>"),
]
PAIR_FAQ_HTML, PAIR_FAQ_SCHEMA = C.faq(PAIR_FAQ)

PAIR_BODY = f"""
{C.crumb([("Home", "/"), ("Matching Christmas PFPs", None)])}
{C.page_hero(
    "Matching pairs",
    "Matching Christmas PFPs that read as one picture",
    "Six pairings, one for each kind of partner in crime: couples, friends, girls, guys, pets and anime. Same "
    "hat and frame on both sides, mirrored so the two lean towards each other.",
    ("6 pairs", "mirrored hats", "1024px each", "free"))}
<div class="wrap">
{PAIR_INTRO}
{PAIR_GROUPS}
{PAIR_HOW}
{PAIR_TIPS}
  <section class="block">
    <span class="anchor" id="faq"></span>
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Questions about pairs</h2></div>
    <div style="max-width:52rem">{PAIR_FAQ_HTML}</div>
    <p class="note" style="margin-top:22px">More questions: <a href="/faq/">the full FAQ</a>.</p>
  </section>

  <section class="block">
    {C.band("Two profiles, one card.",
            "Matching pair mode is part of the free editor: no account, no upload, and two downloads from one "
            "click.",
            "Open the maker", "/?style=pair#maker")}
  </section>
</div>
"""

# ---------------------------------------------------------------- pages
PAGES = [
    {
        "path": "/christmas-pfp/",
        "title": "Christmas PFP ideas: cute, cats, anime, Discord and more",
        "desc": "Six Christmas PFP styles with four examples each, plus frames, backgrounds and per-platform tips. "
                "Every look opens in the maker already selected.",
        "body": IDEAS_BODY,
        "active": "/christmas-pfp/",
        "priority": "0.9",
        "images": ["/assets/examples/cute-1.png", "/assets/examples/cats-1.png",
                   "/assets/examples/anime-1.png", "/assets/examples/discord-1.png",
                   "/assets/examples/aesthetic-1.png", "/assets/examples/funny-1.png"],
        "schema": [
            C.article_schema("Christmas PFP ideas, sorted by the person you are",
                             "Six Christmas PFP styles with four examples each, plus frames, backgrounds and "
                             "per-platform tips.", "/christmas-pfp/"),
            IDEAS_FAQ_SCHEMA,
        ],
    },
    {
        "path": "/matching-christmas-pfp/",
        "title": "Matching Christmas PFPs for couples, friends and pets",
        "desc": "Six matching Christmas PFP pairs for couples, friends, girls, guys, pets and anime, with mirrored "
                "hats and a two-tab workflow in the browser.",
        "body": PAIR_BODY,
        "active": "/matching-christmas-pfp/",
        "priority": "0.9",
        "images": ["/assets/examples/match-couples-1.png", "/assets/examples/match-couples-2.png",
                   "/assets/examples/match-friends-1.png", "/assets/examples/match-friends-2.png",
                   "/assets/examples/match-pets-1.png", "/assets/examples/match-pets-2.png"],
        "schema": [
            C.article_schema("Matching Christmas PFPs that read as one picture",
                             "Six matching Christmas PFP pairs with mirrored hats, made in the browser from two "
                             "photos.", "/matching-christmas-pfp/"),
            PAIR_FAQ_SCHEMA,
        ],
    },
]
