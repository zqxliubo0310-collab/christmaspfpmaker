# -*- coding: utf-8 -*-
"""Secondary pages: free transparent PNGs, Discord, the name banner and the AI guide."""
import components as C


# ---------------------------------------------------------------- free assets
def dl_card(sid, name, alt):
    return (
        '<div class="dl-card">'
        f'<div class="dl-preview"><img src="/assets/png/{sid}.png" alt="{alt}" loading="lazy"></div>'
        f'<div class="name">{name}</div>'
        f'<a class="btn btn-primary" href="/assets/png/{sid}.png" download>Download PNG</a>'
        "</div>"
    )


ASSETS = [
    ("hat-santa", "Santa hat", "Transparent Santa hat with a white fur trim and pom-pom"),
    ("hat-elf", "Elf hat", "Transparent green elf hat with a red band, white stripes and a gold bell"),
    ("antlers", "Antlers", "Transparent brown reindeer antlers"),
    ("frame-wreath", "Wreath frame", "Transparent green wreath frame with red berries and a bow"),
    ("frame-candy", "Candy cane frame", "Transparent frame made of two red and white candy canes"),
    ("frame-lights", "Lights frame", "Transparent frame of coloured string lights along all four edges"),
]

DOWNLOAD_CARDS = "".join(dl_card(*a) for a in ASSETS)


def callout(title, body, cls=""):
    """Inline callout block; defers to components.callout when it exists."""
    helper = getattr(C, "callout", None)
    if helper:
        return helper(title, body, cls)
    return f'<div class="callout {cls}"><h4>{title}</h4><p>{body}</p></div>'

PNG_FAQ = [
    ("Are the PNGs really transparent, or is the background white?",
     "<p>Really transparent. Each file is saved as RGB with an alpha channel, so the area around the hat is "
     "empty and the photo below shows through. The checkerboard on this page only demonstrates that "
     "emptiness; it is not part of the file. If an app shows a white box behind the hat, it is drawing a "
     "white background of its own &mdash; open the same PNG somewhere that respects alpha, such as Canva or "
     "a phone editor, and the transparency will be there.</p>"),
    ("Can I use these in paid work or on a client project?",
     "<p>Yes. The files are free for personal and commercial use, with no attribution required. Put one on a "
     "client's profile picture, a printed card, a small business banner or a self-published game and keep the "
     "money. Just do not resell the files themselves as an asset pack.</p>"),
    ("How big is the PNG?",
     "<p>800&times;800 pixels, square, with a transparent background. That is big enough for a hat's share of "
     "a 1024px profile picture, and still sharp when scaled down for a chat emoji. Each file is one flat "
     "picture rather than a stack of layers.</p>"),
    ("How do I put one on my own photo?",
     "<p>The fastest way is the <a href=\"/#maker\">maker</a>: upload a photo, drag the hat or frame into "
     "place, check the circle preview and download at 1024px. If you would rather build the picture yourself, "
     "open the PNG in Photoshop, Canva or a phone editor and place it on a layer above the photo.</p>"),
]

PNG_FAQ_HTML, PNG_FAQ_SCHEMA = C.faq(PNG_FAQ)

PNG_TITLE = "Free Santa hat PNG and transparent Christmas assets"
PNG_DESC = ("Six transparent Christmas graphics as free PNG downloads: Santa hat, elf hat, antlers, "
            "a wreath, candy canes and string lights. Personal and commercial use.")

PNG_BODY = f"""
{C.crumb([("Home", "/"), ("Free PNGs", "")])}
{C.page_hero(
    "Free downloads",
    "Free Santa hat PNG,<br>and five more transparent assets",
    "Six Christmas graphics with nothing behind them: a Santa hat, an elf hat, antlers, a wreath, candy canes "
    "and string lights. Every one is a transparent PNG, ready to put on a photo, a design or a card.",
    ("PNG", "Transparent", "Free to use"),
)}
<div class="wrap">
  <div class="prose" style="padding:40px 0 8px">
    <p>A transparent PNG is a picture with no background baked in. The space around the hat is empty rather
    than white, so when you drop it on a portrait the photo shows through the gap and the hat looks placed
    instead of pasted. That is the whole trick, and it is why the previews on this page sit on a checkerboard
    &mdash; the pattern is showing you where the file is see-through, not what colour it is.</p>
    <p>Every file here is free. Use them on your own profile picture, in a group chat, in a design you sell, or
    on a printed card. There is no account, no download counter and no attribution line to paste anywhere.</p>
  </div>

  <section class="block" id="downloads">
    <div class="sec-row">
      <div>
        <span class="eyebrow">Downloads</span>
        <h2 class="sec">Six transparent PNGs</h2>
        <p>Each one is a square 800px image with an empty background, so it drops into any app that accepts a
        PNG and the picture underneath shows through.</p>
      </div>
    </div>
    <div class="dl-grid">
      {DOWNLOAD_CARDS}
    </div>
    <p class="note" style="margin-top:18px;font-size:12px">Previews use a checkerboard to show what is
    transparent; the downloads keep that transparency. The artwork is the same set the maker uses, so a hat
    taken from here matches a PFP made in the <a href="/#maker">browser maker</a>.</p>
  </section>

  <section class="block" id="how-to-use">
    <div class="sec-head">
      <span class="eyebrow">Where to use them</span>
      <h2 class="sec">Four places they work well</h2>
      <p>Same file, four different jobs. None of them need an account here.</p>
    </div>
    <div class="grid grid-2">
      <div class="card"><div class="tag gold">Photoshop</div><h3>As a layer over a portrait</h3>
        <p>Open the PNG with File &gt; Place Embedded, or drag it onto an open document. Keep it on its own
        layer above the photo, resize it with Free Transform, and add a layer mask where the fur should tuck
        behind hair. Save as PNG so the transparency survives.</p></div>
      <div class="card"><div class="tag gold">Canva</div><h3>As an upload in a design</h3>
        <p>Upload the PNG once and it appears under Uploads for every design on the account. Place the photo
        first and the hat second, so the hat covers the top of the head. Keep the canvas square if the result
        is going to be a profile picture.</p></div>
      <div class="card"><div class="tag gold">Discord</div><h3>As an emoji or a sticker</h3>
        <p>Discord accepts image files for custom emoji and stickers. A clear silhouette survives the shrink
        better than a busy one, so a hat is a safer bet than a detailed frame. Keep the file small and
        uncluttered and it will still read in a message.</p></div>
      <div class="card"><div class="tag gold">Print</div><h3>As decoration on a card</h3>
        <p>Most print shops accept a PNG. Check the size before you commit: an 800px file is fine at
        greeting-card scale, not at poster scale. Place it in the layout at the physical size you need and
        look at it at 100% before you send it over.</p></div>
    </div>
  </section>

  <section class="block" id="canva">
    <div class="sec-head">
      <span class="eyebrow">Canva walkthrough</span>
      <h2 class="sec">Five steps from download to profile picture</h2>
      <p>Canva keeps the transparency of a PNG upload, so the hat will not arrive with a white box around it.
      The catch is scale &mdash; what looks right on a large canvas can look tiny in a circle.</p>
    </div>
    <ol class="steps">
      <li><b>Download a PNG.</b> Choose the hat or frame above and use its Download PNG button. The file
      lands in your downloads folder with its transparency intact.</li>
      <li><b>Start a square design.</b> A 1:1 canvas matches the crop most platforms use for a profile
      picture. Add your photo and position it before any decoration arrives.</li>
      <li><b>Upload the file.</b> In Canva, open Uploads, choose Upload files, and pick the PNG you just
      downloaded. It lands in the sidebar; drag it onto the page.</li>
      <li><b>Place and resize.</b> Put the hat above the photo layer and drag a corner handle to resize.
      Corner handles keep the shape; the side handles stretch it, which is almost never what you want.</li>
      <li><b>Check it small, then download.</b> Zoom out until the design is roughly the size it will appear
      in a chat. If the hat still reads, download as PNG.</li>
    </ol>
  </section>

  <section class="block" id="license">
    <div class="sec-head">
      <span class="eyebrow">License</span>
      <h2 class="sec">Free for personal and commercial work</h2>
    </div>
    <div class="prose">
      <p>Use these files in personal projects and in paid work: a client's profile picture, a printed card, a
      small business post, a game jam, a classroom handout. No credit line is needed. You do not have to link
      back, though a link is always welcome.</p>
      <p>The one thing not allowed is selling the files themselves. Do not bundle them into an asset pack, do
      not upload them to a stock site, and do not claim you drew them. Make something with them instead &mdash;
      that is the point of giving them away.</p>
    </div>
    {callout(
        "No brand connection",
        "This is an independent site with original artwork. It is not endorsed by or affiliated with Discord, "
        "Google, TikTok, Instagram or any other platform or brand. Those names appear only to say where a "
        "particular file can be used.",
        "gold",
    )}
  </section>

  <section class="block" id="faq">
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Questions about the files</h2></div>
    <div style="max-width:52rem">{PNG_FAQ_HTML}</div>
  </section>

  <section class="block">
    {C.band(
        "Put a hat on your photo.",
        "The maker applies the same assets to a picture in the browser, with a circle preview and a 1024px "
        "download. No account, and the photo is never uploaded.",
        "Open the maker",
        "/#maker",
    )}
  </section>
</div>
"""

PNG_PAGE = {
    "path": "/santa-hat-png/",
    "title": PNG_TITLE,
    "desc": PNG_DESC,
    "body": PNG_BODY,
    "active": "/santa-hat-png/",
    "priority": "0.8",
    "images": ["/assets/png/%s.png" % a[0] for a in ASSETS],
    "schema": [C.article_schema(PNG_TITLE, PNG_DESC, "/santa-hat-png/"), PNG_FAQ_SCHEMA],
}

# ---------------------------------------------------------------- Discord
DISCORD_FAQ = [
    ("What size should a Discord PFP be?",
     "<p>Square, and at least 200&times;200 &mdash; that is the upload minimum. The maker exports at 1024px, "
     "so uploading its file leaves plenty of room. Discord renders the avatar at about 128px in the member "
     "list, which is the size the design actually has to work at.</p>"),
    ("Why does my avatar look soft or blurry?",
     "<p>Usually the source was small, not square, or already compressed. A screenshot that has been through "
     "a chat app twice has lost detail before it reaches Discord. Start with a clean photo that is at least "
     "as large as the square you upload, and let the editor do the cropping rather than cropping a tiny "
     "picture first.</p>"),
    ("Does Discord crop avatars to a circle?",
     "<p>In the places most people see them, yes: the member list, the message column, the profile card. A "
     "few surfaces show a rounded square, so the safe approach is to keep the important part inside the "
     "circle and let the corners go. The circle preview in the maker uses the same crop.</p>"),
    ("How do we make a whole server match?",
     "<p>Agree on one look before anyone starts, then have each member upload their own photo and apply the "
     "same hat, frame and position. The member list then reads as one group instead of a pile of unrelated "
     "Christmas pictures. For two people who want to face each other, turn on matching pair mode.</p>"),
    ("Can I use the same picture for a server icon or a bot avatar?",
     "<p>The 1024px export is a comfortable size for both. A server icon is shown small in the sidebar, so it "
     "needs an even simpler shape than an avatar: one hat, no name banner, nothing thin. A bot's avatar is set "
     "where the bot is configured; a square PNG at 1024px will not be the limiting factor there.</p>"),
]

DISCORD_FAQ_HTML, DISCORD_FAQ_SCHEMA = C.faq(DISCORD_FAQ)

DISCORD_TITLE = "Christmas PFP for Discord: size, crop and server looks"
DISCORD_DESC = ("Make a Discord Christmas PFP that survives the circle crop: what about 128px really shows, "
                "why one bold prop wins, and how to make a whole server match.")

DISCORD_BODY = f"""
{C.crumb([("Home", "/"), ("Discord", "")])}
{C.page_hero(
    "Discord",
    "A Christmas PFP that<br>survives the circle",
    "Discord renders avatars at about 128px in the member list, crops them to a circle and asks for at least "
    "200&times;200 on upload. Design for the small version and the large one takes care of itself.",
    ("About 128px", "Circle crop", "Server icons"),
)}
<div class="wrap">
  <div style="padding:40px 0 0">
    {callout(
        "The short version",
        "A square photo of at least 200&times;200, one bold prop, the face filling most of the frame, and a "
        "look at the circle preview before you download. That is enough to beat most Christmas avatars on a "
        "server.",
        "gold",
    )}
  </div>

  <section class="block" id="size">
    <div class="sec-head">
      <span class="eyebrow">Size and crop</span>
      <h2 class="sec">What Discord actually does with the file</h2>
      <p>Two numbers matter: the size Discord asks you to upload, and the size it draws on screen. They are
      not the same, and the second one is smaller.</p>
    </div>
    <div class="prose">
      <p>Discord's upload minimum for an avatar is 200&times;200, and it wants a square. It then renders that
      avatar at about 128px in the member list and the message column, which is where nearly everyone sees it.
      Open someone's profile and it is larger, but that is the exception, not the design target. If the hat
      reads at roughly 128px, it will read everywhere.</p>
      <p>The crop is a circle. The corners of your square are gone, and so is anything thin near the edge of
      the frame: the tip of a hat that reaches the top corner, the outer loops of a wreath, a name banner that
      runs the full width. The maker's circle preview shows this before you commit to a download, so the
      useful habit is to switch the ring on and look at the picture as a circle rather than a square.</p>
    </div>
    {C.table(
        ["Where", "Shown at", "Crop", "What to know"],
        [["Member list and messages", "about 128px", "circle", "The version most people see"],
         ["Profile card", "larger than the list", "circle", "Worth checking, but not the target"],
         ["Server icon", "small in the sidebar", "rounded square", "Use a big shape and no small text"],
         ["Bot avatar", "like a member avatar", "circle", "A 1024px square covers the upload"]],
    )}
  </section>

  <section class="block" id="one-prop">
    <div class="sec-head">
      <span class="eyebrow">Design</span>
      <h2 class="sec">One bold prop beats detail</h2>
      <p>At 128px, a wreath turns into a green smudge and a patterned background turns into noise. A single
      hat with a clean outline still reads instantly.</p>
    </div>
    <div class="grid grid-3">
      <div class="card"><div class="tag gold">Prop</div><h3>Pick one thing</h3>
        <p>One hat, one frame or one pair of antlers. If you use a frame as well, keep the hat as the focal
        point and check the combination in the circle preview &mdash; if it looks busy there, it will look
        worse in Discord.</p></div>
      <div class="card"><div class="tag gold">Contrast</div><h3>Give the shape a clean edge</h3>
        <p>White fur against dark hair, cranberry red against a green jumper. The prop needs to separate from
        the photo behind it, because at avatar size there is no room for subtle shading to do the work.</p></div>
      <div class="card"><div class="tag gold">Crop</div><h3>Fill the frame with the face</h3>
        <p>A face that takes up most of the square looks intentional in a circle. A full-body photo shrunk to
        fit leaves a tiny head in the middle and a hat that could belong to anyone.</p></div>
    </div>
    <p class="note" style="margin-top:18px;font-size:12px">More starting points: <a href="/christmas-pfp/">Christmas
    PFP ideas</a>, sorted by style.</p>
  </section>

  <section class="block" id="server">
    <div class="split">
      <div>
        <span class="eyebrow">Whole server</span>
        <h2 class="sec">One look, everyone's own photo</h2>
        <p style="margin-top:14px;color:var(--ink2)">A matching server does not mean one shared picture. It
        means one set of choices applied to different faces: the same hat, the same frame, the same position
        on the head. Each member keeps their own photo and their own identity.</p>
        <p style="margin-top:16px;display:flex;gap:10px;flex-wrap:wrap">
          {C.deep("discord", "Open the Discord look")}
          <a class="btn btn-ghost" href="/matching-christmas-pfp/">Matching pairs</a>
        </p>
      </div>
      <div class="prose">
        <p>Pick the look before the first person uploads anything. "Santa hat and candy cane frame" is a
        decision nobody has to guess at, and it stops the server ending up with a set of unrelated Christmas
        PFPs.</p>
        <p>Keep the name banner off, or give everyone the same short greeting. A different name hanging off
        every circle looks accidental; one shared "Team Santa" ribbon looks like a badge. For two people
        who want to face each other, matching pair mode mirrors the second hat automatically.</p>
        <p>Agree on the crop as well as the props. If half the server is a close-up head and the other half is
        a full-body shot, the shared hat will not save the set.</p>
      </div>
    </div>
  </section>

  <section class="block" id="icons">
    <div class="sec-head">
      <span class="eyebrow">Icons and bots</span>
      <h2 class="sec">Server icon and bot avatar at 1024px</h2>
      <p>Both are set from one large square, and the maker's export is already 1024px. The trick is choosing
      a version that survives being shown tiny.</p>
    </div>
    <div class="prose">
      <p>For a server icon, use one hat and nothing else. The icon is shown smaller than an avatar in the
      sidebar, so a frame around the edge or a line of text will disappear or read as specks. If the server
      has a colour, pick the photo that carries it best.</p>
      <p>For a bot avatar, treat it like a member avatar: a face, a hat, a circle crop. A logo with fine detail
      will not read at the size people see a bot in a message list. The same 1024px square works for both, so
      make one, download it, and reuse it.</p>
    </div>
  </section>

  <section class="block" id="steps">
    <div class="sec-head">
      <span class="eyebrow">How to</span>
      <h2 class="sec">Five steps to a Discord Christmas PFP</h2>
    </div>
    <ol class="steps">
      <li><b>Start with a square-ish photo.</b> Head and shoulders, good light, nothing important in the
      corners. The editor centre-crops anything else, and the circle removes the corners anyway.</li>
      <li><b>Upload it in the maker.</b> No account and no upload step: the file is read by the browser and
      drawn on your device. On a phone, the upload button opens the photo library.</li>
      <li><b>Choose one prop.</b> Santa hat, elf hat or antlers. Add a frame only if the circle still looks
      calm with it; a wreath and a hat at once is usually one thing too many for 128px.</li>
      <li><b>Check the circle preview.</b> Turn the safe-area ring on, drag the hat until the brim sits just
      above the eyebrows, and resize so the hat is not bigger than the head.</li>
      <li><b>Download and upload to Discord.</b> The default export is 1024px. In Discord, open your profile,
      edit the avatar, choose the file. Check it once in the member list &mdash; that is the real test.</li>
    </ol>
  </section>

  <section class="block" id="tips">
    <div class="sec-head">
      <span class="eyebrow">Tips</span>
      <h2 class="sec">Three things that make the difference</h2>
    </div>
    <div class="grid grid-3">
      <div class="card"><div class="tag gold">Tip 1</div><h3>Design for the circle first</h3>
        <p>The top corners are where hats die. If the tip of the hat or the pom-pom sits outside the ring, it
        will be cut in the member list. Pull the prop inwards rather than making it bigger.</p></div>
      <div class="card"><div class="tag gold">Tip 2</div><h3>Let the photo carry the colour</h3>
        <p>A red hat on a dark photo stands out more than a red hat on a red jumper. If the picture is already
        busy, skip the frame and keep the decoration small and sharp.</p></div>
      <div class="card"><div class="tag gold">Tip 3</div><h3>Skip the long banner</h3>
        <p>A name ribbon runs along the bottom and a circle cuts its ends. For Discord, use no banner or one
        short word. The <a href="/christmas-pfp-with-name/">name banner page</a> explains what survives.</p></div>
    </div>
  </section>

  <section class="block" id="faq">
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Discord questions, answered plainly</h2></div>
    <div style="max-width:52rem">{DISCORD_FAQ_HTML}</div>
  </section>

  <section class="block">
    {C.band(
        "Try it on your own photo.",
        "Free, no account, and the circle preview is built in. The file downloads at 1024px and is yours to "
        "use as a profile picture anywhere.",
        "Open the maker",
        "/#maker",
    )}
  </section>
</div>
"""

DISCORD_PAGE = {
    "path": "/christmas-pfp-for-discord/",
    "title": DISCORD_TITLE,
    "desc": DISCORD_DESC,
    "body": DISCORD_BODY,
    "active": "/christmas-pfp-for-discord/",
    "priority": "0.8",
    "images": ["/assets/examples/discord-%d.png" % i for i in range(1, 5)],
    "schema": [C.article_schema(DISCORD_TITLE, DISCORD_DESC, "/christmas-pfp-for-discord/"),
               DISCORD_FAQ_SCHEMA],
}

# ---------------------------------------------------------------- name banner
NAME_FAQ = [
    ("How many characters fit in the name banner?",
     "<p>The text field stops at 24 characters, spaces included. That is a hard limit in the maker, not a "
     "suggestion. In practice the circle is the stricter limit: a name that fills the whole ribbon will lose "
     "its first and last letters when the platform crops the picture, so one or two words works best.</p>"),
    ("Does the name survive a circular crop?",
     "<p>Only partly. The banner runs along the bottom edge of the square, and a circle crop takes the bottom "
     "corners first &mdash; so the middle of the ribbon survives and the ends do not. Keep the name short and "
     "watch the circle preview. If the ends disappear there, they will disappear on the platform too.</p>"),
    ("Can I change the font, size or colour of the banner?",
     "<p>Not in the maker. The banner is one fixed style: a pine green ribbon, a thin gold rule, white serif "
     "text. That keeps every export looking like the same tool rather than a sticker collection. Everything "
     "downloads as a PNG, which is a flat picture, so recolouring the ribbon means painting over it in an "
     "image editor.</p>"),
    ("What happens if I leave the name field empty?",
     "<p>The banner stays hidden. If the box is ticked and the field is empty, the maker falls back to "
     "&ldquo;Merry Christmas&rdquo; rather than showing an empty ribbon. Untick the box to switch the banner "
     "off again without losing the photo or the hat.</p>"),
]

NAME_FAQ_HTML, NAME_FAQ_SCHEMA = C.faq(NAME_FAQ)

NAME_IDEAS = [
    ("Merry Xmas", "Merry%20Xmas",
     "The standard. Short enough that a circle crop cannot eat the important word."),
    ("Ho Ho Ho", "Ho%20Ho%20Ho",
     "Three repeats, no explanation needed. Reads even when the avatar is tiny."),
    ("Naughty list", "Naughty%20list",
     "Funnier the smaller it gets. Good for a group chat that already knows you."),
    ("Team Santa", "Team%20Santa",
     "Works as a badge on a server or a team photo. Everyone can wear the same one."),
    ("Sam", "Sam",
     "A plain first name. Short names survive the crop best, and this is the safest bet."),
    ("Elf on duty", "Elf%20on%20duty",
     "A status rather than a greeting, for December when the job gets festive."),
]

NAME_IDEA_CARDS = "".join(
    f'<a class="card" href="/?name={slug}#maker"><h3>{name}</h3><p>{note}</p>'
    f'<span class="more">Use this name</span></a>'
    for name, slug, note in NAME_IDEAS
)

NAME_TITLE = "Christmas PFP with a name: add a banner to your photo"
NAME_DESC = ("Type a name or a short greeting and it appears in a banner across the bottom of your Christmas "
             "PFP. 24 characters, free download, no sign-up.")

NAME_BODY = f"""
{C.crumb([("Home", "/"), ("With a name", "")])}
{C.page_hero(
    "Name banner",
    "A Christmas PFP<br>with your name on it",
    "A name, a greeting or a short joke, set in a ribbon across the bottom of the picture. No second app, "
    "no font hunting, no layout skills required.",
    ("24 characters", "Bottom banner", "Free"),
)}
<div class="wrap">
  <section class="block" style="border-top:0">
    {C.examples([
        ("/assets/examples/name-1.png", "Merry Xmas", "Christmas PFP with the name Merry Xmas on a green banner"),
        ("/assets/examples/name-2.png", "Ho Ho Ho", "Christmas PFP with the name Ho Ho Ho on a green banner"),
        ("/assets/examples/name-3.png", "Team Santa", "Christmas PFP with the name Team Santa on a green banner"),
        ("/assets/examples/name-4.png", "Sam", "Christmas PFP with the name Sam on a green banner"),
    ])}
    <p class="note" style="margin-top:14px;font-size:12px">Four banners made in the maker, each on a sample
    illustration. The same ribbon appears over your own photo.</p>
  </section>

  <section class="block" id="banner">
    <div class="split">
      <div>
        <span class="eyebrow">How the banner works</span>
        <h2 class="sec">Fixed style, useful position</h2>
        <p style="margin-top:14px;color:var(--ink2)">The banner is one line of white serif text on a pine
        green ribbon with a thin gold rule along the top. It sits at the bottom of the square, which is the
        part of a portrait usually given over to shoulders and background rather than a face.</p>
      </div>
      <div class="prose">
        <p>The position is why it works. A hat has to sit on the head; a name has to sit somewhere it will not
        cover eyes, mouths or the top of a Christmas jumper. The bottom band is the cheap seat of a profile
        picture, and it is the one place a decoration can be added without competing with the face.</p>
        <p>The text field stops at 24 characters. Some names sit well under that; a sentence like "Merry
        Christmas from the Millers" does not fit and never will. Shorten it to "Merry Xmas" or "The Millers"
        and the banner does its job better anyway.</p>
      </div>
    </div>
    {callout(
        "The catch is the circle",
        "Every platform crops a profile picture to a circle, and a circle cuts the bottom corners of the "
        "square first. At the height the text sits, only the central part of the ribbon survives, so a long "
        "name loses its beginning and end. Keep it to one or two words and put the important word in the "
        "middle.",
        "gold",
    )}
  </section>

  <section class="block" id="ideas">
    <div class="sec-head">
      <span class="eyebrow">Name ideas</span>
      <h2 class="sec">Six that fit and still read small</h2>
      <p>Each one opens the maker with the banner already switched on and the text filled in. Change the
      photo, keep the words, or type your own.</p>
    </div>
    <div class="grid grid-3">
      {NAME_IDEA_CARDS}
    </div>
  </section>

  <section class="block" id="how-to">
    <div class="sec-head">
      <span class="eyebrow">How to</span>
      <h2 class="sec">Adding a name in five steps</h2>
    </div>
    <ol class="steps">
      <li><b>Open the maker.</b> It runs in the browser on a phone or a laptop; no account and no upload
      step.</li>
      <li><b>Upload a photo and frame the head high.</b> The banner is fixed to the bottom, so leave room for
      shoulders. If the face is already at the bottom edge, the ribbon will cover the chin.</li>
      <li><b>Type the name.</b> Use the "Name or message (optional)" field. It stops at 24 characters, and
      spaces and punctuation use up the limit too.</li>
      <li><b>Tick Show.</b> That is the toggle that puts the banner on the export. You can leave the text in
      the field and untick it later without losing anything.</li>
      <li><b>Check the circle preview, then download.</b> If the ends of the name disappear in the circle,
      make the name shorter rather than smaller &mdash; there is no font-size control to rescue it.</li>
    </ol>
    <div class="prose" style="margin-top:24px">
      <p>You can skip the typing with a link. Opening
      <a href="/?name=Merry%20Xmas#maker">/?name=Merry%20Xmas#maker</a> loads the maker with the banner
      switched on and "Merry Xmas" already in the field. Any short text works the same way if you encode the
      spaces as <code>%20</code>; keep it short for the same circle-crop reason.</p>
    </div>
  </section>

  <section class="block" id="faq">
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">Questions about the name banner</h2></div>
    <div style="max-width:52rem">{NAME_FAQ_HTML}</div>
  </section>

  <section class="block">
    {C.band(
        "Add your name to the picture.",
        "Upload a photo, type a name, download the PNG. The banner is included in the free export and there "
        "is no watermark.",
        "Open the maker",
        "/#maker",
    )}
  </section>
</div>
"""

NAME_PAGE = {
    "path": "/christmas-pfp-with-name/",
    "title": NAME_TITLE,
    "desc": NAME_DESC,
    "body": NAME_BODY,
    "active": "/christmas-pfp-with-name/",
    "priority": "0.8",
    "images": ["/assets/examples/name-%d.png" % i for i in range(1, 5)],
    "schema": [C.article_schema(NAME_TITLE, NAME_DESC, "/christmas-pfp-with-name/"), NAME_FAQ_SCHEMA],
}

# ---------------------------------------------------------------- AI guide
AI_FAQ = [
    ("Does this site generate AI Christmas photos?",
     "<p>No. This page is a guide, not a generator. The maker on the home page is a browser tool that draws "
     "a hat, frame or name over your own photo; it does not send the picture to a model and it does not "
     "invent a new one. Everything on christmaspfpmaker is free, and no AI generation runs here.</p>"),
    ("Is the sticker maker really free?",
     "<p>Yes. The hats, frames, name banner and 1024px download cost nothing, need no account and add no "
     "watermark. The photo is read and drawn in your browser, so it never leaves your device &mdash; which is "
     "also why there is no server-side AI step to pay for.</p>"),
    ("Why does my AI portrait stop looking like me?",
     "<p>Because the model repaints the photo rather than decorating it. A vague prompt gives it room to "
     "invent a nose, a jawline or a hairstyle, and a small or shadowed source photo gives it little to work "
     "with. Use a clear, evenly lit photo, ask it to keep the face unchanged, and generate several versions "
     "before judging. Some tools also have a face or identity reference option; use it if it is offered.</p>"),
    ("Can I post or sell an AI-generated Christmas portrait?",
     "<p>That depends on the tool's terms and on the platform you post to, and those terms change. Check the "
     "licence of the specific tool before you use a result commercially. The files from this site's sticker "
     "maker are separate: they are free for personal and commercial use, with no attribution needed.</p>"),
]

AI_FAQ_HTML, AI_FAQ_SCHEMA = C.faq(AI_FAQ)

AI_TITLE = "AI Christmas photo generator: an honest guide"
AI_DESC = ("This site adds stickers; an AI portrait repaints you. An honest guide to getting a generated "
           "Christmas photo elsewhere, with three prompts and a comparison.")

PROMPT_STYLE = ("white-space:pre-wrap;background:var(--paper);border:1.5px solid var(--line);"
                "border-radius:12px;padding:16px 18px;margin:0 0 20px;font-size:13.5px;line-height:1.65;"
                "color:var(--ink2);overflow-x:auto")

PROMPT_1 = ("Edit the attached photo into a Christmas portrait. Keep my face, skin tone, hair and expression "
            "exactly as they are. Add a red Santa hat with a white fur trim and a dark green knit jumper. "
            "Plain warm cream studio background, soft key light from the left, gentle shadow. Square crop, "
            "head and shoulders, no text, no watermark.")

PROMPT_2 = ("Turn the attached photo into a Christmas card portrait. Keep my face and likeness unchanged. "
            "Dress me in a forest green coat and a wool scarf, and place me on a quiet snowy street at dusk "
            "with warm string lights and falling snow behind me. Shallow depth of field, soft natural light, "
            "no text, square composition with the head in the upper third.")

PROMPT_3 = ("Illustrate the attached photo as a warm flat-vector Christmas portrait. Keep the face "
            "recognisable and the expression unchanged. Use pine green, cranberry red and cream, simple "
            "shapes, a Santa hat and a wreath behind the head. No text, square format, centred subject.")

AI_BODY = f"""
{C.crumb([("Home", "/"), ("AI photos", "")])}
{C.page_hero(
    "AI photos",
    "AI Christmas photos,<br>honestly",
    "A sticker maker adds a hat to your photo. An AI portrait repaints the whole picture. This page explains "
    "the difference and shows you how to get a generated portrait somewhere else, without pretending this "
    "site does it.",
    ("Guide, not a generator", "Free elsewhere", "Prompts included"),
)}
<div class="wrap">
  <div style="padding:40px 0 0">
    {callout(
        "No generation here",
        "christmaspfpmaker does not run an AI image generator, and nothing on this page is charged. The "
        "browser <a href=\"/#maker\">sticker maker</a> is free, with no account and no watermark. This page "
        "only explains what an AI portrait is and where to try one.",
        "gold",
    )}
  </div>

  <section class="block" id="difference">
    <div class="sec-head">
      <span class="eyebrow">The difference</span>
      <h2 class="sec">Two photos, two different promises</h2>
      <p>One adds decorations. The other generates a new picture of you. Both give you a Christmas profile
      photo; they are not interchangeable.</p>
    </div>
    <div class="grid grid-2">
      <div class="card"><div class="tag gold">This site</div><h3>Stickers over your photo</h3>
        <p>Your photo stays exactly as it is. A hat, a frame or a name is drawn on top, at the position you
        choose, and the export is the same face with decorations. Nothing is guessed, redrawn or smoothed.
        You know what you will get before you download.</p></div>
      <div class="card"><div class="tag gold">AI portrait</div><h3>A new image of you</h3>
        <p>A model takes your photo and paints a new one: outfit, scene, snow, lighting, sometimes a slightly
        different hairline. The result is usually still recognisably you, but it is an interpretation, not
        your original pixels. The more you ask for, the less of the original survives.</p></div>
    </div>
    <div class="prose" style="margin-top:26px">
      <p>The honest version: an AI portrait is the better tool when you want a scene you were never in
      &mdash; a snow-covered street, a Victorian parlour, a full elf costume. The sticker maker is the better
      tool when you want people to recognise you immediately. Neither is a substitute for the other, and
      neither should pretend to be.</p>
      <p>If what you actually want is a decorated version of your own photo, skip the rest of this page and
      use the <a href="/#maker">maker</a>. If you want a new photograph of yourself in a Christmas world,
      the three routes below are the honest options.</p>
    </div>
  </section>

  <section class="block" id="ways">
    <div class="sec-head">
      <span class="eyebrow">Three routes</span>
      <h2 class="sec">How to get an AI Christmas portrait</h2>
      <p>None of these run on this site, and none of them are endorsed by it. They are simply the routes that
      work in practice.</p>
    </div>
    <div class="prose">
      <h3>1. Google AI Studio with a Gemini image model</h3>
      <p>Open <a href="https://aistudio.google.com">https://aistudio.google.com</a>, sign in, and choose a
      Gemini image model that accepts a photo plus a text prompt. Upload a clear head-and-shoulders photo,
      paste one of the prompts below, and generate a few versions. AI Studio is a testing surface, not a
      consumer photo app: the model list, the free allowance and the behaviour change fairly often, so read
      what the page tells you before you rely on it. Download the result you like and crop it square for a
      profile picture.</p>
      <h3>2. A consumer AI photo app</h3>
      <p>Phone apps that offer Christmas packs are the fastest route for most people. You upload a photo, pick
      a style and wait. The trade-offs are an account, a photo that leaves your device, and a limit that
      usually appears after the first free try. Before uploading a photo of your face, read where it goes and
      whether it is used for training; if the terms are vague, use the tool's delete option afterwards.</p>
      <h3>3. A human illustrator</h3>
      <p>Commission a portrait from an illustrator and you get the best control over likeness and style, plus
      someone who can fix a wonky eye rather than asking you to regenerate. It costs money and takes longer,
      and you need to ask for a square profile-picture crop in the brief. For a gift, a card or a look that
      should not look machine-made, it is often the right answer.</p>
    </div>
  </section>

  <section class="block" id="prompts">
    <div class="sec-head">
      <span class="eyebrow">Prompts</span>
      <h2 class="sec">Three prompts you can copy</h2>
      <p>These are written for a tool that accepts a photo plus text. Keep the sentence about keeping the
      face unchanged &mdash; it is the part that does the most work. Swap the clothing and the setting for
      whatever you want.</p>
    </div>
    <p class="eyebrow" style="margin-bottom:8px">Prompt 1 &mdash; studio portrait</p>
    <pre style="{PROMPT_STYLE}">{PROMPT_1}</pre>
    <p class="eyebrow" style="margin-bottom:8px">Prompt 2 &mdash; snowy street</p>
    <pre style="{PROMPT_STYLE}">{PROMPT_2}</pre>
    <p class="eyebrow" style="margin-bottom:8px">Prompt 3 &mdash; illustrated portrait</p>
    <pre style="{PROMPT_STYLE}">{PROMPT_3}</pre>
    <div class="prose">
      <p>If the tool only takes text, describe yourself in place of the attached photo: approximate age, hair,
      glasses, build, and the clothing you want. It will not be as close a likeness, which is the honest
      limit of a text-only prompt.</p>
      <p>Two habits make the results better. Ask for one scene, not five, because a prompt that requests a
      hat, a reindeer, a fireplace and a family will get confused. And generate more than one version before
      deciding &mdash; the first output is rarely the best one.</p>
    </div>
  </section>

  <section class="block" id="compare">
    <div class="sec-head">
      <span class="eyebrow">Comparison</span>
      <h2 class="sec">Sticker maker or AI portrait</h2>
      <p>The same profile picture job, measured on the things that decide which tool to open.</p>
    </div>
    {C.table(
        ["", "Sticker maker (this site)", "AI portrait (elsewhere)"],
        [["Cost", "Free", "Free trial or paid credits, depending on the tool"],
         ["Time", "About a minute", "A few attempts and a wait"],
         ["Likeness", "Your actual photo, unchanged", "Recognisable, but redrawn"],
         ["Control", "You place the hat, frame and name", "You describe it, then reroll"],
         ["Privacy", "The photo stays in your browser", "The photo is uploaded to the provider"],
         ["Best for", "A fast, consistent profile picture", "A new scene or a full costume"]],
    )}
  </section>

  <section class="block" id="faq">
    <div class="sec-head"><span class="eyebrow">FAQ</span>
      <h2 class="sec">AI portrait questions</h2></div>
    <div style="max-width:52rem">{AI_FAQ_HTML}</div>
  </section>

  <section class="block">
    {C.band(
        "Decorate the photo you already have.",
        "Free, no account, no AI model and no upload. Add a hat, a frame and a name, then download the "
        "1024px PNG.",
        "Open the maker",
        "/#maker",
    )}
  </section>
</div>
"""

AI_PAGE = {
    "path": "/ai-christmas-photo-generator/",
    "title": AI_TITLE,
    "desc": AI_DESC,
    "body": AI_BODY,
    "active": "/ai-christmas-photo-generator/",
    "priority": "0.8",
    "schema": [C.article_schema(AI_TITLE, AI_DESC, "/ai-christmas-photo-generator/"), AI_FAQ_SCHEMA],
}

PAGES = [PNG_PAGE, DISCORD_PAGE, NAME_PAGE, AI_PAGE]
