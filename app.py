from __future__ import annotations

from datetime import datetime
from html import escape
import json

import streamlit as st
import streamlit.components.v1 as components


TRIP_STOPS = [
    {
        "day": "Day 1",
        "date": "July 4",
        "title": "Arrival in Montana",
        "subtitle": "Fly in to Flathead Lake",
        "detail": (
            "Touch down in Montana and make the drive to the cabin in Polson on the south end "
            "of Flathead Lake. Grocery run, settle in, and kick off the trip with a lakeside "
            "dinner and sunset over the water."
        ),
    },
    {
        "day": "Day 2",
        "date": "July 5",
        "title": "Flathead Lake Day",
        "subtitle": "Boats, swimming, and cabin grilling",
        "detail": (
            "Full vacation mode. Morning coffee on the lake, boating and swimming during the day, "
            "and an evening cookout back at the cabin. Expect long sunsets and peak summer lake energy."
        ),
    },
    {
        "day": "Day 3",
        "date": "July 6",
        "title": "Slow Lake Morning",
        "subtitle": "Explore the Polson area",
        "detail": (
            "Another relaxed lake day. Paddleboards, fishing, or a quick wander through town for "
            "ice cream or supplies before another evening grilling session at the cabin."
        ),
    },
    {
        "day": "Day 4",
        "date": "July 7",
        "title": "Last Cabin Day",
        "subtitle": "Victory lap around Flathead",
        "detail": (
            "Final full day at the lake. Boat rides, jumping off the dock, and a big farewell "
            "dinner at the cabin before heading north toward Glacier the next day."
        ),
    },
    {
        "day": "Day 5",
        "date": "July 8",
        "title": "Move to Glacier Basecamp",
        "subtitle": "Check into the Whitefish Airbnb",
        "detail": (
            "Drive north toward the Whitefish area and check into the Airbnb. Settle in, stock "
            "the fridge, fire up the grill, and relax on the deck while gearing up for Glacier adventures."
        ),
        "linkLabel": "Open Airbnb",
        "linkHref": "https://www.airbnb.com/rooms/24161771?unique_share_id=4eda026b-8b53-493b-a3db-64d38365b4e0&viralityEntryPoint=1&s=76",
    },
    {
        "day": "Day 6",
        "date": "July 9",
        "title": "Going-to-the-Sun Road",
        "subtitle": "The iconic Glacier drive",
        "detail": (
            "Enter Glacier National Park early and drive the full Going-to-the-Sun Road. Stop at "
            "Logan Pass, scenic overlooks, waterfalls, and short alpine walks. This is the cinematic big-view day."
        ),
    },
    {
        "day": "Day 7",
        "date": "July 10",
        "title": "Hidden Lake Hike Day",
        "subtitle": "Moderate scenic trail from Logan Pass",
        "detail": (
            "Locking in Hidden Lake Overlook as the featured hike. It is a classic Glacier moderate "
            "with alpine views, boardwalk sections, and a strong payoff without turning the day into a total sufferfest. "
            "Pack lunch, start early, and let this be the signature hike of the trip."
        ),
        "linkLabel": "View on AllTrails",
        "linkHref": "https://www.alltrails.com/trail/us/montana/hidden-lake-overlook",
    },
    {
        "day": "Day 8",
        "date": "July 11",
        "title": "Head Home",
        "subtitle": "Coffee and departure",
        "detail": (
            "Final breakfast at the Airbnb before heading to the airport. Camera rolls full, legs "
            "pleasantly tired, and the group chat already plotting the next trip."
        ),
    },
]

MISSION_CARDS = [
    {"title": "Flathead Boat Ops", "subtitle": "Lake days and dock energy", "tag": "WATER"},
    {"title": "Cabin Grill Command", "subtitle": "Nightly firepower", "tag": "FIRE"},
    {"title": "Sun Road Recon", "subtitle": "Iconic Glacier drive", "tag": "ROAD"},
    {"title": "Hidden Lake Mission", "subtitle": "Signature hike day", "tag": "HIKE"},
]

WEATHER_MOCK = [
    {"day": "Thu", "icon": "SUN", "hi": 74, "lo": 48, "label": "Bluebird"},
    {"day": "Fri", "icon": "MIX", "hi": 72, "lo": 47, "label": "Partly sunny"},
    {"day": "Sat", "icon": "WARM", "hi": 76, "lo": 50, "label": "Warm window"},
    {"day": "Sun", "icon": "SHOW", "hi": 70, "lo": 49, "label": "Afternoon mix"},
]

PHOTO_PANELS = [
    {
        "title": "Flathead Lake Basecamp",
        "image": "https://images.unsplash.com/photo-1506744038136-46273834b3fb?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "title": "Going-to-the-Sun Road",
        "image": "https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1200&q=80",
    },
    {
        "title": "Hidden Lake Overlook",
        "image": "https://images.unsplash.com/photo-1441974231531-c6227db76b6e?auto=format&fit=crop&w=1200&q=80",
    },
]

TARGET_DATE = "2026-07-04T08:00:00"


def get_time_remaining(target_date: str, now: datetime | None = None) -> dict[str, int]:
    try:
        parsed_target = datetime.fromisoformat(target_date.replace("Z", "+00:00"))
    except ValueError:
        return {"days": 0, "hours": 0, "minutes": 0, "seconds": 0}

    current_time = now or datetime.now(parsed_target.tzinfo)

    if current_time.tzinfo is None and parsed_target.tzinfo is not None:
        current_time = current_time.replace(tzinfo=parsed_target.tzinfo)
    elif current_time.tzinfo is not None and parsed_target.tzinfo is None:
        parsed_target = parsed_target.replace(tzinfo=current_time.tzinfo)

    diff = parsed_target - current_time
    total_seconds = int(diff.total_seconds())

    if total_seconds <= 0:
        return {"days": 0, "hours": 0, "minutes": 0, "seconds": 0}

    days, remainder = divmod(total_seconds, 24 * 60 * 60)
    hours, remainder = divmod(remainder, 60 * 60)
    minutes, seconds = divmod(remainder, 60)

    return {"days": days, "hours": hours, "minutes": minutes, "seconds": seconds}


def _build_missions_html() -> str:
    cards = []
    for item in MISSION_CARDS:
        cards.append(
            """
            <article class="mission-card reveal">
              <div class="mission-tag">{tag}</div>
              <h3>{title}</h3>
              <p>{subtitle}</p>
            </article>
            """.format(
                tag=escape(item["tag"]),
                title=escape(item["title"]),
                subtitle=escape(item["subtitle"]),
            )
        )
    return "".join(cards)


def _build_weather_html() -> str:
    tiles = []
    for item in WEATHER_MOCK:
        tiles.append(
            """
            <div class="weather-tile">
              <div class="micro-label">{day}</div>
              <div class="weather-code">{icon}</div>
              <div class="weather-temp">{hi} / {lo}</div>
              <div class="weather-note">{label}</div>
            </div>
            """.format(
                day=escape(item["day"]),
                icon=escape(item["icon"]),
                hi=item["hi"],
                lo=item["lo"],
                label=escape(item["label"]),
            )
        )
    return "".join(tiles)


def _build_itinerary_html() -> str:
    cards = []
    for index, item in enumerate(TRIP_STOPS):
        link_html = ""
        if item.get("linkHref"):
            link_html = """
              <a class="inline-link" href="{href}" target="_blank" rel="noreferrer">{label}</a>
            """.format(
                href=escape(item["linkHref"], quote=True),
                label=escape(item.get("linkLabel", "Open link")),
            )

        cards.append(
            """
            <article class="itinerary-card reveal {opened}">
              <button class="itinerary-button" type="button">
                <div class="day-pill">
                  <span>{day}</span>
                  <strong>Trip</strong>
                </div>
                <div class="itinerary-main">
                  <div class="micro-label accent">{date}</div>
                  <h3>{title}</h3>
                  <p>{subtitle}</p>
                </div>
                <div class="chevron">+</div>
              </button>
              <div class="itinerary-detail">
                <p>{detail}</p>
                {link_html}
              </div>
            </article>
            """.format(
                opened="is-open" if index == 0 else "",
                day=escape(item["day"]),
                date=escape(item["date"]),
                title=escape(item["title"]),
                subtitle=escape(item["subtitle"]),
                detail=escape(item["detail"]),
                link_html=link_html,
            )
        )
    return "".join(cards)


def _build_photo_html() -> str:
    panels = []
    for index, panel in enumerate(PHOTO_PANELS, start=1):
        panels.append(
            """
            <article class="photo-panel reveal">
              <img src="{image}" alt="{title}" />
              <div class="photo-overlay"></div>
              <div class="photo-copy">
                <div class="micro-label">Panel {index}</div>
                <h3>{title}</h3>
              </div>
            </article>
            """.format(
                image=escape(panel["image"], quote=True),
                title=escape(panel["title"]),
                index=index,
            )
        )
    return "".join(panels)


def build_html() -> str:
    initial_countdown = get_time_remaining(TARGET_DATE)
    countdown_json = json.dumps(initial_countdown)

    return f"""
<!doctype html>
<html>
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <style>
    :root {{
      --bg: #102419;
      --bg-deep: #08140d;
      --card: rgba(20, 48, 36, 0.88);
      --card-soft: rgba(10, 23, 17, 0.45);
      --line: rgba(224, 244, 230, 0.14);
      --text: #f5f8f2;
      --muted: rgba(245, 248, 242, 0.72);
      --faint: rgba(245, 248, 242, 0.54);
      --accent: #bce4c2;
      --accent-strong: #def6ca;
      --button: #f6f3eb;
      --button-text: #102419;
      --shadow: 0 28px 70px rgba(0, 0, 0, 0.28);
    }}

    * {{ box-sizing: border-box; }}
    html {{ scroll-behavior: smooth; }}
    body {{
      margin: 0;
      color: var(--text);
      font-family: "Avenir Next", "Trebuchet MS", sans-serif;
      background:
        radial-gradient(circle at top, rgba(173, 230, 196, 0.22), transparent 34%),
        linear-gradient(180deg, rgba(8, 28, 20, 0.18), rgba(8, 28, 20, 0.88)),
        var(--bg);
    }}

    a {{ color: inherit; text-decoration: none; }}
    button {{ font: inherit; }}

    .page {{
      min-height: 100vh;
      background: linear-gradient(180deg, rgba(7, 18, 12, 0.06), rgba(7, 18, 12, 1));
    }}

    .hero {{
      position: relative;
      overflow: hidden;
      isolation: isolate;
      min-height: 980px;
    }}

    .hero::before {{
      content: "";
      position: absolute;
      inset: 0;
      background:
        linear-gradient(180deg, rgba(255,255,255,0.02), rgba(0,0,0,0.54)),
        url("https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=2000&q=80") center/cover no-repeat;
      transform: scale(1.03);
      z-index: -2;
    }}

    .hero::after {{
      content: "";
      position: absolute;
      inset: 0;
      background:
        radial-gradient(circle at top, rgba(173, 230, 196, 0.2), transparent 35%),
        linear-gradient(180deg, rgba(8, 28, 20, 0.08), rgba(8, 28, 20, 0.76));
      z-index: -1;
    }}

    .shell {{
      width: min(1240px, calc(100% - 32px));
      margin: 0 auto;
    }}

    .hero-shell {{
      padding: 56px 0 80px;
    }}

    .eyebrow {{
      display: inline-flex;
      align-items: center;
      gap: 10px;
      border: 1px solid var(--line);
      border-radius: 999px;
      background: rgba(255, 255, 255, 0.08);
      backdrop-filter: blur(10px);
      padding: 12px 18px;
      font-size: 14px;
      color: rgba(255,255,255,0.92);
    }}

    .eyebrow-dot {{
      width: 9px;
      height: 9px;
      border-radius: 50%;
      background: var(--accent-strong);
      box-shadow: 0 0 18px rgba(222, 246, 202, 0.75);
    }}

    h1 {{
      margin: 24px 0 0;
      max-width: 900px;
      font-size: clamp(56px, 8vw, 104px);
      line-height: 0.93;
      letter-spacing: -0.05em;
      font-weight: 700;
    }}

    .hero-copy {{
      margin-top: 24px;
      max-width: 760px;
      font-size: clamp(18px, 2vw, 24px);
      line-height: 1.7;
      color: var(--muted);
    }}

    .button-row {{
      display: flex;
      flex-wrap: wrap;
      gap: 14px;
      margin-top: 32px;
    }}

    .button {{
      border-radius: 18px;
      border: 1px solid rgba(255,255,255,0.18);
      padding: 18px 26px;
      cursor: pointer;
      transition: transform 0.18s ease, background 0.18s ease;
    }}

    .button:hover {{ transform: translateY(-1px); }}

    .button-primary {{
      background: var(--button);
      color: var(--button-text);
      border: none;
      font-weight: 700;
    }}

    .button-secondary {{
      background: rgba(255, 255, 255, 0.1);
      color: white;
    }}

    .countdown-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 16px;
      max-width: 840px;
      margin-top: 48px;
    }}

    .stat-card {{
      border-radius: 28px;
      border: 1px solid rgba(255,255,255,0.2);
      background: rgba(255,255,255,0.1);
      backdrop-filter: blur(14px);
      box-shadow: var(--shadow);
      padding: 28px 18px;
      text-align: center;
    }}

    .stat-value {{
      font-size: clamp(38px, 5vw, 68px);
      font-weight: 700;
      letter-spacing: -0.04em;
    }}

    .stat-label {{
      margin-top: 10px;
      text-transform: uppercase;
      letter-spacing: 0.28em;
      font-size: 12px;
      color: rgba(255,255,255,0.7);
    }}

    .dashboard {{
      display: grid;
      grid-template-columns: 1.1fr 0.9fr;
      gap: 18px;
      margin-top: 40px;
      max-width: 1120px;
    }}

    .glass-card, .section-card {{
      border-radius: 30px;
      border: 1px solid var(--line);
      background: var(--card-soft);
      backdrop-filter: blur(14px);
      box-shadow: var(--shadow);
    }}

    .glass-card {{
      padding: 24px;
    }}

    .section-card {{
      overflow: hidden;
      background: rgba(25, 61, 46, 0.95);
    }}

    .section-head {{
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: center;
      margin-bottom: 18px;
    }}

    .micro-label {{
      text-transform: uppercase;
      letter-spacing: 0.25em;
      font-size: 11px;
      color: rgba(188, 228, 194, 0.72);
    }}

    .micro-label.accent {{
      color: rgba(188, 228, 194, 0.88);
    }}

    .tiny-note {{
      font-size: 12px;
      color: rgba(255,255,255,0.64);
    }}

    .weather-grid {{
      display: grid;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      gap: 12px;
    }}

    .weather-tile {{
      border-radius: 20px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.05);
      padding: 18px 12px;
      text-align: center;
    }}

    .weather-code {{
      margin-top: 10px;
      font-size: 26px;
      font-weight: 700;
      letter-spacing: 0.16em;
    }}

    .weather-temp {{
      margin-top: 10px;
      font-size: 15px;
    }}

    .weather-note {{
      margin-top: 8px;
      font-size: 11px;
      text-transform: uppercase;
      letter-spacing: 0.16em;
      color: rgba(188, 228, 194, 0.7);
    }}

    .sky-grid {{
      display: grid;
      grid-template-columns: repeat(2, minmax(0, 1fr));
      gap: 12px;
    }}

    .sky-tile {{
      border-radius: 20px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.05);
      padding: 18px;
    }}

    .sky-value {{
      margin-top: 10px;
      font-size: 32px;
      font-weight: 700;
      letter-spacing: -0.04em;
    }}

    .sky-copy {{
      margin-top: 12px;
      border-radius: 20px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.05);
      padding: 16px;
      font-size: 15px;
      line-height: 1.7;
      color: rgba(255,255,255,0.74);
    }}

    .content {{
      padding: 26px 0 72px;
    }}

    .section {{
      margin-top: 18px;
    }}

    .section h2 {{
      margin: 12px 0 0;
      font-size: clamp(34px, 4vw, 48px);
      letter-spacing: -0.04em;
      line-height: 1;
    }}

    .section-copy {{
      margin-top: 16px;
      max-width: 720px;
      font-size: 18px;
      line-height: 1.75;
      color: var(--faint);
    }}

    .mission-grid {{
      display: grid;
      gap: 16px;
      grid-template-columns: repeat(4, minmax(0, 1fr));
      margin-top: 28px;
    }}

    .mission-card {{
      min-height: 188px;
      border-radius: 28px;
      border: 1px solid var(--line);
      background: rgba(23, 56, 43, 1);
      box-shadow: var(--shadow);
      padding: 24px;
    }}

    .mission-tag {{
      display: inline-flex;
      align-items: center;
      justify-content: center;
      min-width: 64px;
      border-radius: 14px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.06);
      padding: 10px 14px;
      font-size: 11px;
      letter-spacing: 0.2em;
      color: var(--accent-strong);
    }}

    .mission-card h3, .itinerary-main h3, .photo-copy h3, .lodging-copy h3 {{
      margin: 18px 0 0;
      font-size: 28px;
      line-height: 1.05;
      letter-spacing: -0.03em;
    }}

    .mission-card p, .itinerary-main p, .lodging-copy p {{
      margin: 14px 0 0;
      font-size: 16px;
      line-height: 1.7;
      color: rgba(255,255,255,0.72);
    }}

    .itinerary-stack {{
      display: grid;
      gap: 16px;
      margin-top: 28px;
    }}

    .itinerary-card {{
      border-radius: 28px;
      border: 1px solid var(--line);
      background: rgba(23, 56, 43, 0.92);
      overflow: hidden;
      box-shadow: var(--shadow);
    }}

    .itinerary-button {{
      width: 100%;
      border: none;
      color: inherit;
      background: transparent;
      display: grid;
      grid-template-columns: 88px 1fr 36px;
      gap: 18px;
      padding: 24px;
      text-align: left;
      cursor: pointer;
    }}

    .day-pill {{
      border-radius: 20px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.08);
      padding: 14px 10px;
      text-align: center;
    }}

    .day-pill span, .day-pill strong {{
      display: block;
    }}

    .day-pill span {{
      text-transform: uppercase;
      letter-spacing: 0.2em;
      font-size: 11px;
      color: rgba(255,255,255,0.64);
    }}

    .day-pill strong {{
      margin-top: 8px;
      font-size: 15px;
      font-weight: 700;
    }}

    .chevron {{
      align-self: center;
      justify-self: end;
      width: 32px;
      height: 32px;
      border-radius: 50%;
      display: grid;
      place-items: center;
      font-size: 22px;
      color: rgba(255,255,255,0.72);
      transition: transform 0.2s ease;
    }}

    .itinerary-detail {{
      display: none;
      border-top: 1px solid rgba(255,255,255,0.08);
      background: rgba(0,0,0,0.12);
      padding: 22px 24px 26px 130px;
    }}

    .itinerary-detail p {{
      margin: 0;
      font-size: 16px;
      line-height: 1.8;
      color: rgba(255,255,255,0.8);
    }}

    .itinerary-card.is-open .itinerary-detail {{
      display: block;
    }}

    .itinerary-card.is-open .chevron {{
      transform: rotate(45deg);
    }}

    .inline-link {{
      display: inline-flex;
      margin-top: 18px;
      border-radius: 14px;
      border: 1px solid rgba(255,255,255,0.15);
      background: rgba(255,255,255,0.1);
      padding: 12px 16px;
      font-size: 12px;
      letter-spacing: 0.16em;
      text-transform: uppercase;
      color: white;
    }}

    .lower-grid {{
      display: grid;
      gap: 22px;
      grid-template-columns: 0.95fr 1.05fr;
      margin-top: 38px;
    }}

    .lodging-card {{
      padding: 30px;
    }}

    .lodging-head {{
      display: flex;
      justify-content: space-between;
      gap: 18px;
      align-items: start;
    }}

    .lodging-badge {{
      border-radius: 20px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.06);
      padding: 14px 16px;
      font-size: 12px;
      letter-spacing: 0.16em;
      color: var(--accent-strong);
    }}

    .lodging-copy .sub {{
      margin-top: 10px;
      text-transform: uppercase;
      letter-spacing: 0.18em;
      font-size: 12px;
      color: rgba(255,255,255,0.56);
    }}

    .lodging-panel {{
      margin-top: 22px;
      border-radius: 22px;
      border: 1px solid var(--line);
      background: rgba(255,255,255,0.05);
      padding: 18px;
      font-size: 16px;
      line-height: 1.8;
      color: rgba(255,255,255,0.76);
    }}

    .solid-button {{
      display: inline-flex;
      margin-top: 22px;
      border-radius: 18px;
      background: white;
      color: #133225;
      padding: 15px 22px;
      font-weight: 700;
    }}

    .photo-card-head {{
      display: flex;
      justify-content: space-between;
      gap: 12px;
      align-items: center;
      padding: 28px 30px 12px;
    }}

    .photo-stack {{
      display: grid;
      gap: 12px;
      padding: 0 12px 12px;
    }}

    .photo-panel {{
      position: relative;
      height: 160px;
      overflow: hidden;
      border-radius: 22px;
      border: 1px solid var(--line);
    }}

    .photo-panel img {{
      position: absolute;
      inset: 0;
      width: 100%;
      height: 100%;
      object-fit: cover;
    }}

    .photo-overlay {{
      position: absolute;
      inset: 0;
      background: linear-gradient(90deg, rgba(0,0,0,0.6), rgba(0,0,0,0.18), transparent);
    }}

    .photo-copy {{
      position: relative;
      z-index: 1;
      display: flex;
      flex-direction: column;
      justify-content: end;
      height: 100%;
      padding: 18px;
    }}

    .reveal {{
      opacity: 0;
      transform: translateY(18px) scale(0.99);
      transition: opacity 0.45s ease, transform 0.45s ease;
    }}

    .reveal.in-view {{
      opacity: 1;
      transform: translateY(0) scale(1);
    }}

    @media (max-width: 1100px) {{
      .dashboard,
      .lower-grid,
      .mission-grid {{
        grid-template-columns: 1fr 1fr;
      }}
    }}

    @media (max-width: 820px) {{
      .hero {{
        min-height: auto;
      }}

      .hero-shell {{
        padding: 32px 0 56px;
      }}

      h1 {{
        font-size: clamp(42px, 14vw, 72px);
      }}

      .countdown-grid,
      .weather-grid,
      .mission-grid,
      .dashboard,
      .lower-grid {{
        grid-template-columns: 1fr;
      }}

      .sky-grid {{
        grid-template-columns: 1fr 1fr;
      }}

      .itinerary-button {{
        grid-template-columns: 1fr;
      }}

      .itinerary-detail {{
        padding: 0 24px 24px;
      }}
    }}

    @media (prefers-reduced-motion: reduce) {{
      html {{ scroll-behavior: auto; }}
      .button,
      .chevron,
      .reveal {{
        transition: none;
      }}
    }}
  </style>
</head>
<body>
  <div class="page">
    <section class="hero">
      <div class="shell hero-shell">
        <div class="eyebrow">
          <span class="eyebrow-dot"></span>
          Fielding Family Montana Trip | July 4-11, 2026
        </div>

        <h1>
          Flathead Lake.<br />
          Glacier.<br />
          Fielding family adventure loading.
        </h1>

        <p class="hero-copy">
          A summer countdown page for the Fielding family: Flathead boat days, cabin grilling,
          alpine drives, and Glacier National Park payoff views.
        </p>

        <div class="button-row">
          <button class="button button-primary" id="enter-mode">Enter Vacation Mode</button>
          <button class="button button-secondary" id="view-lineup">View Trip Lineup</button>
        </div>

        <div class="countdown-grid" id="countdown">
          <article class="stat-card">
            <div class="stat-value" data-unit="days">{initial_countdown["days"]}</div>
            <div class="stat-label">Days</div>
          </article>
          <article class="stat-card">
            <div class="stat-value" data-unit="hours">{initial_countdown["hours"]}</div>
            <div class="stat-label">Hours</div>
          </article>
          <article class="stat-card">
            <div class="stat-value" data-unit="minutes">{initial_countdown["minutes"]}</div>
            <div class="stat-label">Minutes</div>
          </article>
          <article class="stat-card">
            <div class="stat-value" data-unit="seconds">{initial_countdown["seconds"]}</div>
            <div class="stat-label">Seconds</div>
          </article>
        </div>

        <div class="dashboard">
          <article class="glass-card">
            <div class="section-head">
              <div class="micro-label">Weather Watch</div>
              <div class="tiny-note">Mock expedition panel</div>
            </div>
            <div class="weather-grid">
              {_build_weather_html()}
            </div>
          </article>

          <article class="glass-card">
            <div class="section-head">
              <div class="micro-label">Sky Window</div>
              <div class="tiny-note">Trip dashboard add-on</div>
            </div>
            <div class="sky-grid">
              <div class="sky-tile">
                <div class="micro-label">Sunrise</div>
                <div class="sky-value">5:47 AM</div>
                <div class="tiny-note">Mountain start</div>
              </div>
              <div class="sky-tile">
                <div class="micro-label">Sunset</div>
                <div class="sky-value">9:38 PM</div>
                <div class="tiny-note">Lake light lingers</div>
              </div>
            </div>
            <div class="sky-copy">
              This panel is styled as a live trip dashboard. Right now it uses polished mock data so the
              page feels finished, and it can be wired to real weather later.
            </div>
          </article>
        </div>
      </div>
    </section>

    <main class="shell content">
      <section class="section">
        <div class="micro-label">Trip Missions</div>
        <h2>Fielding Family Summer Run</h2>
        <div class="mission-grid">
          {_build_missions_html()}
        </div>
      </section>

      <section class="section" id="trip-lineup">
        <div class="micro-label">Trip Lineup</div>
        <h2>The week ahead</h2>
        <p class="section-copy">
          Lake days first, Glacier adventure second. The itinerary mirrors the flow of the trip from
          Flathead Lake to the mountains.
        </p>
        <div class="itinerary-stack">
          {_build_itinerary_html()}
        </div>
      </section>

      <section class="lower-grid">
        <article class="section-card lodging-card">
          <div class="lodging-head">
            <div class="lodging-copy">
              <div class="micro-label">Basecamp Card</div>
              <h3>Whitefish Airbnb</h3>
              <div class="sub">Glacier basecamp from July 8-11</div>
            </div>
            <div class="lodging-badge">HOME BASE</div>
          </div>

          <div class="lodging-panel">
            This is the move-north reset point: settle in Wednesday, grill that night, then use it as home
            base for Going-to-the-Sun Road and the Hidden Lake hike. It gives the second half of the trip a
            clean, organized basecamp feel.
          </div>

          <a class="solid-button" href="https://www.airbnb.com/rooms/24161771?unique_share_id=4eda026b-8b53-493b-a3db-64d38365b4e0&viralityEntryPoint=1&s=76" target="_blank" rel="noreferrer">
            View Airbnb
          </a>
        </article>

        <article class="section-card">
          <div class="photo-card-head">
            <div>
              <div class="micro-label">Photo Panels</div>
              <h3>Fielding family mood board</h3>
            </div>
            <div class="tiny-note">Scenic stack</div>
          </div>
          <div class="photo-stack">
            {_build_photo_html()}
          </div>
        </article>
      </section>
    </main>
  </div>

  <script>
    const targetDate = "2026-07-04T08:00:00";
    const initialCountdown = {countdown_json};

    function getTimeRemaining(targetDateValue, now = new Date()) {{
      const diff = new Date(targetDateValue).getTime() - now.getTime();
      if (Number.isNaN(diff) || diff <= 0) {{
        return {{ days: 0, hours: 0, minutes: 0, seconds: 0 }};
      }}

      return {{
        days: Math.floor(diff / (1000 * 60 * 60 * 24)),
        hours: Math.floor((diff / (1000 * 60 * 60)) % 24),
        minutes: Math.floor((diff / (1000 * 60)) % 60),
        seconds: Math.floor((diff / 1000) % 60),
      }};
    }}

    function renderCountdown(values) {{
      Object.entries(values).forEach(([key, value]) => {{
        const node = document.querySelector(`[data-unit="${{key}}"]`);
        if (node) node.textContent = value;
      }});
    }}

    renderCountdown(initialCountdown);
    window.setInterval(() => {{
      renderCountdown(getTimeRemaining(targetDate));
    }}, 1000);

    document.querySelectorAll(".itinerary-card").forEach((card) => {{
      const button = card.querySelector(".itinerary-button");
      button.addEventListener("click", () => {{
        card.classList.toggle("is-open");
      }});
    }});

    const lineupSection = document.getElementById("trip-lineup");
    document.getElementById("view-lineup").addEventListener("click", () => {{
      lineupSection.scrollIntoView({{ behavior: "smooth", block: "start" }});
    }});

    document.getElementById("enter-mode").addEventListener("click", () => {{
      window.scrollTo({{ top: 0, behavior: "smooth" }});
    }});

    const observer = new IntersectionObserver((entries) => {{
      entries.forEach((entry) => {{
        if (entry.isIntersecting) {{
          entry.target.classList.add("in-view");
          observer.unobserve(entry.target);
        }}
      }});
    }}, {{ threshold: 0.2 }});

    document.querySelectorAll(".reveal").forEach((node) => observer.observe(node));
  </script>
</body>
</html>
"""


def main() -> None:
    st.set_page_config(page_title="Montana Trip Countdown", layout="wide")
    st.markdown(
        """
        <style>
          .block-container {
            padding: 0;
            max-width: none;
          }
          header[data-testid="stHeader"] {
            display: none;
          }
        </style>
        """,
        unsafe_allow_html=True,
    )
    components.html(build_html(), height=3200, scrolling=True)


if __name__ == "__main__":
    main()
