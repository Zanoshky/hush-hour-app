#!/usr/bin/env python3
"""Build the guide pages in docs/ from the bodies below. Run it after each edit. Then commit docs/. It fails on any dash.

The look is the Zanoshky Standard, the same as the Hush Hour app. docs/tokens.css is a copy of the house
tokens. Do not edit it here. docs/style.css has the own parts of the guide. The build puts both files in
each page, so no stylesheet delays the first paint. Every screenshot in docs/img is a real capture of the app."""
import json
import re
from pathlib import Path

D = Path(__file__).parent / "docs"
REPO = "https://github.com/Zanoshky/hush-hour-app"
PLAY = "https://play.google.com/store/apps/details?id=com.zanoshky.hushhour&amp;referrer=utm_source%3Dguide%26utm_medium%3Ddocs%26utm_campaign%3Dhush-hour-2026-11"
BASE = "https://zanoshky.github.io/hush-hour-app/"
PLAY_URL = "https://play.google.com/store/apps/details?id=com.zanoshky.hushhour"
OG_IMAGE = BASE + "img/home-playing.jpg"
PAGES = []
NAV = [("index.html", "Home"), ("guide.html", "Guide"), ("faq.html", "Questions"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("changelog.html", "What's new"), ("report.html", "Report a bug")]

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


def page(name, title, desc, body, full_title=None, jsonld=""):
    full_title = full_title or f"{title} · Hush Hour user guide"
    PAGES.append(name)
    for bad in ("\u2014", "\u2013", " - "):
        if bad in body:
            raise SystemExit(f"{name}: dash {bad!r} in copy")
    nav = "".join(f'<a class="hide-s" href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in NAV)
    foot = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == name else ""}>{t}</a>' for h, t in
                   [("index.html", "Home"), ("guide.html", "User guide"), ("faq.html", "Questions"), ("cookbook.html", "Cookbook"), ("runbook.html", "Runbook"), ("changelog.html", "What's new"),
                    ("report.html", "Report a bug"), ("privacy.html", "Privacy"), ("terms.html", "Terms")])
    html = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{full_title}</title>
<meta name="description" content="{desc}">
<link rel="canonical" href="{BASE}{"" if name == "index.html" else name}">
<meta name="theme-color" content="#f6f7f9" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#000000" media="(prefers-color-scheme: dark)">
<meta property="og:title" content="{full_title}">
<meta property="og:description" content="{desc}">
<meta property="og:url" content="{BASE}{"" if name == "index.html" else name}">
<meta property="og:type" content="website">
<meta property="og:image" content="{OG_IMAGE}">{jsonld}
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


LD = """
<script type="application/ld+json">""" + json.dumps({
    "@context": "https://schema.org", "@type": "SoftwareApplication", "name": "Hush Hour",
    "operatingSystem": "Android 10 or later", "applicationCategory": "LifestyleApplication",
    "description": "A white noise and sleep sound app for Android with real recordings. Free, with an optional one time Pro. No ads. It works offline.",
    "url": PLAY_URL,
    "offers": {"@type": "Offer", "price": "0", "priceCurrency": "EUR", "description": "Free. An optional one time Pro purchase unlocks more sounds."},
    "publisher": {"@type": "Person", "name": "Marko Zanoški", "url": "https://zanoski.com"}}, ensure_ascii=False) + "</script>"

page("index.html", "Home", "Hush Hour is a free white noise and sleep sound app for Android 10 and up. Real recordings, a sleep timer with fade, no ads, works offline.", f"""
    <p class="lbl">User guide</p>
    <h1>Hush Hour</h1>
    <p class="lede">Hush Hour is a white noise and sleep sound app for Android 10 and up. It is for people who sleep, rest or read with steady sound. It is free, with an optional one time Pro. It has no ads and it works fully offline. <a href="{PLAY}">Get it on Google Play</a>.</p>
    <p class="lede">Hush Hour plays real recordings of rain, sea, stream, forest, wind, crickets and fire. It also plays white, pink and brown noise. Mix the sounds your way.</p>
    <p class="lede">A sleep timer fades the sound out. Free with six steady sounds, two at a time. Pro is one payment for all 17 sounds, up to 8 at once and saved mixes. No ads. It works offline.</p>
    <div class="keys">
      <a class="key filled" href="guide.html">Read the guide</a>
      <a class="key tonal" href="cookbook.html">Cookbook</a>
      <a class="key tonal" href="report.html">Report a bug or ask for a feature</a>
    </div>
    <div class="doc plate" style="margin-top:28px;padding:18px 22px">
      <h2 class="h3">Version and status</h2>
      <p>The latest version is <strong>1.32 (build 54)</strong>. It is on Google Play now, for everyone. Nothing in this guide is "in the next update".</p>
      <p>Hush Hour is free, with an optional Pro. We still read bug reports. <a href="changelog.html">What's new</a> lists every version.</p>
    </div>
    <ul class="shots">
      <li>{shot("home-playing.jpg", "Sounds when a sound plays. The screen shows the time, the sleep timer dial with 45 minutes left and Silent by 11:15 PM, the pause key, the mix name and the timer chips. The bar at the foot has Sounds, Mixes and Settings.", "Sounds", "The dial, play and the timer.", lazy=False)}</li>
      <li>{shot("sounds.jpg", "The sound tiles on Sounds: Rain, Window, Roof, Tent, Downpour, Storm, Ocean, Stream, Forest, Wind, Crickets, Campfire, Fireplace, Fan, White noise and Pink noise. The five tiles in the mix are lit.", "The sounds", "Tap a tile to add it.")}</li>
      <li>{shot("mixes.jpg", "Mixes. A box names and saves the mix that plays now. Your own mixes show next. Ready made mixes follow, such as Rainy cabin, Summer night and Campfire.", "Mixes", "Your mixes and nine ready made mixes.")}</li>
      <li>{shot("settings.jpg", "Settings shows cards of rows. Look has Look and Language. Sleep and sound has How Hush Hour works, Sleep timer, Sound and Widget. Pro follows. Each row shows what is set now.", "Settings", "The last item in the bar.")}</li>
    </ul>
""", full_title="Hush Hour: white noise and sleep sounds for Android", jsonld=LD)

page("guide.html", "Guide", "How to use Hush Hour: Sounds, Mixes and Settings, the sleep timer, More, the dim screen and the widget.", f"""
    <p class="lbl">Guide</p>
    <h1>How Hush Hour works</h1>

    <div class="with-shot">
      <div class="doc">
        <h2>Start in one tap</h2>
        <p>Hush Hour opens on Sounds. Press the round play key under the dial. The first time, soft rain plays. If you had Hush Hour before it was free and never changed the mix, it is rain on the roof.</p>
        <p>The dial shows the state: Ready, Playing, Time left, Fading out or All night. It shows the time that remains. It shows the clock time when the sound goes silent. The line under the dial names the sound that plays.</p>
        <p>If you pause, the timer keeps its time. The dial shows the time that is left, and the notification says the same. Play carries on with it.</p>

        <h2>Three sections in the bar</h2>
        <p>The bar at the foot of the screen has three sections: Sounds, Mixes and Settings. A blue pill shows the section that is open. Tap another section to switch. The section opens at its top. Tap the open section to scroll back to its top. On Mixes or Settings, Back takes you to Sounds.</p>
        <p>At the top right, every section has two keys. The moon dims the screen. The three dots open More.</p>
      </div>
      {shot("home-playing.jpg", "Sounds when a sound plays. The screen shows the time, the sleep timer dial with 45 minutes left and Silent by 11:15 PM, the pause key, the mix name and the timer chips. The bar at the foot has Sounds, Mixes and Settings.", "Sounds", "The dial, play and the timer chips.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Sounds</h2>
        <p>Scroll down on Sounds to the sound tiles. Tap a tile to add its sound to the mix. Tap the tile again to take the sound out. A tile that plays is lit in moonlight. A bar along its foot shows its level. Without Pro you can play two sounds at once. With Pro you can play up to eight. Rain, Ocean, Fan and white, pink and brown noise are free. The other tiles have a padlock and open Pro.</p>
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
        <p>Save this mix is at the foot of the card. It takes you to Mixes with the name box ready. Saving a mix is part of Pro.</p>
      </div>
      {shot("levels.jpg", "Your mix lists Roof, Campfire, Ocean, Crickets and Brown noise. Each sound has its level and a cross to take it out. Overall level and Save this mix follow.", "Your mix", "A slider for each sound.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Mixes</h2>
        <p>At the top of Mixes, use Save what plays now. Type a name, such as Sunday rain, and tap Save. Your mixes show under Yours. Each mix has a cross to delete it.</p>
        <p>Under Ready made are nine mixes to start from: Rainy cabin, Summer night, Campfire, Storm at sea, Tent in the rain, Window seat, Shore at dawn, Deep focus and Soft hush.</p>
        <p>Tap a mix to play it. Hush Hour plays the mix and takes you back to Sounds. The mix that plays says Playing now, in moonlight. A mix with Pro sounds in it opens Pro when you do not have Pro.</p>
      </div>
      {shot("mixes.jpg", "Mixes. A box names and saves the mix that plays now. Yours has the line Mixes you save show here. Ready made follows: Rainy cabin, Summer night and Campfire.", "Mixes", "Save yours, or start from nine.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>The sleep timer</h2>
        <p>The chips under the dial set the timer. The choices are 15 minutes, 30 minutes, 45 minutes (the default), 1 hour, 1 hour 30, 2 hours, 2 hours 30 and All night. The chosen chip is blue with a small tick. The timer starts when you press play. Tap the chip that is chosen again to start that time new.</p>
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
        <p>If you take out the headphones, the sound pauses. The sound does not jump to the speaker. To turn this off, open Settings, Sound, and switch Pause if unplugged off.</p>
        <p>To play under a podcast or audiobook, turn on Play with other apps. Both switches work at once, also while a sound plays.</p>

        <h2>The widget</h2>
        <p>To add the widget, use one of these ways:</p>
        <ul>
          <li>Pick Add the widget in More.</li>
          <li>Open Settings, Widget.</li>
          <li>Touch and hold your home screen, pick Widgets, then pick Hush Hour.</li>
        </ul>
        <p>The widget shows the mix. One tap on the widget plays or pauses the mix. Tap its words to open the app.</p>

        <h2>Updates</h2>
        <p>Google Play can offer a new version while you use the app. Hush Hour then shows a note, A new version of Hush Hour is ready, with a Restart key. The note shows only while no sound plays. Restart does nothing while a sound plays. Your mixes and settings stay as they are.</p>
        <p>The morning after a sleep timer ran to its end, Google Play may ask you for a review. Hush Hour never asks at night or while a sound plays.</p>
      </div>
      {shot("dim.jpg", "The dimmed screen is black. It shows only the time in dim grey.", "Dimmed", "Only the time, in dim grey.")}
    </div>

    <div class="with-shot">
      <div class="doc">
        <h2>Settings</h2>
        <p>Settings is the last item in the bar. It is a page of cards. Each row shows the choice that you set now. A row with an arrow opens its own small page or a drawer. The arrow at the top left of a page takes you back.</p>
        <p>The groups, from the top: Look, Sleep and sound, Pro, More apps, Privacy, Help and About. The Look row and the Sleep timer row open a drawer from the foot of the screen. The other rows open a page.</p>
        <p><strong>Version 1.32 (build 54) is the latest. It is on Google Play now.</strong> Every item below is in that version. The list shows the last versions, newest first.</p>
        <p><strong>New in 1.32:</strong> A new install starts with soft rain, so the first press on play makes sound. The dial and the notification show the same time after a pause. Pause if unplugged and Play with other apps work at once while a sound plays. The Pro page keeps its place when Google Play answers. One empty answer from Google Play no longer takes Pro away. A fix for the Language page on phones set to Portuguese (Brazil).</p>
        <p><strong>New in 1.28 to 1.31:</strong> A new light look in clear blue and white. The sleep timer chips stand under the blue card. Settings rows have a title and one short line.</p>
        <p><strong>New in 1.27:</strong> Share debug bundle, in Help. Credits are a list of bullets.</p>
        <p><strong>New in 1.26:</strong> Settings has a question line that opens its answer. How Hush Hour works shows the timer and the fade in a moving picture. Look and the fade open a drawer with pictures.</p>
        <p><strong>New in 1.23 to 1.25:</strong> Hush Hour is free, with six sounds, two at a time. Pro is one payment. Earlier installs keep every sound.</p>
        <p><strong>New in 1.22:</strong> Icons and marks stay readable in dark mode on every phone.</p>
        <p><strong>New in 1.21:</strong> More apps is one row in Settings. It opens the list of our apps on its own page.</p>
        <p><strong>New in 1.20:</strong> A system restart no longer counts as an app crash. Your setup stays as it is.</p>
        <p><strong>New in 1.19:</strong> Results show right on the page, with no pop up messages. More apps lists all our apps.</p>
        <p><strong>New in 1.18:</strong> Settings choices open in a drawer, so pages are shorter.</p>
        <dl class="rows plate">
          <div><dt>Look</dt><dd>Opens a drawer with pictures. Choose Follow the phone (Light by day, Dark at night), Light, Dark or Black. Black is true black for OLED screens and dark rooms. A new install follows the phone. If you updated from an old version that never saved a look, Hush Hour stays in Dark until you pick one.</dd></div>
          <div><dt>Language</dt><dd>Pick the language of the app from the list, or choose Follow the phone. The choice is for Hush Hour only. The phone stays as it is. The same choice is in Android settings, Apps, Hush Hour, Language.</dd></div>
          <div><dt>How Hush Hour works</dt><dd>A moving picture of the timer and the fade. The sounds play at one level, the level falls slowly over the last minutes, then the sound stops by itself. A question on the page says why the sound fades.</dd></div>
          <div><dt>Sleep timer</dt><dd>Opens a drawer. Pick how long the fade at the end takes: 5 minutes, 10 minutes, gentle (the default) or 20 minutes, very slow. The timer chips on Sounds set the time of the timer itself.</dd></div>
          <div><dt>Sound</dt><dd>The row says how many of the four switches are on. The page has Rare moments, Keep it quiet (a soft ceiling on loudness), Pause if unplugged and Play with other apps. A note, Good to know, asks you to keep the phone a little away from your head.</dd></div>
          <div><dt>Widget</dt><dd>Opens a page where you add the widget. The widget plays and pauses the sound from your home screen.</dd></div>
          <div><dt>Pro</dt><dd>The row says See what Pro adds, or Unlocked. Thank you. The page has Get Pro, what you get, what stays free, Restore purchase and who pays. Pro is one payment on Google Play.</dd></div>
          <div><dt>More apps</dt><dd>Opens a page with the other apps by Zanoshky.</dd></div>
          <div><dt>Privacy</dt><dd>Shows the promises as red ban chips. Shows the three permissions that the app holds, and why: play in the background, keep the phone awake and Google Play purchases. It also says that the internet is denied by design.</dd></div>
          <div><dt>Help</dt><dd>Three rows that open in your browser: User guide, Report a bug or idea, and Privacy policy. Under them, a question says what is in the debug bundle. Share debug bundle makes one file for a bug report, with no names, titles or typed text in it.</dd></div>
          <div><dt>About Hush Hour</dt><dd>The last row. It shows the version. It opens a page with Your data and Credits. Your data says where the app keeps your mixes and settings. It also says that Hush Hour is for rest and not for medical care. Credits say where the recordings and the fonts come from.</dd></div>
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

    <h2>Which version is the latest? Is the app still updated?</h2>
    <p>The latest version is 1.32 (build 54). It is on Google Play now. No newer version waits for release. Hush Hour is free, with an optional Pro. <a href="changelog.html">What's new</a> lists every version. For a fix, see the <a href="runbook.html">runbook</a>. For short how to steps, see the <a href="cookbook.html">cookbook</a>.</p>

    <h2>The sound stops after a while</h2>
    <p>First check the timer chips on Sounds. The default is 45 minutes. Pick All night to keep the sound on.</p>
    <p>If the sound stops before the timer ends, your phone can close apps to save battery. Open Android settings, Apps, Hush Hour, Battery, and choose Unrestricted. Some phones (Xiaomi, Huawei, Samsung) have their own extra battery lists. <a href="https://dontkillmyapp.com">dontkillmyapp.com</a> shows the steps for each phone.</p>

    <h2>It paused on its own</h2>
    <p>A call, an alarm or another app that plays sound pauses Hush Hour. It comes back after a call. If you take out the headphones, it also pauses. To change both, open Settings, Sound: Pause if unplugged and Play with other apps. A change works at once, also while a sound plays.</p>

    <h2>It is too loud or too quiet</h2>
    <p>Use the Overall level slider in Your mix on Sounds. Use the volume buttons of your phone. Keep it quiet sets a soft ceiling. If the phone is far away and you need more sound, turn it off in Settings, Sound.</p>

    <h2>I paused. Why does the dial show less than I picked?</h2>
    <p>The timer keeps its time while you pause. The dial and the notification show the time that is left, and play carries on with it. To start the full time again, tap the chosen timer chip on Sounds.</p>

    <h2>Where did my mixes go?</h2>
    <p>Saved mixes are on Mixes, under Yours. Mixes is in the bar at the foot of the screen. Settings is the last item in that bar.</p>

    <h2>Can I hear the loop?</h2>
    <p>Each sound is a loop of 2 to 4 minutes. The loop joins without a seam. It starts at a new point every time. Its level drifts a little. So the sound is never the same twice. If you hear a click or a jump in one sound, report it with the name of the sound.</p>

    <h2>Is Hush Hour free?</h2>
    <p>Yes. Rain, Ocean, Fan and white, pink and brown noise are free for good, two at a time, with the sleep timer, every look and the widget. There are no ads.</p>

    <h2>What does Pro add?</h2>
    <p>Pro adds the other 11 sounds, mixes of up to 8 sounds and saving your own mixes. Pro is one payment on Google Play. There is no subscription and no account. A tile with a padlock opens Pro. You also find Pro in Settings.</p>

    <h2>I bought Hush Hour before it was free. Do I pay again?</h2>
    <p>No. If you installed Hush Hour before 20 December 2026 at 20:00 Vienna time, every sound is yours on that phone with nothing to pay. Settings shows Included with your copy. If you install it again or move to a new phone, write to <span class="mail">support@zanoski.com</span> and we send you a code for Pro.</p>

    <h2>How do I change the language?</h2>
    <p>Open Settings, Language. Tap a language, or tap Follow the phone. You can also use Android settings, Apps, Hush Hour, Language.</p>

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
      <div><dt>App version</dt><dd>Open Settings. The last row, About Hush Hour, shows the version. Or open Android settings, Apps, Hush Hour.</dd></div>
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

page("cookbook.html", "Cookbook", "Short recipes for Hush Hour. Each takes a few taps. Every name is the name in the app.", """
    <div class="doc">
    <p class="lbl">Cookbook</p>
    <h1>Cookbook</h1>
    <p class="lede">Short recipes for Hush Hour. Each takes a few taps. Names in bold are the names that you see in the app.</p>

    <h2>Play a sound and sleep</h2>
    <ol>
      <li>Open Hush Hour. You are on <strong>Sounds</strong>.</li>
      <li>Press the round <strong>Play</strong> key under the dial. Soft rain plays.</li>
      <li>Check the timer chips. The default is <strong>45 min</strong>.</li>
    </ol>
    <p>The sound fades out near the end of the timer. The dial shows <strong>Silent by</strong> and the clock time.</p>

    <h2>Build your own mix</h2>
    <ol>
      <li>On <strong>Sounds</strong>, scroll to the sound tiles. Tap a tile to add the sound. A lit tile is in the mix.</li>
      <li>Under <strong>Your mix</strong>, move the slider of each sound. Move <strong>Overall level</strong> for the whole mix.</li>
    </ol>
    <p>With Pro, a mix holds up to 8 sounds. At the limit, Hush Hour says to take one out first. Without Pro, a mix holds 2 sounds, and a third opens Pro. Tap the cross by a sound to take it out.</p>

    <h2>Save a mix</h2>
    <ol>
      <li>Add the sounds that you want on <strong>Sounds</strong>.</li>
      <li>Tap <strong>Save this mix</strong> at the foot of <strong>Your mix</strong>. Or open <strong>Mixes</strong>.</li>
      <li>In the box, type a name, such as Sunday rain. Tap <strong>Save</strong>.</li>
    </ol>
    <p>The mix shows under <strong>Yours</strong>. To delete it, tap the cross on its card. Saving a mix is part of Pro.</p>

    <h2>Get Pro</h2>
    <ol>
      <li>Open <strong>Settings</strong>. Tap <strong>See what Pro adds</strong>.</li>
      <li>Tap <strong>Get Pro</strong> and pay in the Google Play sheet.</li>
    </ol>
    <p>Every sound opens at once. A tile with a padlock opens the same sheet.</p>

    <h2>Start from a ready made mix</h2>
    <ol>
      <li>Open <strong>Mixes</strong>.</li>
      <li>Under <strong>Ready made</strong>, tap a mix, such as <strong>Rainy cabin</strong> or <strong>Soft hush</strong>.</li>
    </ol>
    <p>The mix plays and you return to <strong>Sounds</strong>. The card says <strong>Playing now</strong>.</p>

    <h2>Play all night, with no timer</h2>
    <ol>
      <li>On <strong>Sounds</strong>, tap the chip <strong>All night</strong>.</li>
      <li>Press <strong>Play</strong>.</li>
    </ol>
    <p>The dial says <strong>All night</strong>. The sound plays until you stop it.</p>

    <h2>Change how long the fade is</h2>
    <ol>
      <li>Open <strong>Settings</strong>.</li>
      <li>Tap <strong>Sleep timer</strong>. A drawer opens.</li>
      <li>Pick <strong>5 minutes</strong>, <strong>10 minutes, gentle</strong> or <strong>20 minutes, very slow</strong>.</li>
    </ol>

    <h2>Dim the screen</h2>
    <ol>
      <li>Tap the moon at the top right. The label is <strong>Dim the screen</strong>.</li>
      <li>To wake the screen, tap anywhere.</li>
    </ol>

    <h2>Keep the sound quiet, or allow full volume</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Sound</strong>.</li>
      <li>Switch <strong>Keep it quiet</strong> on or off.</li>
    </ol>
    <p>You can also tap the line under <strong>Overall level</strong> on <strong>Sounds</strong> to allow full volume.</p>

    <h2>Turn off thunder, the owl and the log pops</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Sound</strong>.</li>
      <li>Switch <strong>Rare moments</strong> off.</li>
    </ol>

    <h2>Play under a podcast or an audiobook</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Sound</strong>.</li>
      <li>Switch <strong>Play with other apps</strong> on.</li>
    </ol>

    <h2>Keep the sound when the headphones come out</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Sound</strong>.</li>
      <li>Switch <strong>Pause if unplugged</strong> off.</li>
    </ol>

    <h2>Change the look</h2>
    <ol>
      <li>Open <strong>Settings</strong>.</li>
      <li>Tap <strong>Look</strong>. A drawer opens.</li>
      <li>Pick <strong>Follow the phone</strong>, <strong>Light</strong>, <strong>Dark</strong> or <strong>Black</strong>.</li>
    </ol>

    <h2>Change the language</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Language</strong>.</li>
      <li>Tap a language, or tap <strong>Follow the phone</strong>.</li>
    </ol>
    <p>The choice is for Hush Hour only. The phone stays as it is.</p>

    <h2>Add the widget</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Widget</strong>.</li>
      <li>Tap the widget card, then confirm on your home screen.</li>
    </ol>
    <p>If your launcher cannot add it from the app, the page shows the manual way: touch and hold your home screen, pick Widgets, then Hush Hour. A tap on the widget plays or pauses.</p>

    <h2>Check what the app can do on your phone</h2>
    <ol>
      <li>Open <strong>Settings</strong>, then <strong>Privacy</strong>.</li>
      <li>Read <strong>Promises</strong> and <strong>Permissions</strong>.</li>
    </ol>
    <p>The page lists <strong>Play in the background</strong>, <strong>Keep the phone awake</strong> and <strong>Google Play purchases</strong>. It also says <strong>Internet: denied by design</strong>.</p>

    <h2>Find the version and the credits</h2>
    <ol>
      <li>Open <strong>Settings</strong>.</li>
      <li>Tap the last row, <strong>About Hush Hour</strong>. The row shows the version.</li>
    </ol>
    <p>The page has <strong>Your data</strong> and <strong>Credits</strong>.</p>

    <h2>Pause and carry on</h2>
    <ol>
      <li>Press <strong>Pause</strong> while the timer runs.</li>
      <li>Press <strong>Play</strong> later.</li>
    </ol>
    <p>The dial shows the time that is left, and the sound carries on with it. To start the full time again, tap the chosen timer chip.</p>

    <h2>Restore Pro on a new phone</h2>
    <ol>
      <li>Sign in to the same Google account in Google Play.</li>
      <li>Open <strong>Settings</strong>. Tap <strong>See what Pro adds</strong>, then <strong>Restore purchase</strong>.</li>
    </ol>

    <h2>See how the timer and the fade work</h2>
    <ol>
      <li>Open <strong>Settings</strong>.</li>
      <li>Tap <strong>How Hush Hour works</strong>. A moving picture shows the timer and the fade.</li>
    </ol>

    <h2>Share a debug bundle</h2>
    <ol>
      <li>Open <strong>Settings</strong>. Under <strong>Help</strong>, tap <strong>Share debug bundle</strong>.</li>
      <li>Pick an app to send the file with, or attach it to your report.</li>
    </ol>
    <p>The file holds the app version, the phone model, which settings are on and the last events. It holds no names, titles or typed text.</p>

    <h2>Report a bug</h2>
    <ol>
      <li>Open <strong>Settings</strong>. Under <strong>Help</strong>, tap <strong>Report a bug or idea</strong>.</li>
      <li>Your browser opens the <a href="report.html">report page</a>. Follow the steps there.</li>
    </ol>
    </div>
""")

page("runbook.html", "Runbook", "When something goes wrong in Hush Hour: the sign, the cause and the taps that fix it.", """
    <div class="doc">
    <p class="lbl">Runbook</p>
    <h1>Runbook</h1>
    <p class="lede">Something is wrong? Find the sign, read the cause and follow the taps. This page is for the latest version of Hush Hour on Google Play.</p>

    <h2>The sound stops in the night</h2>
    <dl class="rows plate">
      <div><dt>Cause 1: the timer ended</dt><dd>The default timer is 45 minutes. The sound fades out near its end.</dd></div>
      <div><dt>Fix 1</dt><dd>On <strong>Sounds</strong>, tap the chip <strong>All night</strong>, then press <strong>Play</strong>.</dd></div>
      <div><dt>Cause 2: the phone closed the app to save battery</dt><dd>This is common on Xiaomi, Huawei and Samsung phones.</dd></div>
      <div><dt>Fix 2</dt><dd>Open Android settings, Apps, Hush Hour, Battery. Choose Unrestricted. <a href="https://dontkillmyapp.com">dontkillmyapp.com</a> has the steps for each phone.</dd></div>
    </dl>

    <h2>The sound paused on its own</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>A call, an alarm or another app that plays sound pauses Hush Hour. Taking out the headphones also pauses it.</dd></div>
      <div><dt>Fix</dt><dd>Press <strong>Play</strong> again. To keep the sound when the headphones come out, open <strong>Settings</strong>, <strong>Sound</strong> and switch <strong>Pause if unplugged</strong> off.</dd></div>
    </dl>

    <h2>The sound stops when I play a podcast</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>Another app took the sound, and Hush Hour gave way.</dd></div>
      <div><dt>Fix</dt><dd>Open <strong>Settings</strong>, <strong>Sound</strong>. Switch <strong>Play with other apps</strong> on. Then press <strong>Play</strong>.</dd></div>
    </dl>

    <h2>The dial shows less time than I picked</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>You paused. The timer keeps counting while you pause. The dial and the notification show the time that is left, and play carries on with it.</dd></div>
      <div><dt>Fix</dt><dd>Tap the chosen timer chip on <strong>Sounds</strong>. The timer starts new with the full time.</dd></div>
    </dl>

    <h2>It is too quiet or too loud</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd><strong>Keep it quiet</strong> holds the loudest part back. The levels may also be low.</dd></div>
      <div><dt>Fix</dt><dd>Move <strong>Overall level</strong> and the sliders in <strong>Your mix</strong>. Use the volume keys of the phone. To allow full volume, open <strong>Settings</strong>, <strong>Sound</strong> and switch <strong>Keep it quiet</strong> off.</dd></div>
    </dl>

    <h2>A sound tile will not turn on</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>With Pro, a mix holds up to 8 sounds, and at the limit Hush Hour says A mix holds up to 8 sounds. Take one out first. Without Pro, a mix holds 2 sounds, and a tile with a padlock is part of Pro. Both open the Pro sheet instead.</dd></div>
      <div><dt>Fix</dt><dd>Tap the cross by a sound in <strong>Your mix</strong>. Then tap the tile that you want. Or get Pro.</dd></div>
    </dl>

    <h2>I cannot save a mix</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>No sound plays, or the name box is empty.</dd></div>
      <div><dt>Fix</dt><dd>Add a sound on <strong>Sounds</strong> first. Open <strong>Mixes</strong>, type a name and tap <strong>Save</strong>.</dd></div>
    </dl>

    <h2>My saved mixes are gone</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>Mixes live on the phone, in the private storage of Hush Hour. Clearing the app data or removing the app removes them. A phone backup can bring them back when you restore it or move to a new phone.</dd></div>
      <div><dt>Fix</dt><dd>Open <strong>Mixes</strong> and check <strong>Yours</strong>. If they are gone, save them again. Do not clear the app data in Android settings if you want to keep them.</dd></div>
    </dl>

    <h2>The widget is missing or does nothing</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>Some launchers cannot add a widget from an app. The widget also says Pick a sound in the app when no sound is chosen.</dd></div>
      <div><dt>Fix</dt><dd>Open <strong>Settings</strong>, <strong>Widget</strong>. Or touch and hold your home screen, pick Widgets, then Hush Hour. Pick a sound in the app first.</dd></div>
    </dl>

    <h2>The screen stays bright or will not wake</h2>
    <dl class="rows plate">
      <div><dt>Fix</dt><dd>To dim, tap the moon (<strong>Dim the screen</strong>). To wake, tap anywhere. The screen shows only the time while dimmed.</dd></div>
    </dl>

    <h2>The app is in the wrong language</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>The app follows the phone. If the phone uses a language that Hush Hour does not have, the app shows English.</dd></div>
      <div><dt>Fix</dt><dd>Open <strong>Settings</strong>, <strong>Language</strong> and tap the language that you want.</dd></div>
    </dl>

    <h2>The look is Dark and I want Light</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>You updated from an old version that never saved a look. Hush Hour stays in Dark until you pick one. A new install follows the phone.</dd></div>
      <div><dt>Fix</dt><dd>Open <strong>Settings</strong>, <strong>Look</strong>. Pick <strong>Follow the phone</strong> or <strong>Light</strong>.</dd></div>
    </dl>

    <h2>A note asks me to restart</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>Google Play has a new version. The note A new version of Hush Hour is ready shows only while no sound plays.</dd></div>
      <div><dt>Fix</dt><dd>Stop the sound. Tap <strong>Restart</strong>. Your mixes and settings stay.</dd></div>
    </dl>

    <h2>The app will not install, or it is missing from Play</h2>
    <dl class="rows plate">
      <div><dt>Cause</dt><dd>Hush Hour needs Android 10 or newer. It supports phones and tablets only, not Android TV.</dd></div>
      <div><dt>Fix</dt><dd>Check the Android version in Android settings, About phone. Search for Hush Hour by its Play title, White Noise &amp; Sleep: Hush Hour.</dd></div>
    </dl>

    <h2>Purchase and refund</h2>
    <dl class="rows plate">
      <div><dt>What you pay</dt><dd>Nothing for the app. Pro is one payment on Google Play. There is no subscription and no account.</dd></div>
      <div><dt>I bought Pro on another phone</dt><dd>Sign in to the same Google account in Google Play. Install Hush Hour again. Open Settings, tap See what Pro adds, then Restore purchase. You do not pay again. If you had Hush Hour before it was free, write to us for a code.</dd></div>
      <div><dt>I want a refund</dt><dd>Google Play handles refunds under its own rules. Ask Google Play first. If you are not sure what to do, write to <span class="mail">support@zanoski.com</span> (<a href="mailto:support@zanoski.com">write an email</a>).</dd></div>
    </dl>

    <h2>I hear a click or a jump in one sound</h2>
    <dl class="rows plate">
      <div><dt>Fix</dt><dd>Report it with the name of the sound and your phone model. Use the <a href="report.html">report page</a>. Turning that sound off in <strong>Your mix</strong> stops it for now.</dd></div>
    </dl>

    <h2>The app crashes or looks wrong</h2>
    <dl class="rows plate">
      <div><dt>Fix</dt><dd>Check that you have the latest version, 1.32 (build 54), in Google Play. Restart the phone. If it still fails, open <strong>Settings</strong>, tap <strong>Share debug bundle</strong> under <strong>Help</strong> and attach the file when you <a href="report.html">report a bug</a>. Add the version, the phone model, the Android version and the steps.</dd></div>
    </dl>
    </div>
""")

# Legal text and the changelog moved here from hushhour.zanoski.com (2026-12-07); the bodies live in src/.
SRC = Path(__file__).parent / "src"
page("privacy.html", "Privacy policy", "Hush Hour keeps your settings and mixes on your phone and sends nothing anywhere.", "\n    " + (SRC / "privacy.html").read_text().replace("<div class=\"doc\">", "<div class=\"doc\">", 1))
page("terms.html", "Terms and conditions", "The terms for using White Noise &amp; Sleep: Hush Hour.", "\n    " + (SRC / "terms.html").read_text())
page("changelog.html", "What is new", "Every version of Hush Hour, newest first.", "\n    " + (SRC / "changelog.html").read_text())

(D / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + "".join(f"  <url><loc>{BASE}{'' if n == 'index.html' else n}</loc></url>\n" for n in PAGES) + "</urlset>\n")
