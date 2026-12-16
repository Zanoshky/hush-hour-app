#!/usr/bin/env python3
"""Build the guide pages in docs/ from the bodies below. Run it after each edit. Then commit docs/. It fails on any dash.

The look is the Zanoshky Standard, the same as the Hush Hour app. docs/tokens.css is a copy of the house
tokens. Do not edit it here. docs/style.css has the own parts of the guide. The build puts both files in
each page, so no stylesheet delays the first paint. Every screenshot in docs/img is a real capture of the app."""
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/hush-hour-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.hushhour&amp;referrer=utm_source%3Dguide%26utm_medium%3Ddocs%26utm_campaign%3Dhush-hour-2026-11"
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("changelog.html", "What's new"), ("report.html", "Report a bug")]

CSS = "\n".join((D / f).read_text() for f in ("tokens.css", "style.css"))
CSS = re.sub(r"/\*.*?\*/", "", CSS, flags=re.S)
CSS = re.sub(r"\s*\n\s*", "\n", CSS).strip()


def shot(img, alt, name, line, lazy=True):
    load = 'loading="lazy" decoding="async"' if lazy else 'fetchpriority="high"'
    stem = img.rsplit(".", 1)[0]
    # The jpg stays for the README on GitHub; pages pick a small webp, about half the bytes.
    src = f'srcset="img/{stem}-300.webp 300w, img/{stem}-540.webp 540w" sizes="(min-width: 840px) 260px, 45vw"'
    return (f'<figure><img src="img/{img}" {src} alt="{alt}" width="540" height="1200" {load}>'
            f'<figcaption>{name}<span>{line}</span></figcaption></figure>')


def page(name, title, desc, body):
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "User guide"), ("faq.html", "Questions"), ("changelog.html", "What's new"),
                    ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{title} · Hush Hour user guide</title>
<meta name="description" content="{desc}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{title} · Hush Hour user guide">
<meta property="og:description" content="{desc}">
<link rel="icon" href="img/icon.svg" type="image/svg+xml">
<link rel="preload" href="fonts/jetbrains-mono-bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/inter-regular.woff2" as="font" type="font/woff2" crossorigin>
<style>{CSS}</style>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<header class="bar">
  <div class="wrap">
    <a class="brand" href="index.html"><img src="img/icon.svg" alt="" width="34" height="34"><span>Hush Hour</span></a>
    <nav aria-label="Guide pages">{nav}<a class="key" href="{PLAY}">Get the app</a></nav>
  </div>
</header>
<main id="main" class="page">
  <div class="wrap">
{body}
  </div>
</main>
<footer>
  <div class="wrap">
    <span>Hush Hour by <a href="https://zanoski.com">Marko Zanoski</a></span>
    <nav aria-label="Footer">{foot}</nav>
    <p class="lic">The guide text and images use the CC BY 4.0 license. The Hush Hour app itself is proprietary.</p>
  </div>
</footer>
</body>
</html>
"""
    (D / name).write_text(html)
    print(name)


page("index.html", "Home", "The user guide for Hush Hour, the white noise and sleep sound app for Android.", f"""
    <p class="lbl">User guide</p>
    <h1>Hush Hour</h1>
    <p class="lede">Hush Hour plays real recordings of rain, sea, stream, forest, wind, crickets and fire. It also plays white, pink and brown noise. Mix the sounds your way.</p>
    <p class="lede">A sleep timer fades the sound out. Pay once. No ads. It works offline.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <ul class="shots">
      <li>{shot("home-playing.jpg", "Sounds when a sound plays. The screen shows the time, the sleep timer dial with 45 minutes left and Silent by 11:15 PM, the pause key, the mix name and the timer chips. The bar at the foot has Sounds, Mixes and Settings.", "Sounds", "The dial, play and the timer.", lazy=False)}</li>
      <li>{shot("sounds.jpg", "The sound tiles on Sounds: Rain, Window, Roof, Tent, Downpour, Storm, Ocean, Stream, Forest, Wind, Crickets, Campfire, Fireplace, Fan, White noise and Pink noise. The five tiles in the mix are lit.", "The sounds", "Tap a tile to add it.")}</li>
      <li>{shot("mixes.jpg", "Mixes. A box names and saves the mix that plays now. Your own mixes show next. Ready made mixes follow, such as Rainy cabin, Summer night and Campfire.", "Mixes", "Your mixes and nine ready made mixes.")}</li>
      <li>{shot("settings.jpg", "Settings shows cards of rows. The Look card is first. Sleep and sound has Sleep timer, Sound and Add the widget. App has Privacy and Help and feedback. Each row shows what is set now.", "Settings", "The last item in the bar.")}</li>
    </ul>
""")

page("guide.html", "Guide", "How to use Hush Hour: Sounds, Mixes and Settings, the sleep timer, More, the dim screen and the widget.", f"""
    <p class="lbl">Guide</p>
    <h1>How Hush Hour works</h1>

    <div class="with-shot">
      <div class="doc">
        <h2>Start in one tap</h2>
        <p>Hush Hour opens on Sounds. Press the round play key under the dial. The first time, soft rain on the roof plays.</p>
        <p>The dial shows the state: Ready, Time left, Fading out or All night. It shows the time that remains. It shows the clock time when the sound goes silent. The line under the dial names the sound that plays.</p>

        <h2>Three sections in the bar</h2>
        <p>The bar at the foot of the screen has three sections: Sounds, Mixes and Settings. A blue pill shows the section that is open. Tap another section to switch. The section opens at its top. Tap the open section to scroll back to its top. On Mixes or Settings, Back takes you to Sounds.</p>
        <p>At the top right, every section has two keys. The moon dims the screen. The three dots open More.</p>
      </div>
      {shot("home-playing.jpg", "Sounds when a sound plays. The screen shows the time, the sleep timer dial with 45 minutes left and Silent by 11:15 PM, the pause key, the mix name and the timer chips. The bar at the foot has Sounds, Mixes and Settings.", "Sounds", "The dial, play and the timer chips.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Sounds</h2>
        <p>Scroll down on Sounds to the sound tiles. Tap a tile to add its sound to the mix. Tap the tile again to take the sound out. A tile that plays is lit in moonlight. A bar along its foot shows its level. You can play up to eight sounds at once.</p>
        <dl class="rows plate">
          <div><dt>Rain</dt><dd>Rain on a yard, rain on the glass (Window), rain on the roof, rain on a tent and a mountain downpour. A storm has far thunder now and then.</dd></div>
          <div><dt>Water</dt><dd>Waves on the shore (Ocean). A river murmur (Stream).</dd></div>
          <div><dt>Woods and night</dt><dd>Birds in the trees (Forest). Wind in the leaves. Crickets on a summer night. An owl calls now and then.</dd></div>
          <div><dt>Fire</dt><dd>A campfire and a fireplace. A log pops now and then.</dd></div>
          <div><dt>Noise</dt><dd>A bedroom fan, and white, pink and brown noise. White noise is bright, like a hiss. Pink noise is softer, like steady rain. Brown noise is deep and low.</dd></div>
        </dl>
        <p style="margin-top:16px">To turn off the rare moments (thunder, the owl, a pop in the fire), open Settings, Sound.</p>
      </div>
      {shot("sounds.jpg", "The sound tiles: Rain, Window, Roof, Tent, Downpour, Storm, Ocean, Stream, Forest, Wind, Crickets, Campfire, Fireplace, Fan, White noise and Pink noise. The five tiles in the mix are lit.", "The tiles", "A lit tile is in the mix.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Your mix</h2>
        <p>Under the tiles, Your mix lists each sound that plays. Each sound has its own slider and a cross to take it out. The slider sets the level of that sound. Overall level sets the level of the whole mix. Keep the level low, soft enough that you can talk over it.</p>
        <p>Save this mix is at the foot of the card. It takes you to Mixes with the name box ready.</p>
      </div>
      {shot("levels.jpg", "Your mix lists Roof, Campfire, Ocean, Crickets and Brown noise. Each sound has its level and a cross to take it out. Overall level and Save this mix follow.", "Your mix", "A slider for each sound.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Mixes</h2>
        <p>At the top of Mixes, use Save what plays now. Type a name, such as Sunday rain, and tap Save. Your mixes show under Yours. Each mix has a cross to delete it.</p>
        <p>Under Ready made are nine mixes to start from: Rainy cabin, Summer night, Campfire, Storm at sea, Tent in the rain, Window seat, Shore at dawn, Deep focus and Soft hush.</p>
        <p>Tap a mix to play it. Hush Hour plays the mix and takes you back to Sounds. The mix that plays says Playing now, in moonlight.</p>
      </div>
      {shot("mixes.jpg", "Mixes. A box names and saves the mix that plays now. Yours has the line Mixes you save show here. Ready made follows: Rainy cabin, Summer night and Campfire.", "Mixes", "Save yours, or start from nine.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>The sleep timer</h2>
        <p>The chips under the dial set the timer. The choices are 15 minutes, 30 minutes, 45 minutes (the default), 1 hour, 1 hour 30, 2 hours, 2 hours 30 and All night. The chosen chip is blue with a small tick. The timer starts when you press play.</p>
        <p>Near the end, the sound fades out slowly. The default fade is 10 minutes. To pick 5 or 20 minutes, open Settings, Sleep timer.</p>
        <p>Why a timer by default? Steady sound helps most while you fall asleep. One study found that noise on all night took some dream sleep. All night is there if you want it.</p>

        <h2>More</h2>
        <p>The three dots at the top open More. More is a sheet from the foot of the screen. It names the sound that plays. It also has Save this mix and Add the widget.</p>
      </div>
      {shot("more.jpg", "The More sheet shows Hush Hour and what plays now. Save this mix and Add the widget follow.", "More", "Save, and the widget.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Dim the screen</h2>
        <p>Tap the moon at the top. The screen goes black and shows only the time, in dim grey. The brightness drops to the lowest level. To wake the screen, tap anywhere or press Back.</p>

        <h2>With the screen off</h2>
        <p>Sound keeps playing when the screen is off. The notification and the lock screen show what plays, with pause and stop. A call or an alarm pauses the sound. The sound comes back after the call or the alarm.</p>
        <p>If you take out the headphones, the sound pauses. The sound does not jump to the speaker. To turn this off, open Settings, Sound.</p>
        <p>To play under a podcast or audiobook, turn on Play along with other apps.</p>

        <h2>The widget</h2>
        <p>To add the widget, use one of these ways:</p>
        <ul>
          <li>Pick Add the widget in More.</li>
          <li>Open Settings, Widget.</li>
          <li>Touch and hold your home screen, pick Widgets, then pick Hush Hour.</li>
        </ul>
        <p>The widget shows the mix. One tap on the widget plays or pauses the mix. Tap its words to open the app.</p>
      </div>
      {shot("dim.jpg", "The dimmed screen is black. It shows only the time in dim grey.", "Dimmed", "Only the time, in dim grey.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar. It is a page of cards. Each row shows the choice that you set now. A row with an arrow opens its own small page. The arrow at the top left of that page takes you back.</p>
        <p>The widget and About have pages of their own. Privacy, Help and About are at the end.</p>
        <p><strong>New in 1.22:</strong> Icons and marks stay readable in dark mode on every phone.</p>
        <p><strong>New in 1.21:</strong> More apps is one row in Settings. It opens the list of our apps on its own page.</p>
        <p><strong>New in 1.20:</strong> A system restart no longer counts as an app crash. Your setup stays as it is.</p>
        <p><strong>New in 1.19:</strong> Results show right on the page, with no pop up messages. More apps lists all our apps.</p>
        <p><strong>New in 1.18:</strong> Settings choices open in a drawer, so pages are shorter.</p>
        <p><strong>New in 1.17:</strong> Language names fit. They do not break inside a word.</p>
        <p><strong>New in 1.14:</strong> Text sizes are simpler and easier to read.</p>
        <p><strong>New in 1.13:</strong> Page titles are smaller. More of each page fits on the screen.</p>
        <p><strong>New in 1.12:</strong> Settings is tidier. About and widgets have pages of their own. Privacy, Help and About are at the end.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Choose Follow the phone (Light by day, Dark at night), Light, Dark or Black. Black is true black for OLED screens and dark rooms. Hush Hour starts in Dark.</dd></div>
          <div><dt>Sleep timer</dt><dd>The time of the fade at the end: 5 minutes, 10 minutes (gentle) or 20 minutes (very slow). This row also says why the sound fades.</dd></div>
          <div><dt>Sound</dt><dd>Rare moments on or off. Keep it quiet, a soft ceiling on loudness. Pause when the headphones come out. Play along with other apps.</dd></div>
          <div><dt>Language</dt><dd>Pick the language of the app from the list, or choose Follow the phone. The choice is for Hush Hour only. The phone stays as it is.</dd></div>
          <div><dt>Widget</dt><dd>Opens a page where you add the widget. The widget plays and pauses the sound from your home screen.</dd></div>
          <div><dt>Privacy</dt><dd>Shows the promises as red ban chips. Shows every permission that the app holds, and why. Shows the privacy policy in full.</dd></div>
          <div><dt>Help and feedback</dt><dd>This guide, the report page, a note that Hush Hour is for rest and not for medical care, and the credits. The credits say where the recordings and the fonts come from.</dd></div>
          <div><dt>About</dt><dd>The last row. It opens a page with the version. The page also says where the app keeps your mixes and settings.</dd></div>
        </dl>
      </div>
      {shot("privacy.jpg", "Privacy in Settings shows red ban chips: No ads, No tracking, No analytics, No crash reports, No error reports, No account, No AI and No internet. Play in the background, Keep the phone awake and Internet denied by design follow. Each has its reason.", "Privacy", "Every promise and permission, once.")}
    </div>

    <div class="doc">
      <h2>Accessibility</h2>
      <p>Every control has a TalkBack label. TalkBack reads each sound tile as a switch that is on or off. Touch targets are at least 48 dp. Text grows with the font size of the phone.</p>
      <p>The tiles get wider as the text grows. At the biggest sizes, one tile fits across. Words keep a 7 to 1 contrast in every look.</p>
    </div>
""")

page("faq.html", "Questions", "Answers to common questions about Hush Hour, and what to try when something does not work.", """
    <div class="doc">
    <p class="lbl">Questions</p>
    <h1>Questions and fixes</h1>

    <h2>The sound stops after a while</h2>
    <p>First check the timer chips on Sounds. The default is 45 minutes. Pick All night to keep the sound on.</p>
    <p>If the sound stops before the timer ends, your phone can close apps to save battery. Open Android settings, Apps, Hush Hour, Battery, and choose Unrestricted. Some phones (Xiaomi, Huawei, Samsung) have their own extra battery lists. <a href="https://dontkillmyapp.com">dontkillmyapp.com</a> shows the steps for each phone.</p>

    <h2>It paused on its own</h2>
    <p>A call, an alarm or another app that plays sound pauses Hush Hour. It comes back after a call. If you take out the headphones, it also pauses. To change both, open Settings, Sound.</p>

    <h2>It is too loud or too quiet</h2>
    <p>Use the Overall level slider in Your mix on Sounds. Use the volume buttons of your phone. Keep it quiet sets a soft ceiling. If the phone is far away and you need more sound, turn it off in Settings, Sound.</p>

    <h2>Where did my mixes go?</h2>
    <p>Saved mixes are on Mixes, under Yours. Mixes is in the bar at the foot of the screen. Settings is the last item in that bar.</p>

    <h2>Can I hear the loop?</h2>
    <p>Each sound is a loop of 2 to 4 minutes. The loop joins without a seam. It starts at a new point every time. Its level drifts a little. So the sound is never the same twice. If you hear a click or a jump in one sound, report it with the name of the sound.</p>

    <h2>Does it use the internet or my data?</h2>
    <p>No. The app does not ask for internet access. Your settings and mixes stay on your phone. See the <a href="privacy.html">privacy policy</a>.</p>

    <h2>Is it safe in a baby's room?</h2>
    <p>Keep the phone across the room. Do not put it in the cot or by the cot. Keep the level low. Use the timer.</p>

    <h2>Is it a medical app?</h2>
    <p>No. Hush Hour is for rest and relaxation. It is not a medical device. It does not diagnose, treat, cure or prevent any medical condition. For sleep problems, talk to a doctor or other healthcare professional.</p>

    <h2>Where do the sounds come from?</h2>
    <p>The sounds are field recordings. They are free of rights (CC0) on Freesound. We picked the recordings and cut them for Hush Hour. We made the white, pink and brown noise for the app.</p>
    </div>
""")

page("report.html", "Report a bug", "How to report a Hush Hour bug or ask for a feature on GitHub.", f"""
    <div class="doc" style="max-width:none">
    <p class="lbl">Report</p>
    <h1>Report a bug or ask for a feature</h1>
    <p style="margin-top:16px">Did you find something broken, or do you have an idea? Tell us on GitHub. You only need a free GitHub account.</p>
    <div class="cards">
      <div class="card plate"><h2 class="h3">Bug report</h2><p>Something does not work, sounds wrong or crashes.</p><a class="key filled" href="{REPO}/issues/new?template=bug_report.yml">Report a bug</a></div>
      <div class="card plate"><h2 class="h3">Feature request</h2><p>Tell us about a sound, a mix or anything else that you want Hush Hour to do.</p><a class="key tonal" href="{REPO}/issues/new?template=feature_request.yml">Ask for a feature</a></div>
    </div>
    </div>
    <div class="doc">
    <h2>Before you write</h2>
    <ul>
      <li>Search the <a href="{REPO}/issues">open issues</a> first. If your issue is there, add a thumbs up or a comment.</li>
      <li>Read the <a href="faq.html">questions and fixes</a> page.</li>
      <li>Write one problem in each report. Then we can fix it faster.</li>
    </ul>

    <h2>What helps</h2>
    <dl class="rows plate">
      <div><dt>App version</dt><dd>Open Settings, About (the last row). Or open Android settings, Apps, Hush Hour.</dd></div>
      <div><dt>Phone model and Android version</dt><dd>Open Android settings, About phone.</dd></div>
      <div><dt>Which screen or sound</dt><dd>Sounds, a sound by name, the timer, Your mix, Mixes, More, Settings, the notification or the widget.</dd></div>
      <div><dt>Steps</dt><dd>Say what you did. Write one step on each line. Then we can do the same.</dd></div>
      <div><dt>Expected and actual</dt><dd>Say what you expected. Say what happened.</dd></div>
      <div><dt>A picture or a recording</dt><dd>Add a screenshot or a short screen recording. Drag it into the form.</dd></div>
    </dl>
    <p style="margin-top:16px">Issues on GitHub are public. Before you attach a screenshot, crop or cover anything private.</p>

    <h2>Other ways</h2>
    <p>If you do not want to use GitHub, write to <span class="mail">support@zanoski.com</span> (<a href="mailto:support@zanoski.com">write an email</a>).</p>
    </div>
""")

# Legal text and the changelog moved here from hushhour.zanoski.com (2026-12-07); the bodies live in src/.
SRC = Path(__file__).parent / "src"
page("privacy.html", "Privacy policy", "Hush Hour keeps your settings and mixes on your phone and sends nothing anywhere.", "\n    " + (SRC / "privacy.html").read_text().replace("<div class=\"doc\">", "<div class=\"doc\">", 1))
page("terms.html", "Terms and conditions", "The terms for using White Noise &amp; Sleep: Hush Hour.", "\n    " + (SRC / "terms.html").read_text())
page("changelog.html", "What is new", "Every version of Hush Hour, newest first.", "\n    " + (SRC / "changelog.html").read_text())
