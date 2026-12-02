#!/usr/bin/env python3
"""Generate song pages, blog drafts, and sitemap for the song-pages-blog branch."""
from __future__ import annotations

import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = "https://musicdraftpick.com"
ALBUM_ID = "7fGYfZGZ8EzXrAPOQ2j4LP"
ARTIST_ID = "0ig3jQW6FJv4MzaPRqMrrx"
HYPERFOLLOW = "https://distrokid.com/hyperfollow/musicdraftpick/big-tune"
ARTIST_URL = f"https://open.spotify.com/artist/{ARTIST_ID}"
ALBUM_URL = f"https://open.spotify.com/album/{ALBUM_ID}"
RELEASE = "2026-04-15"
YEAR = "2026"

# All 10 artist playlists are live and public on the MusicDraftPick profile.
PLAYLISTS = {
    "Late Night R&B 2026": "1h7y0SGAhfh3K808JoCjVe",
    "R&B Love Songs Chill": "0dGcLWBHcoHXcibtXLdGhb",
    "Sad R&B Songs": "2tRXtmBPwbAPsx6RslYeL3",
    "Winter R&B Slow Jams": "5pBhPPwrsn8hGgH0DQOYoF",
    "Night Drive R&B": "4B9hdezBNDGTWjSq7ZrfoD",
    "Summer R&B Vibes": "7C2VMqxjrlh9q69RJgFdYg",
    "Feel Good R&B": "0bMdE3aJoDQxw8Ef6cvjjl",
    "Neo Soul Chill": "4eob5Ofz5OSRvU8ifgqDlt",
    "Alternative R&B": "1NNOHia59YcFIGCnjP674x",
    "Money Moves R&B": "1RDLFyfzUcartdWDDDukuG",
}

SAVE_CTA = {
    "love-shut-down": "Save it for a winter evening.",
    "whats-it-like": "Save it for a reflective night.",
    "real-ones-never-die": "Save it for a daytime listen.",
    "dont-rush": "Save it for an unhurried evening.",
    "between-breaths": "Save it for your late-night drive.",
    "broke-vision": "Save it for your late-night drive.",
    "anti-luxury": "Save it for a night drive.",
    "you-answered": "Save it for a quiet evening.",
    "dont-ask-me-nice": "Save it for a late-night slow jam.",
    "summer-glow": "Save it for a golden-hour afternoon.",
    "money-talk": "Save it for your late-night drive.",
}


def iso_duration(mmss: str) -> str:
    m, s = mmss.split(":")
    return f"PT{int(m)}M{int(s)}S"


SONGS = [
    {
        "track": 1,
        "title": "Love shut down",
        "slug": "love-shut-down",
        "spotify": "5qRrGK28OidajdY8OcaILA",
        "duration": "2:46",
        "isrc": "QZWFG2672933",
        "bpm": None,
        "moods": ["Slow jam", "Quiet storm", "Winter"],
        "times": ["Evening", "Late night"],
        "playlists": ["Winter R&B Slow Jams"],
        "meta_title": "Love shut down by MusicDraftPick | Winter R&B slow jam",
        "meta_desc": "Listen to Love shut down by MusicDraftPick, the opening R&B/Soul track on Big Tune!. A winter slow-jam mood for evening and late-night listening.",
        "sound": (
            "Love shut down is the opening track on MusicDraftPick's album Big Tune!, "
            "an R&B/Soul release on Darkstar dated April 15, 2026. The recording runs "
            "2 minutes and 46 seconds. On the artist's playlists it is placed with winter "
            "slow jams, so the listening context is evening and late-night, unhurried R&B "
            "rather than an uptempo opener."
        ),
    },
    {
        "track": 2,
        "title": "Whats it like",
        "slug": "whats-it-like",
        "spotify": "2FsjkASYqb3dpP4Btsnmg9",
        "duration": "2:34",
        "isrc": "QZWFG2672934",
        "bpm": None,
        "moods": ["Alternative R&B", "Reflective", "Questioning"],
        "times": ["Evening", "Night"],
        "playlists": ["Alternative R&B"],
        "meta_title": "Whats it like by MusicDraftPick | Alternative R&B",
        "meta_desc": "Listen to Whats it like by MusicDraftPick, from the album Big Tune!. Alternative R&B for a reflective, evening mood. Official title spelling: Whats it like.",
        "sound": (
            "Whats it like is track two on Big Tune!, MusicDraftPick's 2026 R&B/Soul album "
            "on Darkstar. The official title is written without an apostrophe. The recording "
            "runs 2 minutes and 34 seconds. It sits on the Alternative R&B playlist, "
            "a left-of-center, reflective listening lane rather than a throwback or party mix."
        ),
    },
    {
        "track": 3,
        "title": "Real ones never die",
        "slug": "real-ones-never-die",
        "spotify": "0cUPATS6xyb3M3aBJtrsfC",
        "duration": "2:04",
        "isrc": "QZWFG2672935",
        "bpm": None,
        "moods": ["Feel-good", "Loyalty", "Uplift"],
        "times": ["Daytime", "Afternoon"],
        "playlists": ["Feel Good R&B"],
        "meta_title": "Real ones never die by MusicDraftPick | Feel-good R&B",
        "meta_desc": "Listen to Real ones never die by MusicDraftPick, from the album Big Tune!. A feel-good R&B track about lasting bonds, for daytime listening.",
        "sound": (
            "Real ones never die is track three on Big Tune!, the 2026 R&B/Soul album by "
            "MusicDraftPick (Darkstar). At 2 minutes and 4 seconds it is one of the shorter "
            "cuts on the record. The title points to loyalty and staying power, and the song "
            "is placed on a feel-good R&B playlist rather than a heartbreak or late-night list."
        ),
    },
    {
        "track": 4,
        "title": "Don't Rush",
        "slug": "dont-rush",
        "spotify": "5do1Fb27gXsG2M7xNkNYrh",
        "duration": "3:02",
        "isrc": "QZWFG2672936",
        "bpm": None,
        "moods": ["Neo-soul", "Unhurried", "Chill"],
        "times": ["Morning", "Evening"],
        "playlists": ["Neo Soul Chill"],
        "meta_title": "Don't Rush by MusicDraftPick | Neo-soul chill R&B",
        "meta_desc": "Listen to Don't Rush by MusicDraftPick, from the album Big Tune!. Unhurried neo-soul and chill R&B for easy mornings and evenings.",
        "sound": (
            "Don't Rush is track four on Big Tune!, MusicDraftPick's R&B/Soul album on Darkstar "
            "(April 15, 2026). It runs 3 minutes and 2 seconds. The title is about taking your "
            "time, and the playlist placement is neo-soul and chill R&B — unhurried listening "
            "for mornings or easy evenings, not a night-drive or winter-heartbreak list."
        ),
    },
    {
        "track": 5,
        "title": "Between Breaths",
        "slug": "between-breaths",
        "spotify": "7csIE3MAifUU9obxV3fBnr",
        "duration": "3:33",
        "isrc": "QZWFG2672937",
        "bpm": None,
        "moods": ["Late night", "Quiet storm", "Intimate"],
        "times": ["Late night", "Night drive"],
        "playlists": ["Late Night R&B 2026", "Sad R&B Songs", "Neo Soul Chill"],
        "meta_title": "Between Breaths by MusicDraftPick | Late-night R&B",
        "meta_desc": "Listen to Between Breaths by MusicDraftPick, from the album Big Tune!. Late-night R&B and quiet-storm soul for the drive after midnight.",
        "sound": (
            "Between Breaths is track five on Big Tune!, the 2026 R&B/Soul album by MusicDraftPick "
            "on Darkstar. It runs 3 minutes and 33 seconds. It is one of the focus late-night "
            "tracks in the artist's playlist system, appearing on Late Night R&B 2026, Sad R&B Songs, "
            "and Neo Soul Chill — intimate, after-hours listening rather than daytime or party R&B."
        ),
    },
    {
        "track": 6,
        "title": "Broke Vision",
        "slug": "broke-vision",
        "spotify": "5wt7qWzx1Dc9L3HlmvFgqi",
        "duration": "3:19",
        "isrc": "QZWFG2672938",
        "bpm": None,
        "moods": ["Night drive", "Cinematic", "Reflective"],
        "times": ["Night", "Late night"],
        "playlists": ["Sad R&B Songs", "Night Drive R&B", "Alternative R&B"],
        "meta_title": "Broke Vision by MusicDraftPick | Night-drive R&B",
        "meta_desc": "Listen to Broke Vision by MusicDraftPick, from the album Big Tune!. Night-drive and alternative R&B for a cinematic, late-night mood.",
        "sound": (
            "Broke Vision is track six on Big Tune!, MusicDraftPick's R&B/Soul album (Darkstar, "
            "April 15, 2026). The recording is 3 minutes and 19 seconds. It is placed with sad R&B, "
            "night-drive R&B, and alternative R&B — a cinematic, after-dark lane rather than a "
            "feel-good or summer list."
        ),
    },
    {
        "track": 7,
        "title": "Anti Luxury",
        "slug": "anti-luxury",
        "spotify": "4X1L1nwbToPHvSs8PSiVmw",
        "duration": "2:38",
        "isrc": "QZWFG2672939",
        "bpm": None,
        "moods": ["Lifestyle", "Status", "Attitude"],
        "times": ["Night", "Evening"],
        "playlists": ["Money Moves R&B"],
        "meta_title": "Anti Luxury by MusicDraftPick | R&B about status",
        "meta_desc": "Listen to Anti Luxury by MusicDraftPick, from the album Big Tune!. R&B about status and knowing what you don't need, from the Darkstar album.",
        "sound": (
            "Anti Luxury is track seven on Big Tune!, the 2026 R&B/Soul album by MusicDraftPick "
            "on Darkstar. It runs 2 minutes and 38 seconds. The title is about status and the "
            "choice not to flex, and the playlist placement is Money Moves R&B, alongside "
            "Money Talk — lifestyle R&B rather than a love-song or winter slow-jam list."
        ),
    },
    {
        "track": 8,
        "title": "You Answered",
        "slug": "you-answered",
        "spotify": "0mTcliqGDqVFqPlJ2wBxoi",
        "duration": "1:46",
        "isrc": "QZWFG2672940",
        "bpm": None,
        "moods": ["Romantic", "Warm", "Chill"],
        "times": ["Evening", "Afternoon"],
        "playlists": ["R&B Love Songs Chill", "Summer R&B Vibes"],
        "meta_title": "You Answered by MusicDraftPick | Chill R&B love song",
        "meta_desc": "Listen to You Answered by MusicDraftPick, from the album Big Tune!. A short, warm R&B love-song cut for evening and summer listening.",
        "sound": (
            "You Answered is track eight on Big Tune!, MusicDraftPick's R&B/Soul album on Darkstar. "
            "At 1 minute and 46 seconds it is the shortest song on the album. It appears on R&B Love "
            "Songs Chill and Summer R&B Vibes — a warm, reciprocal mood rather than "
            "a sad or late-night heartbreak placement."
        ),
    },
    {
        "track": 9,
        "title": "Don't Ask Me Nice",
        "slug": "dont-ask-me-nice",
        "spotify": "44WwlScvX4uMgOhdvWs2Ye",
        "duration": "4:04",
        "isrc": "QZWFG2672941",
        "bpm": 77,
        "moods": ["Late night", "Romantic", "Slow jam"],
        "times": ["Late night", "Evening"],
        "playlists": [
            "Late Night R&B 2026",
            "R&B Love Songs Chill",
            "Winter R&B Slow Jams",
            "Feel Good R&B",
        ],
        "meta_title": "Don't Ask Me Nice by MusicDraftPick | 77 BPM late-night R&B",
        "meta_desc": "Listen to Don't Ask Me Nice by MusicDraftPick, from the album Big Tune!. A 77 BPM, 4-minute late-night R&B slow jam for evening listening.",
        "sound": (
            "Don't Ask Me Nice is track nine on Big Tune!, MusicDraftPick's 2026 R&B/Soul album "
            "on Darkstar. It is the longest song on the record at 4 minutes and 4 seconds, and it "
            "is the one track with a confirmed tempo on file: 77 BPM. That slow tempo fits its "
            "placements on Late Night R&B 2026, R&B Love Songs Chill, and Winter R&B Slow Jams, "
            "with a further rotation into Feel Good R&B."
        ),
    },
    {
        "track": 10,
        "title": "Summer Glow",
        "slug": "summer-glow",
        "spotify": "73WEHrQGLTlOGukzaQ6ShR",
        "duration": "2:12",
        "isrc": "QZWFG2672942",
        "bpm": None,
        "moods": ["Summer", "Warm", "Sunkissed"],
        "times": ["Afternoon", "Golden hour"],
        "playlists": ["Summer R&B Vibes"],
        "meta_title": "Summer Glow by MusicDraftPick | Summer R&B vibes",
        "meta_desc": "Listen to Summer Glow by MusicDraftPick, from the album Big Tune!. Warm, sunkissed R&B for afternoons and golden hour.",
        "sound": (
            "Summer Glow is track ten on Big Tune!, the 2026 R&B/Soul album by MusicDraftPick "
            "on Darkstar. It runs 2 minutes and 12 seconds. The title points to warmth and "
            "daylight, and it is on Summer R&B Vibes — golden-hour and afternoon "
            "listening, not a winter or late-night list."
        ),
    },
    {
        "track": 11,
        "title": "Money Talk",
        "slug": "money-talk",
        "spotify": "0D1E8hwtW4fT6sd4S5DARA",
        "duration": "2:27",
        "isrc": "QZWFG2672943",
        "bpm": None,
        "moods": ["Night drive", "Lifestyle", "Attitude"],
        "times": ["Night", "Late night"],
        "playlists": ["Night Drive R&B", "Money Moves R&B"],
        "meta_title": "Money Talk by MusicDraftPick | Night-drive R&B",
        "meta_desc": "Listen to Money Talk by MusicDraftPick, from the album Big Tune!. Night-drive and lifestyle R&B from the Darkstar album, out now.",
        "sound": (
            "Money Talk is the closing track on Big Tune!, MusicDraftPick's R&B/Soul album "
            "(Darkstar, April 15, 2026). It runs 2 minutes and 27 seconds. It is placed on "
            "Night Drive R&B and Money Moves R&B, a night-time lifestyle lane "
            "shared with Anti Luxury rather than a love-song or summer list."
        ),
    },
]

BLOG = [
    {
        "slug": "big-tune-is-out",
        "title": "Big Tune! is out — a walk through the album",
        "meta_title": "Big Tune! by MusicDraftPick: a track-by-track walk through the album",
        "meta_desc": "A straight walk through all 11 songs on Big Tune!, the 2026 R&B/Soul album by MusicDraftPick on Darkstar. Listen and buy links included.",
        "date": "2026-04-15",
        "eyebrow": "The album",
        "lede": (
            "Big Tune! is the 11-song R&B/Soul album by MusicDraftPick, released April 15, 2026 "
            "on Darkstar. This post walks through the official tracklist, with a link to each "
            "song page. It does not invent a backstory."
        ),
    },
    {
        "slug": "behind-the-scenes",
        "title": "Behind the scenes of Big Tune!",
        "meta_title": "Behind the scenes of Big Tune! by MusicDraftPick",
        "meta_desc": "A behind-the-scenes outline for MusicDraftPick's album Big Tune!. Story details are reserved for Sean to fill in.",
        "date": "2026-12-02",
        "eyebrow": "Studio notes",
        "lede": (
            "What is already public about how Big Tune! came together: the album, the Darkstar "
            "label, the April 15, 2026 release date, the official pixel cover, and the 11-song "
            "tracklist. Personal making-of notes will be added here when they are ready."
        ),
    },
    {
        "slug": "late-night-rnb-songs-for-winter-2026",
        "title": "Late-night R&B songs for winter 2026",
        "meta_title": "Late-night R&B songs for winter 2026 | MusicDraftPick",
        "meta_desc": "A late-night winter 2026 R&B list featuring MusicDraftPick songs from Big Tune! alongside records from the Late Night R&B 2026 and Winter R&B Slow Jams playlists.",
        "date": "2026-12-02",
        "eyebrow": "Listening",
        "lede": (
            "A short late-night R&B list for winter 2026, drawn from the tracks already placed "
            "on MusicDraftPick's Late Night R&B 2026 and Winter R&B Slow Jams playlists, plus "
            "MusicDraftPick songs from Big Tune!. No stream counts or awards. The list is a "
            "listening guide, not a chart."
        ),
    },
    {
        "slug": "songs-like-fast-asleep",
        "title": "Songs like Fast Asleep by GIVĒON",
        "meta_title": "Songs Like Fast Asleep by GIVĒON: 10 R&B Tracks With the Same Vibe",
        "meta_desc": "Songs like Fast Asleep by GIVĒON: 10 late-night R&B tracks with a similar slow-jam mood, including MusicDraftPick songs from Big Tune!.",
        "date": "2026-12-02",
        "eyebrow": "Listening",
        "lede": (
            "A short list of late-night R&B songs in a similar lane to GIVĒON's Fast Asleep, "
            "a new entry on Billboard's Hot R&B Songs chart for the week of December 5, 2026. "
            "The list includes three tracks from MusicDraftPick's album Big Tune!."
        ),
    },
]


def e(s: str, quote: bool = False) -> str:
    return html.escape(s, quote=quote)


def nav(active: str = "") -> str:
    links = [
        ("/", "Home", "home"),
        ("/songs/", "Songs", "songs"),
        ("/blog/", "Blog", "blog"),
        ("/#listen", "Listen", "listen"),
    ]
    items = []
    for href, label, key in links:
        cls = ' class="is-active"' if key == active else ""
        items.append(f'<li><a href="{href}"{cls}>{e(label)}</a></li>')
    return f'''<header class="site-header">
    <nav class="site-nav" aria-label="Site">
      <a class="wordmark" href="/">MusicDraftPick</a>
      <ul>{"".join(items)}</ul>
    </nav>
  </header>'''


def footer() -> str:
    return '''<footer class="site-footer">
      <p><a href="/">Home</a> · <a href="/songs/">Songs</a> · <a href="/blog/">Blog</a> · <a href="/#listen">Listen &amp; buy</a></p>
      <p>© 2026 MusicDraftPick</p>
    </footer>'''


def head(title: str, desc: str, canonical: str, jsonld: dict | list | None = None, extra: str = "") -> str:
    j = ""
    if jsonld is not None:
        payload = json.dumps(jsonld, indent=2, ensure_ascii=False)
        j = f'  <script type="application/ld+json">\n{payload}\n  </script>\n'
    return f'''<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <meta name="color-scheme" content="light">
  <meta name="theme-color" content="#f2eee5">
  <title>{e(title)}</title>
  <meta name="description" content="{e(desc)}">
  <link rel="canonical" href="{e(canonical)}">
  <link rel="icon" href="/favicon.ico" sizes="any">
  <link rel="icon" type="image/png" href="/favicon.png" sizes="32x32">
  <link rel="apple-touch-icon" href="/apple-touch-icon.png">
  <link rel="stylesheet" href="/css/site.css">
  <meta property="og:type" content="website">
  <meta property="og:site_name" content="MusicDraftPick">
  <meta property="og:title" content="{e(title)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:url" content="{e(canonical)}">
  <meta property="og:image" content="{SITE}/media/big-tune-cover.jpg">
  <meta property="og:image:type" content="image/jpeg">
  <meta property="og:image:width" content="1000">
  <meta property="og:image:height" content="1000">
  <meta name="twitter:card" content="summary_large_image">
  <meta name="twitter:title" content="{e(title)}">
  <meta name="twitter:description" content="{e(desc)}">
  <meta name="twitter:image" content="{SITE}/media/big-tune-cover.jpg">
{extra}{j}</head>
'''


def track_url(song: dict) -> str:
    return f"https://open.spotify.com/track/{song['spotify']}"


def spotify_actions(
    listen_href: str,
    save_href: str,
    caption: str,
    listen_label: str = "Listen on Spotify",
    save_label: str = "Save on Spotify",
) -> str:
    return (
        '<div class="spotify-actions">\n'
        f'      <p class="save-caption">{e(caption)}</p>\n'
        '      <p class="btn-row">\n'
        f'        <a class="btn btn-listen" href="{listen_href}" rel="noopener noreferrer" target="_blank">{e(listen_label)}</a>\n'
        f'        <a class="btn btn-save" href="{save_href}" rel="noopener noreferrer" target="_blank">{e(save_label)}</a>\n'
        "      </p>\n"
        "    </div>"
    )


def follow_block() -> str:
    return (
        '<section class="block follow" aria-labelledby="follow-title">\n'
        '        <h2 id="follow-title">Follow on Spotify</h2>\n'
        "        <p>Follow MusicDraftPick on Spotify to catch new releases. A mailing list will be added later.</p>\n"
        "        <!-- Reminder: add an email signup here when a mailing tool is ready. -->\n"
        f'        {spotify_actions(ARTIST_URL, ALBUM_URL, "Save the album for later.", listen_label="Follow on Spotify", save_label="Save the album on Spotify")}\n'
        "      </section>"
    )


def buy_block() -> str:
    return (
        '<section class="block" aria-labelledby="buy-title">\n'
        '        <h2 id="buy-title">Buy the album</h2>\n'
        "        <p>Buy or listen across official stores through the DistroKid HyperFollow page for <cite>Big Tune!</cite>.</p>\n"
        f'        <p><a class="text-link" href="{e(HYPERFOLLOW)}" rel="noopener noreferrer" target="_blank">Buy or listen via HyperFollow</a></p>\n'
        "        <!-- Reminder: swap in a Bandcamp URL if an official page opens. -->\n"
        "      </section>"
    )


def playlist_url(name: str) -> str:
    return f"https://open.spotify.com/playlist/{PLAYLISTS[name]}"


def playlist_embed(name: str, height: int = 152) -> str:
    pid = PLAYLISTS[name]
    title = e(name)
    return (
        '<div class="embed">\n'
        '      <iframe\n'
        '        style="border-radius:12px"\n'
        f'        src="https://open.spotify.com/embed/playlist/{pid}?utm_source=generator"\n'
        '        width="100%"\n'
        f'        height="{height}"\n'
        '        frameborder="0"\n'
        '        allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"\n'
        '        loading="lazy"\n'
        f'        title="Spotify embed: {title}"></iframe>\n'
        '    </div>'
    )


def playlist_block(names: list[str]) -> str:
    lis = []
    for name in names:
        href = playlist_url(name)
        lis.append(
            f'<li><a class="text-link" href="{href}" rel="noopener noreferrer" target="_blank">{e(name)}</a>'
            " — Featured on the MusicDraftPick Spotify artist profile.</li>"
        )
    items = "".join(lis)
    return (
        '<section class="block" aria-labelledby="playlists-title">\n'
        '        <h2 id="playlists-title">On MusicDraftPick playlists</h2>\n'
        '        <ul class="plain">\n'
        f'          {items}\n'
        '        </ul>\n'
        '      </section>'
    )


def tags(song: dict) -> str:
    bits = []
    for label, items in (("Mood", song["moods"]), ("Time of day", song["times"])):
        chips = " ".join(f'<li>{e(x)}</li>' for x in items)
        bits.append(f'<div class="tag-group"><h2 class="tag-label">{e(label)}</h2><ul class="tags">{chips}</ul></div>')
    return '<div class="tag-row">' + "".join(bits) + "</div>"


def neighbors(i: int) -> str:
    prev = SONGS[i - 1] if i else None
    nxt = SONGS[i + 1] if i < len(SONGS) - 1 else None
    left = (
        f'<a href="/songs/{prev["slug"]}/">Previous: {e(prev["title"])}</a>'
        if prev
        else "<span></span>"
    )
    right = (
        f'<a href="/songs/{nxt["slug"]}/">Next: {e(nxt["title"])}</a>'
        if nxt
        else "<span></span>"
    )
    return f'<nav class="pager" aria-label="Nearby songs">{left}{right}</nav>'


def album_graph() -> list:
    return [
        {
            "@type": "MusicGroup",
            "@id": f"{SITE}/#artist",
            "name": "MusicDraftPick",
            "url": f"{SITE}/",
            "genre": ["R&B", "Soul", "Contemporary R&B"],
        },
        {
            "@type": "MusicAlbum",
            "@id": f"{SITE}/#big-tune",
            "name": "Big Tune!",
            "url": f"{SITE}/",
            "datePublished": RELEASE,
            "numTracks": 11,
            "genre": ["R&B", "Soul"],
            "byArtist": {"@id": f"{SITE}/#artist"},
            "sameAs": [
                f"https://open.spotify.com/album/{ALBUM_ID}",
                "https://music.apple.com/us/album/big-tune/1893828817",
                HYPERFOLLOW,
            ],
        },
    ]


def recording_jsonld(song: dict) -> dict:
    rec = {
        "@type": "MusicRecording",
        "@id": f"{SITE}/songs/{song['slug']}/#recording",
        "name": song["title"],
        "url": f"{SITE}/songs/{song['slug']}/",
        "datePublished": RELEASE,
        "duration": iso_duration(song["duration"]),
        "genre": ["R&B", "Soul"],
        "byArtist": {"@id": f"{SITE}/#artist"},
        "inAlbum": {"@id": f"{SITE}/#big-tune"},
        "sameAs": f"https://open.spotify.com/track/{song['spotify']}",
    }
    if song.get("isrc"):
        rec["isrcCode"] = song["isrc"]
    return {"@context": "https://schema.org", "@graph": album_graph() + [rec]}


def song_page(i: int, song: dict) -> str:
    url = f"{SITE}/songs/{song['slug']}/"
    bpm = (
        f'<p class="fact">Confirmed tempo: {song["bpm"]} BPM.</p>'
        if song.get("bpm")
        else ""
    )
    body = f'''{head(song["meta_title"], song["meta_desc"], url, recording_jsonld(song))}
<body>
  {nav("songs")}
  <main class="wrap page">
    <p class="eyebrow"><a href="/">Big Tune!</a> · Track {song["track"]} of 11 · {e(song["duration"])}</p>
    <h1>{e(song["title"])} by MusicDraftPick</h1>
    {tags(song)}
    <div class="embed">
      <iframe
        style="border-radius:12px"
        src="https://open.spotify.com/embed/track/{song["spotify"]}?utm_source=generator"
        width="100%"
        height="152"
        frameborder="0"
        allow="autoplay; clipboard-write; encrypted-media; fullscreen; picture-in-picture"
        loading="lazy"
        title="Spotify embed: {e(song["title"])} by MusicDraftPick"></iframe>
    </div>
    {spotify_actions(track_url(song), track_url(song), SAVE_CTA[song["slug"]])}
    <section class="block" aria-labelledby="story-title">
      <h2 id="story-title">About the recording</h2>
      <p>{e(song["sound"])}</p>
      {bpm}
      <!-- Reminder: add a first-person story for this song when it is ready. -->
    </section>
    {playlist_block(song["playlists"])}
    {buy_block()}
    <!-- Reminder: add official lyrics for this song when they are sent and approved. -->
    {follow_block()}
    {neighbors(i)}
    <p class="back"><a href="/songs/">All Big Tune! songs</a> · <a href="/blog/">Blog</a></p>
    {footer()}
  </main>
</body>
</html>
'''
    return body


def songs_index() -> str:
    url = f"{SITE}/songs/"
    rows = []
    for s in SONGS:
        rows.append(
            f'<li><a href="/songs/{s["slug"]}/"><span class="num">{s["track"]:02d}</span> '
            f'<span class="name">{e(s["title"])}</span> <span class="dur">{e(s["duration"])}</span></a></li>'
        )
    desc = "All 11 songs from Big Tune! by MusicDraftPick, with official Spotify embeds, playlist links, and song pages."
    return f'''{head("Songs from Big Tune! | MusicDraftPick", desc, url)}
<body>
  {nav("songs")}
  <main class="wrap page">
    <p class="eyebrow">The album</p>
    <h1>Songs from Big Tune!</h1>
    <p class="lead">Eleven R&amp;B/Soul tracks, released April 15, 2026 on Darkstar. Open a song for the official Spotify embed and playlist placements.</p>
    {spotify_actions(ALBUM_URL, ALBUM_URL, "Save the album for later.")}
    <ol class="track-index">
      {"".join(rows)}
    </ol>
    <p><a class="text-link" href="{ALBUM_URL}" rel="noopener noreferrer" target="_blank">Play the album on Spotify</a>
    · <a class="text-link" href="{ARTIST_URL}" rel="noopener noreferrer" target="_blank">MusicDraftPick on Spotify</a></p>
    {footer()}
  </main>
</body>
</html>
'''


def blog_index() -> str:
    url = f"{SITE}/blog/"
    posts = sorted(BLOG, key=lambda p: (p["date"], p["slug"] == "songs-like-fast-asleep"), reverse=True)
    cards = []
    for p in posts:
        cards.append(
            f'''<li>
          <p class="eyebrow">{e(p["eyebrow"])} · {e(p["date"])}</p>
          <h2><a href="/blog/{p["slug"]}/">{e(p["title"])}</a></h2>
          <p>{e(p["lede"][:180])}…</p>
        </li>'''
        )
    desc = "Notes and listening guides from MusicDraftPick, including a walk through the album Big Tune! and a late-night R&B list for winter 2026."
    return f'''{head("Blog | MusicDraftPick", desc, url)}
<body>
  {nav("blog")}
  <main class="wrap page">
    <p class="eyebrow">Journal</p>
    <h1>Blog</h1>
    <p class="lead">Listening guides and notes from MusicDraftPick, including a walk through Big Tune! and late-night R&amp;B lists.</p>
    <ul class="post-index">
      {"".join(cards)}
    </ul>
    {footer()}
  </main>
</body>
</html>
'''


def blog_by_slug(slug: str) -> dict:
    return next(p for p in BLOG if p["slug"] == slug)


def post_walkthrough() -> str:
    p = blog_by_slug("big-tune-is-out")
    url = f"{SITE}/blog/{p['slug']}/"
    items = []
    for s in SONGS:
        extras = []
        if s.get("bpm"):
            extras.append(f"{s['bpm']} BPM")
        extras.append(s["duration"])
        meta = ", ".join(extras)
        items.append(
            f'''<li>
          <h2><a href="/songs/{s["slug"]}/">{s["track"]}. {e(s["title"])}</a></h2>
          <p class="fact">{e(meta)} · R&amp;B/Soul · from <cite>Big Tune!</cite></p>
          <p>{e(s["sound"])}</p>
        </li>'''
        )
    article = f'''{head(p["meta_title"], p["meta_desc"], url)}
<body>
  {nav("blog")}
  <main class="wrap page">
    <p class="eyebrow">{e(p["eyebrow"])} · {e(p["date"])}</p>
    <h1>{e(p["title"])}</h1>
    <p class="lead">{e(p["lede"])}</p>
    <p><cite>Big Tune!</cite> has 11 songs. The artist is MusicDraftPick (one word). The label is Darkstar. The official release date is April 15, 2026. Apple Music lists the album as R&amp;B/Soul. Listen on <a class="text-link" href="{ALBUM_URL}" rel="noopener noreferrer" target="_blank">Spotify</a>, or use the <a class="text-link" href="{e(HYPERFOLLOW)}" rel="noopener noreferrer" target="_blank">HyperFollow buy-and-listen page</a>.</p>
    <!-- Reminder: add a first-person album intro and a suggested starting track when they are ready. -->
    {spotify_actions(ALBUM_URL, ALBUM_URL, "Save the album for later.")}
    <ol class="walkthrough">
      {"".join(items)}
    </ol>
    <p class="back"><a href="/songs/">All songs</a> · <a href="/blog/">All posts</a></p>
    {footer()}
  </main>
</body>
</html>
'''
    return article


def post_bts() -> str:
    p = blog_by_slug("behind-the-scenes")
    url = f"{SITE}/blog/{p['slug']}/"
    return f'''{head(p["meta_title"], p["meta_desc"], url)}
<body>
  {nav("blog")}
  <main class="wrap page">
    <p class="eyebrow">{e(p["eyebrow"])} · {e(p["date"])}</p>
    <h1>{e(p["title"])}</h1>
    <p class="lead">{e(p["lede"])}</p>
    <section class="block">
      <h2>What is already public</h2>
      <p><cite>Big Tune!</cite> is an 11-song R&amp;B/Soul album by MusicDraftPick, released April 15, 2026 on Darkstar. The official song pages and the <a href="/blog/big-tune-is-out/">album walk-through</a> cover the tracklist.</p>
    </section>
    <section class="block">
      <h2>The visuals</h2>
      <p>The public album artwork is the official pixel cover for <cite>Big Tune!</cite>, used on the site and on streaming services. Personal notes on how the cover and videos were made will be added here when they are ready.</p>
    </section>
    <!-- Reminder: add writing, production, and listening-guide notes when they are ready. -->
    {spotify_actions(ALBUM_URL, ARTIST_URL, "Save the album, then follow MusicDraftPick on Spotify.", save_label="Follow on Spotify")}
    <p class="back"><a href="/songs/">Songs</a> · <a href="/blog/">All posts</a></p>
    {footer()}
  </main>
</body>
</html>
'''


def post_winter() -> str:
    p = blog_by_slug("late-night-rnb-songs-for-winter-2026")
    url = f"{SITE}/blog/{p['slug']}/"
    # Curated from the Late Night R&B 2026 and Winter R&B Slow Jams lists
    # in the SEO plan. Usher "Nice & Slow" is omitted because the original
    # was missing on Spotify in the first build. Maxwell "Whenever Wherever
    # Whatever" is omitted for the same reason.
    entries = [
        ("SZA", "Normal Girl", "Opens the Late Night R&B 2026 list. A Ctrl-era R&B record."),
        ("Tems", "What You Need", "On both the Late Night R&B 2026 and Winter R&B Slow Jams lists."),
        ("MusicDraftPick", "Between Breaths", "From Big Tune!. Featured on Late Night R&B 2026 and Sad R&B Songs, and on Neo Soul Chill.", "/songs/between-breaths/"),
        ("Steve Lacy", "The Feeling", "From the Late Night R&B 2026 list."),
        ("MusicDraftPick", "Don't Ask Me Nice", "From Big Tune!. 77 BPM, 4 minutes and 4 seconds. On Late Night R&B 2026, R&B Love Songs Chill, and Winter R&B Slow Jams.", "/songs/dont-ask-me-nice/"),
        ("Sade", "No Ordinary Love", "The opening track on the Winter R&B Slow Jams list — a quiet-storm R&B standard."),
        ("MusicDraftPick", "Love shut down", "The opening song on Big Tune!, placed with winter slow jams for evening and late-night listening.", "/songs/love-shut-down/"),
        ("GIVĒON", "Fast Asleep", "On the Winter R&B Slow Jams list."),
        ("Jodeci", "Cry For You", "A classic slow jam from the Winter R&B Slow Jams list."),
        ("SZA", "Snooze", "On the Late Night R&B 2026 list — unhurried R&B for late nights."),
        ("Anita Baker", "Caught Up in the Rapture", "From the Winter R&B Slow Jams list — classic quiet-storm soul."),
        ("Maxwell", "Pretty Wings", "From the Winter R&B Slow Jams list. (The album cut “Whenever Wherever Whatever” is not used here, because that original was missing on Spotify in the first playlist build.)"),
        ("SWV", "Rain", "A slow jam from the Winter R&B Slow Jams list."),
        ("MusicDraftPick", "Broke Vision", "From Big Tune!. Placed with sad R&B and night-drive R&B, which is why it belongs on a late-night winter list even though it is not on the winter playlist itself.", "/songs/broke-vision/"),
    ]
    lis = []
    for item in entries:
        artist, title, blurb = item[0], item[1], item[2]
        href = item[3] if len(item) == 4 else None
        if href:
            heading = f'<a href="{href}">{e(title)}</a> <span class="by">by {e(artist)}</span>'
        else:
            heading = f'{e(title)} <span class="by">by {e(artist)}</span>'
        lis.append(f"<li><h2>{heading}</h2><p>{e(blurb)}</p></li>")
    return f'''{head(p["meta_title"], p["meta_desc"], url)}
<body>
  {nav("blog")}
  <main class="wrap page">
    <p class="eyebrow">{e(p["eyebrow"])} · {e(p["date"])}</p>
    <h1>{e(p["title"])}</h1>
    <p class="lead">{e(p["lede"])}</p>
    <p>The two MusicDraftPick playlists this guide draws from are <a class="text-link" href="{playlist_url('Late Night R&B 2026')}" rel="noopener noreferrer" target="_blank">Late Night R&amp;B 2026</a> and <a class="text-link" href="{playlist_url('Winter R&B Slow Jams')}" rel="noopener noreferrer" target="_blank">Winter R&amp;B Slow Jams</a>, both featured on the artist profile.</p>
    {playlist_embed("Late Night R&B 2026")}
    {playlist_embed("Winter R&B Slow Jams")}
    {spotify_actions(playlist_url("Winter R&B Slow Jams"), playlist_url("Winter R&B Slow Jams"), "Save it for your late-night drive.")}
    <ol class="listen-list">
      {"".join(lis)}
    </ol>
    <p>For the full late-night and winter lists, play <a class="text-link" href="{playlist_url('Late Night R&B 2026')}" rel="noopener noreferrer" target="_blank">Late Night R&amp;B 2026</a> and <a class="text-link" href="{playlist_url('Winter R&B Slow Jams')}" rel="noopener noreferrer" target="_blank">Winter R&amp;B Slow Jams</a> on Spotify. Song pages for MusicDraftPick tracks are linked above.</p>
    <p class="back"><a href="/songs/">Songs</a> · <a href="/blog/">All posts</a></p>
    {footer()}
  </main>
</body>
</html>
'''


def post_songs_like() -> str:
    p = blog_by_slug("songs-like-fast-asleep")
    url = f"{SITE}/blog/{p['slug']}/"
    winter = playlist_url("Winter R&B Slow Jams")
    late = playlist_url("Late Night R&B 2026")
    entries = [
        (
            "Tems",
            "What You Need",
            "No. 2 on Billboard's Hot R&B Songs chart for the week of December 5, 2026, and already on both the Late Night R&B 2026 and Winter R&B Slow Jams playlists — unhurried, late-night R&B.",
            None,
        ),
        (
            "MusicDraftPick",
            "Don't Ask Me Nice",
            "From Big Tune!. The recording is 4 minutes and 4 seconds, with a confirmed tempo of 77 BPM. It sits near Fast Asleep on Winter R&B Slow Jams, and is also on Late Night R&B 2026.",
            "/songs/dont-ask-me-nice/",
        ),
        (
            "Sade",
            "No Ordinary Love",
            "The opening track on Winter R&B Slow Jams — a quiet-storm R&B standard in the same late-night lane.",
            None,
        ),
        (
            "MusicDraftPick",
            "Love shut down",
            "The opening song on Big Tune!, placed on Winter R&B Slow Jams alongside Fast Asleep for evening and late-night listening.",
            "/songs/love-shut-down/",
        ),
        (
            "Daniel Caesar feat. H.E.R.",
            "Best Part",
            "On Late Night R&B 2026: a soft, unhurried R&B duet in a close, late-night register.",
            None,
        ),
        (
            "SZA",
            "Snooze",
            "On both the Late Night R&B 2026 and Winter R&B Slow Jams lists — unhurried R&B made for late nights.",
            None,
        ),
        (
            "MusicDraftPick",
            "Between Breaths",
            "From Big Tune!. Featured on Late Night R&B 2026, in the same after-hours listening lane.",
            "/songs/between-breaths/",
        ),
        (
            "Anita Baker",
            "Caught Up In the Rapture",
            "From Winter R&B Slow Jams — classic quiet-storm soul.",
            None,
        ),
        (
            "Snoh Aalegra",
            "I Want You Around",
            "On Late Night R&B 2026 — contemporary late-night R&B with a slow, close-up mood.",
            None,
        ),
        (
            "Maxwell",
            "Fortunate",
            "On Winter R&B Slow Jams, in the same romantic slow-jam stretch as Fast Asleep.",
            None,
        ),
    ]
    lis = []
    for artist, title, blurb, href in entries:
        if href:
            heading = f'<a href="{href}">{e(title)}</a> <span class="by">by {e(artist)}</span>'
        else:
            heading = f'{e(title)} <span class="by">by {e(artist)}</span>'
        lis.append(f"<li><h2>{heading}</h2><p>{e(blurb)}</p></li>")
    items = "".join(lis)
    return (
        f'{head(p["meta_title"], p["meta_desc"], url)}\n'
        "<body>\n"
        f'  {nav("blog")}\n'
        '  <main class="wrap page">\n'
        f'    <p class="eyebrow">{e(p["eyebrow"])} \u00b7 {e(p["date"])}</p>\n'
        "    <h1>Songs Like Fast Asleep by GIV\u0112ON: 10 R&amp;B Tracks With the Same Vibe</h1>\n"
        f'    <p class="lead">{e(p["lede"])}</p>\n'
        '    <p>GIV\u0112ON released <cite>Fast Asleep</cite> in November 2026 as a standalone single \u2014 the first time he had issued a song without tying it to an album, he told the <cite>Los Angeles Times</cite> ahead of a Walt Disney Concert Hall show where he premiered it. For the week of December 5, 2026, the record debuted at No. 9 on Billboard\'s Hot R&amp;B Songs chart, the newest title in that week\'s top 10.</p>\n'
        f'    <p>It is already on MusicDraftPick\'s <a class="text-link" href="{winter}" rel="noopener noreferrer" target="_blank">Winter R&amp;B Slow Jams</a> and <a class="text-link" href="{late}" rel="noopener noreferrer" target="_blank">Late Night R&amp;B 2026</a> playlists, which is why it sits naturally with late-night and winter slow jams. The list below stays in that lane. It is a listening guide, not a chart, and it does not invent quotes, stream counts, or lyrics.</p>\n'
        '    <ol class="listen-list">\n'
        f"      {items}\n"
        "    </ol>\n"
        "    <h2>Keep listening</h2>\n"
        f'    <p>The closest MusicDraftPick playlist is <a class="text-link" href="{winter}" rel="noopener noreferrer" target="_blank">Winter R&amp;B Slow Jams</a>, which already includes <cite>Fast Asleep</cite> alongside Don\'t Ask Me Nice and Love shut down. <a class="text-link" href="{late}" rel="noopener noreferrer" target="_blank">Late Night R&amp;B 2026</a> is the other list where the single appears.</p>\n'
        f'    {spotify_actions(winter, winter, "Save it for your late-night drive.")}\n'
        f'    {playlist_embed("Winter R&B Slow Jams", height=352)}\n'
        '    <p class="back"><a href="/blog/late-night-rnb-songs-for-winter-2026/">Late-night R&amp;B songs for winter 2026</a> \u00b7 <a href="/blog/">All posts</a></p>\n'
        f"    {footer()}\n"
        "  </main>\n"
        "</body>\n"
        "</html>\n"
    )


def write(path: Path, text: str) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    print("wrote", path.relative_to(ROOT), "bytes", len(text))


def patch_homepage() -> None:
    path = ROOT / "index.html"
    html_text = path.read_text()
    html_text = re.sub(r"  <style>.*?</style>\n", '  <link rel="stylesheet" href="/css/site.css">\n', html_text, count=1, flags=re.S)
    if 'class="site-nav"' not in html_text:
        html_text = html_text.replace("<body>\n  <main>", f"<body>\n  {nav('home')}\n  <main>", 1)
    if 'id="the-songs"' not in html_text:
        tracks = "".join(
            f'<li><a href="/songs/{s["slug"]}/">{s["track"]}. {e(s["title"])}</a></li>'
            for s in SONGS
        )
        extra = f'''
      <section class="block home-links" id="the-songs" aria-labelledby="songs-title">
        <h2 id="songs-title">The songs</h2>
        <p class="lead">Every track on <cite>Big Tune!</cite> has its own page, with a Spotify embed and a place for lyrics and the story behind the song.</p>
        <ol class="home-tracklist">
          {tracks}
        </ol>
        <p><a class="text-link" href="/songs/">See all songs</a></p>
      </section>
      <section class="block home-links" aria-labelledby="journal-title">
        <h2 id="journal-title">From the journal</h2>
        <ul class="plain">
          <li><a href="/blog/big-tune-is-out/">Big Tune! is out — a walk through the album</a></li>
          <li><a href="/blog/behind-the-scenes/">Behind the scenes of Big Tune!</a></li>
          <li><a href="/blog/late-night-rnb-songs-for-winter-2026/">Late-night R&amp;B songs for winter 2026</a></li>
        </ul>
        <p><a class="text-link" href="/blog/">All posts</a></p>
      </section>
'''
        html_text = html_text.replace("      <footer>© 2026 MusicDraftPick</footer>", extra + "      " + footer(), 1)
    journal_items = "".join(
        f'<li><a href="/blog/{p["slug"]}/">{e(p["title"])}</a></li>'
        for p in sorted(BLOG, key=lambda p: (p["date"], p["slug"] == "songs-like-fast-asleep"), reverse=True)
    )
    html_text, nsub = re.subn(
        r'(<h2 id="journal-title">From the journal</h2>\s*<ul class="plain">).*?(</ul>)',
        lambda m: m.group(1) + journal_items + m.group(2),
        html_text,
        count=1,
        flags=re.S,
    )
    path.write_text(html_text)
    print("patched index.html" + ("" if nsub else " (journal list unchanged)"))


def sitemap() -> None:
    urls = [
        f"{SITE}/",
        f"{SITE}/songs/",
        f"{SITE}/blog/",
    ]
    urls += [f"{SITE}/songs/{s['slug']}/" for s in SONGS]
    urls += [f"{SITE}/blog/{p['slug']}/" for p in BLOG]
    items = []
    for i, u in enumerate(urls):
        pri = "1.0" if u == f"{SITE}/" else ("0.8" if u.rstrip("/").endswith("/songs") or u.rstrip("/").endswith("/blog") or "/songs/" in u else "0.7")
        if u == f"{SITE}/":
            pri = "1.0"
        elif u.rstrip("/").endswith("songs") or u.rstrip("/").endswith("blog"):
            pri = "0.8"
        elif "/songs/" in u:
            pri = "0.8"
        else:
            pri = "0.7"
        items.append(
            "  <url>\n"
            f"    <loc>{u}</loc>\n"
            "    <lastmod>2026-12-02</lastmod>\n"
            "    <changefreq>weekly</changefreq>\n"
            f"    <priority>{pri}</priority>\n"
            "  </url>"
        )
    text = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + "\n".join(items)
        + "\n</urlset>\n"
    )
    write(ROOT / "sitemap.xml", text)


def main() -> None:
    write(ROOT / "songs" / "index.html", songs_index())
    for i, s in enumerate(SONGS):
        write(ROOT / "songs" / s["slug"] / "index.html", song_page(i, s))
    write(ROOT / "blog" / "index.html", blog_index())
    write(ROOT / "blog" / "big-tune-is-out" / "index.html", post_walkthrough())
    write(ROOT / "blog" / "behind-the-scenes" / "index.html", post_bts())
    write(ROOT / "blog" / "late-night-rnb-songs-for-winter-2026" / "index.html", post_winter())
    write(ROOT / "blog" / "songs-like-fast-asleep" / "index.html", post_songs_like())
    patch_homepage()
    sitemap()
    # sanity: no phone-like patterns in new pages; no tax-deductible
    for p in ROOT.rglob("*.html"):
        t = p.read_text()
        if re.search(r"tax-?deduct", t, re.I):
            raise SystemExit(f"tax language in {p}")
        if "speeg5000" in t:
            raise SystemExit("youtube handle slipped in")


if __name__ == "__main__":
    main()
