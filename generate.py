import os

OUTPUT_FILE = "docs/ferencvaros.ics"

MATCHES = [
    # --- Felkészülési mérkőzések ---
    {"emoji": "🤝⚽️", "competition": "Felkészülési mérkőzés", "date": "2026-06-28", "time": "17:00", "home": "Ferencvárosi TC", "away": "FK Sabah",    "location": "Wörgl, Sportzentrum"},
    {"emoji": "🤝⚽️", "competition": "Felkészülési mérkőzés", "date": "2026-07-01", "time": "17:30", "home": "Ferencvárosi TC", "away": "Qarabag FK",  "location": "Kirchdorf, Leerbergarena"},
    {"emoji": "🤝⚽️", "competition": "Felkészülési mérkőzés", "date": "2026-08-08", "time": "19:00", "home": "Ferencvárosi TC", "away": "Real Madrid", "location": "Budapest, Groupama Aréna"},

    # --- UEFA Európa Liga – 1. kör ---
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 1. kör (1. mérkőzés)", "date": "2026-07-09", "time": "20:00", "home": "FK Vojvodina",    "away": "Ferencvárosi TC", "location": "Novi Sad, Stadion Karadjordje"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 1. kör (2. mérkőzés)", "date": "2026-07-16", "time": "20:15", "home": "Ferencvárosi TC", "away": "FK Vojvodina",    "location": "Budapest, Groupama Aréna"},

    # --- UEFA Európa Liga – 2. kör ---
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 2. kör (1. mérkőzés)", "date": "2026-07-23", "time": "20:00", "home": "FC Twente",        "away": "Ferencvárosi TC", "location": "Enschede, FC Twente Stadion"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 2. kör (2. mérkőzés)", "date": "2026-07-30", "time": "20:30", "home": "Ferencvárosi TC", "away": "FC Twente",        "location": "Budapest, Groupama Aréna"},

    # --- UEFA Európa Liga – 3. kör ---
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 3. kör (1. mérkőzés)", "date": "2026-08-05", "time": "20:15", "home": "Ferencvárosi TC", "away": "Górnik Zabrze",   "location": "Budapest, Groupama Aréna"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – 3. kör (2. mérkőzés)", "date": "2026-08-13", "time": "19:00", "home": "Górnik Zabrze",   "away": "Ferencvárosi TC", "location": "Zabrze, Arena Zabrze"},

    # --- UEFA Európa Liga – Playoff ---
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Playoff (1. mérkőzés)", "date": "2026-08-20", "time": "19:00", "home": "Trabzonspor",     "away": "Ferencvárosi TC", "location": "Trabzon, Papara Park"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Playoff (2. mérkőzés)", "date": "2026-08-27", "time": "20:30", "home": "Ferencvárosi TC", "away": "Trabzonspor",     "location": "Budapest, Ferencváros Stadion"},

    # --- UEFA Európa Liga – Ligaszakasz ---
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 1. forduló", "date": "2026-09-17", "time": "21:00", "home": "Celtic FC",          "away": "Ferencvárosi TC",   "location": "Glasgow, Celtic Park"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 2. forduló", "date": "2026-10-15", "time": "21:00", "home": "Ferencvárosi TC",     "away": "FC Viktoria Plzeň", "location": "Budapest, Groupama Aréna"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 3. forduló", "date": "2026-10-22", "time": "18:45", "home": "Ferencvárosi TC",     "away": "SCU Torreense",     "location": "Budapest, Groupama Aréna"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 4. forduló", "date": "2026-11-05", "time": "18:45", "home": "AC Milan",            "away": "Ferencvárosi TC",   "location": "Milánó, San Siro"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 5. forduló", "date": "2026-11-26", "time": "21:00", "home": "Ferencvárosi TC",     "away": "NK Celje",          "location": "Budapest, Groupama Aréna"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 6. forduló", "date": "2026-12-10", "time": "21:00", "home": "KKS Lech Poznań",     "away": "Ferencvárosi TC",   "location": "Poznań, Stadion Miejski"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 7. forduló", "date": "2027-01-21", "time": "18:45", "home": "Ferencvárosi TC",     "away": "Juventus",          "location": "Budapest, Groupama Aréna"},
    {"emoji": "🌍🏆", "competition": "UEFA Európa Liga – Ligaszakasz, 8. forduló", "date": "2027-01-28", "time": "21:00", "home": "TSG 1899 Hoffenheim", "away": "Ferencvárosi TC",   "location": "Sinsheim, PreZero Arena"},

    # --- MOL Magyar Kupa ---
    {"emoji": "🇭🇺🏆", "competition": "MOL Magyar Kupa", "date": "2026-09-12", "time": "13:00", "home": "DEAC", "away": "Ferencvárosi TC", "location": "Debrecen, Debreceni Egyetemi AC Sporttelep"},
    {"emoji": "🇭🇺🏆", "competition": "MOL Magyar Kupa", "date": "2026-10-28", "time": "12:30", "home": "Bicskei TC", "away": "Ferencvárosi TC", "location": "Bicske, Bicskei TC Sporttelep"},
    {"emoji": "🇭🇺🏆 Döntő", "competition": "MOL Magyar Kupa – döntő", "date": "2027-05-08", "time": "19:30", "home": "Magyar Kupa", "away": "Döntő", "location": "Budapest, Puskás Aréna"},
    {"emoji": "🇭🇺🏆", "competition": "MOL Magyar Kupa", "date": "2027-02-10", "time": "14:00", "home": "Pécsi MFC", "away": "Ferencvárosi TC", "location": "Pécs, PMFC Stadion"},

    # --- OTP Bank Liga ---
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 1. forduló",  "date": "2026-07-26", "time": "20:00", "home": "Paksi FC",                 "away": "Ferencvárosi TC",         "location": "Paks, Paksi FC Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 2. forduló",  "date": "2026-08-02", "time": "17:30", "home": "Ferencvárosi TC",          "away": "Vasas FC",                "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 3. forduló",  "date": "2026-09-03", "time": "19:30", "home": "ETO FC",                   "away": "Ferencvárosi TC",         "location": "Győr, ETO Park"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 4. forduló",  "date": "2026-08-17", "time": "17:30", "home": "ZTE FC",                   "away": "Ferencvárosi TC",         "location": "Zalaegerszeg, ZTE Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 5. forduló",  "date": "2026-12-03", "time": "17:45", "home": "Ferencvárosi TC",          "away": "Kispest–Honvéd FC",       "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 6. forduló",  "date": "2026-08-30", "time": "19:00", "home": "Puskás Akadémia FC",       "away": "Ferencvárosi TC",         "location": "Felcsút, Pancho Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 7. forduló",  "date": "2026-09-06", "time": "17:45", "home": "Ferencvárosi TC",          "away": "Újpest FC",               "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 8. forduló",  "date": "2026-09-20", "time": "19:30", "home": "Nyíregyháza Spartacus FC", "away": "Ferencvárosi TC",         "location": "Nyíregyháza, Városi Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 9. forduló",  "date": "2026-10-10", "time": "17:00", "home": "Ferencvárosi TC",          "away": "DVSC",                    "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 10. forduló", "date": "2026-10-18", "time": "18:00", "home": "Kisvárda Master Good",     "away": "Ferencvárosi TC",         "location": "Kisvárda, Várkerti Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 11. forduló", "date": "2026-10-25", "time": "18:00", "home": "Ferencvárosi TC",          "away": "MTK Budapest",            "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 12. forduló", "date": "2026-11-01", "time": "16:00", "home": "Ferencvárosi TC",          "away": "Paksi FC",                "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 13. forduló", "date": "2026-11-08", "time": "19:00", "home": "Vasas FC",                 "away": "Ferencvárosi TC",         "location": "Budapest, Illovszky Rudolf Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 14. forduló", "date": "2026-11-21", "time": "18:30", "home": "Ferencvárosi TC",          "away": "ETO FC",                  "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 15. forduló", "date": "2026-11-29", "time": "14:15", "home": "Ferencvárosi TC",          "away": "ZTE FC",                  "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 16. forduló", "date": "2026-12-14", "time": "19:30", "home": "Ferencvárosi TC",          "away": "Puskás Akadémia FC",      "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 17. forduló", "date": "2026-12-06", "time": "19:00", "home": "Kispest–Honvéd FC",        "away": "Ferencvárosi TC",         "location": "Budapest, Bozsik Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 18. forduló", "date": "2026-12-19", "time": "18:30", "home": "Újpest FC",                "away": "Ferencvárosi TC",         "location": "Budapest, Szusza Ferenc Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 19. forduló", "date": "2027-01-30", "time": "18:00", "home": "Ferencvárosi TC",          "away": "ZTE FC",                  "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 20. forduló", "date": "2027-02-06", "time": "18:00", "home": "DVSC",                     "away": "Ferencvárosi TC",         "location": "Debrecen, Nagyerdei Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 21. forduló", "date": "2027-02-13", "time": "18:00", "home": "Ferencvárosi TC",          "away": "Paksi FC",                "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 22. forduló", "date": "2027-02-20", "time": "18:00", "home": "MTK Budapest",             "away": "Ferencvárosi TC",         "location": "Budapest, Új Hidegkuti Nándor Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 23. forduló", "date": "2027-02-27", "time": "18:00", "home": "Paksi FC",                 "away": "Ferencvárosi TC",         "location": "Paks, Paksi FC Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 24. forduló", "date": "2027-03-06", "time": "18:00", "home": "Ferencvárosi TC",          "away": "Vasas FC",                "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 25. forduló", "date": "2027-03-13", "time": "18:00", "home": "ETO FC",                   "away": "Ferencvárosi TC",         "location": "Győr, ETO Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 26. forduló", "date": "2027-03-20", "time": "18:00", "home": "ZTE FC",                   "away": "Ferencvárosi TC",         "location": "Zalaegerszeg, ZTE Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 27. forduló", "date": "2027-04-03", "time": "18:00", "home": "Ferencvárosi TC",          "away": "Újpest FC",               "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 28. forduló", "date": "2027-04-10", "time": "18:00", "home": "Puskás Akadémia FC",       "away": "Ferencvárosi TC",         "location": "Felcsút, Pancho Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 29. forduló", "date": "2027-04-17", "time": "18:00", "home": "Ferencvárosi TC",          "away": "Kispest–Honvéd FC",       "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 30. forduló", "date": "2027-04-24", "time": "18:00", "home": "Nyíregyháza Spartacus FC", "away": "Ferencvárosi TC",         "location": "Nyíregyháza, Városi Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 31. forduló", "date": "2027-05-01", "time": "18:00", "home": "Ferencvárosi TC",          "away": "MTK Budapest",            "location": "Budapest, Groupama Aréna"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 32. forduló", "date": "2027-05-15", "time": "18:00", "home": "Kisvárda Master Good",     "away": "Ferencvárosi TC",         "location": "Kisvárda, Várkerti Stadion"},
    {"emoji": "⚽️", "competition": "OTP Bank Liga, 33. forduló", "date": "2027-05-22", "time": "18:00", "home": "Ferencvárosi TC",          "away": "DVSC",                    "location": "Budapest, Groupama Aréna"},
]

def generate_ics(matches):
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        "PRODID:-//Ferencvárosi TC 2026/27//HU",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        "X-WR-CALNAME:Ferencvárosi TC 2026/27",
        "X-WR-TIMEZONE:Europe/Budapest",
        "BEGIN:VTIMEZONE",
        "TZID:Europe/Budapest",
        "BEGIN:STANDARD",
        "TZOFFSETFROM:+0200",
        "TZOFFSETTO:+0100",
        "TZNAME:CET",
        "DTSTART:19701025T030000",
        "RRULE:FREQ=YEARLY;BYDAY=-1SU;BYMONTH=10",
        "END:STANDARD",
        "BEGIN:DAYLIGHT",
        "TZOFFSETFROM:+0100",
        "TZOFFSETTO:+0200",
        "TZNAME:CEST",
        "DTSTART:19700329T020000",
        "RRULE:FREQ=YEARLY;BYDAY=-1SU;BYMONTH=3",
        "END:DAYLIGHT",
        "END:VTIMEZONE",
    ]
    for i, m in enumerate(matches):
        date_str = m["date"].replace("-", "")
        h, mi = m["time"].split(":")
        end_h = (int(h) + 2) % 24
        uid = f"fradi-{m['date']}-{i}@ftc"
        summary = f"{m['emoji']}{m['home']} – {m['away']}"
        lines += [
            "BEGIN:VEVENT",
            f"UID:{uid}",
            f"DTSTART;TZID=Europe/Budapest:{date_str}T{int(h):02d}{mi}00",
            f"DTEND;TZID=Europe/Budapest:{date_str}T{end_h:02d}{mi}00",
            f"SUMMARY:{summary}",
            f"LOCATION:{m['location']}",
            f"DESCRIPTION:{m['competition']}",
            "END:VEVENT",
        ]
    lines.append("END:VCALENDAR")
    return "\r\n".join(lines)

if __name__ == "__main__":
    os.makedirs("docs", exist_ok=True)
    matches = sorted(MATCHES, key=lambda x: (x["date"], x["time"]))
    ics = generate_ics(matches)
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        f.write(ics)
    print(f"Kész! {len(matches)} mérkőzés mentve.")
