# Slate for THE SATURDAY LEDGER — news-image-20261128.
# Pictured 13 verified firsthand at build time against AP / Reuters / AFP /
# AAP / CNA wires. Rev 7 (2026-11-29): every ALSO brief re-verified
# firsthand one by one; 9 briefs failed the Saturday test (wrong day or no
# Saturday source) and were swapped for verified Saturday stories
# (Gaza City, Tokyo NHK, Columbus, Philadelphia, Mrauk-U, Milan, Bologna,
# Madrid, Ipswich); region counts recounted from the final 40; header
# region total corrected 10 -> 9. Saturday 28 November 2026 only; other
# days' stories are named in DATE_CHECK as exclusions, never as the day's.

TOP_LEFT = "THE SATURDAY LEDGER \u2014 THE WORLD IN ONE DAY"
TOP_RIGHT = "40 STORIES \u00b7 9 REGIONS \u00b7 ALL FROM SATURDAY 28 NOVEMBER 2026"
TITLE = "Saturday 28 November 2026"
KICKER = ("A blast beside an Afghan school kills 10 \u00b7 Taiwan and Victoria vote "
          "\u00b7 Russia claims 1,246 drones downed")

REGIONS = [("EUROPE", 12, "#274b8f"), ("EAST ASIA", 4, "#b02a30"),
           ("S. & C. ASIA", 3, "#8a6d1f"), ("SE ASIA", 3, "#1e7a46"),
           ("MIDDLE EAST", 5, "#7a4a21"), ("AFRICA", 4, "#5b3a8a"),
           ("AMERICAS", 7, "#1f6f8f"), ("OCEANIA", 1, "#c2540a"),
           ("WORLD", 1, "#444444")]

STATS = [("10 dead", "KUNAR BLAST \u2014 110 MORE HURT"),
         ("1,246", "DRONES RUSSIA CLAIMS DOWNED"),
         ("11\u201310", "TAIWAN: KMT\u2013DPP SEATS OF 22"),
         ("12 yrs", "OF LABOR END IN VICTORIA"),
         ("$13.1bn", "BLACK FRIDAY ONLINE RECORD"),
         ("100th", "MACY'S PARADE, TWO DAYS LATE")]

TIMELINE = [("05:30", "Kunar depot blast"), ("06:19", "Drones hit Kyiv"),
            ("09:42", "Kerch bridge attacked"), ("13:15", "Kamchatka quake"),
            ("13:30", "Macy's parade steps off"),
            ("16:20", "Taiwan count final"), ("20:00", "Libertadores final")]

# scene key, number, place, chip, tag (in-art verdict bar), section, headline,
# deck, source
HEROES = [
    ("kunar", 1, "KUNAR, AFGHANISTAN", "OFFICIAL", "10 DEAD \u00b7 110 HURT",
     "S. & C. ASIA \u00b7 DISASTER", "Blast Beside a School Kills 10",
     "A mining-explosives depot blew up beside a primary and middle school "
     "in Asadabad. Officials blame negligence at the depot; most of the 110 "
     "hurt are children.",
     "Interior Ministry \u00b7 AP, Reuters"),
    ("taipei", 2, "TAIPEI, TAIWAN", "OFFICIAL", "KMT 11 \u00b7 DPP 10 \u00b7 IND. 1",
     "EAST ASIA \u00b7 ELECTION", "KMT Holds Taipei as DPP Doubles",
     "Chiang Wan-an is re-elected Taipei mayor with 53.7%. The DPP takes 10 "
     "of 22 cities and counties, up from five, and flips Taichung. "
     "The nuclear referendum passes.",
     "Election Commission \u00b7 CNA, AP"),
    ("kyiv", 3, "KYIV, UKRAINE", "CLAIM", "1,246 DOWNED \u2014 MOSCOW'S CLAIM",
     "EUROPE \u00b7 WAR", "Russia Claims 1,246 Drones Downed",
     "Moscow calls it a near-record night; the figure is unverified. Kyiv "
     "says it stopped 141 of 162 incoming drones; at least 10 civilians "
     "were reported killed.",
     "Defence ministries \u00b7 AP, Reuters"),
]

MIDS = [
    ("moebye", 4, "MOE BYE, MYANMAR", "REPORTED", "21 DEAD \u2014 RESCUERS",
     "SE ASIA \u00b7 WAR", "Air Strike Hits a Wedding",
     "Rescuers count 21 dead, five of them children, at a Moe Bye wedding; "
     "35+ hurt.",
     "Rescuers \u00b7 AFP, BBC"),
    ("melbourne", 5, "MELBOURNE, AUSTRALIA", "CONFIRMED", "WILSON, 51ST PREMIER",
     "OCEANIA \u00b7 ELECTION", "Labor Swept Out After 12 Years",
     "Coalition landslide: Jess Wilson, 36, becomes premier; Carroll "
     "loses his own seat.",
     "AAP \u00b7 ABC"),
    ("jerusalem", 6, "JERUSALEM, ISRAEL", "REPORTED", "OFFER \u2014 NOT ACCEPTED",
     "MIDDLE EAST \u00b7 POLITICS", "Netanyahu Offers Rival First Turn",
     "He offers Eisenkot the premiership first in a rotation. Not "
     "accepted; talks Sunday.",
     "Reuters \u00b7 CNN"),
    ("riyadh", 7, "RIYADH, SAUDI ARABIA", "REPORTED", "MISSILE INTERCEPTED",
     "MIDDLE EAST \u00b7 WAR", "Houthi Missile Aimed at Riyadh Downed",
     "Saudi defences intercept a ballistic missile; Houthis report "
     "strikes on Sanaa.",
     "AP \u00b7 Reuters"),
    ("falklands", 8, "SOUTH ATLANTIC", "OFFICIAL", "TRIBUNAL VOTES 18\u20133",
     "EUROPE \u00b7 LAW", "Tribunal Rejects Argentina on Oil",
     "Judges vote 18\u20133 not to halt UK drilling, clearing the Sea "
     "Lion oil project.",
     "Reuters \u00b7 UN News"),
    ("blackfriday", 9, "NEW YORK, US", "CONFIRMED", "RECORD $13.1BN ONLINE",
     "AMERICAS \u00b7 BUSINESS", "Black Friday Spend Hits $13.1bn",
     "Adobe counts Friday's online takings up 11.1% to a record, "
     "reported Saturday.",
     "Adobe Analytics \u00b7 Reuters"),
    ("crete", 10, "CRETE, GREECE", "OFFICIAL", "~1,000 RESCUED IN A DAY",
     "EUROPE \u00b7 MIGRATION", "About 1,000 Rescued off Crete",
     "Rescues in a dozen operations around Gavdos; two bodies "
     "found, 41 on one boat.",
     "Coast Guard \u00b7 Reuters"),
    ("macys", 11, "NEW YORK, US", "CONFIRMED", "100TH PARADE MARCHES",
     "AMERICAS \u00b7 CULTURE", "Macy's 100th Parade Marches Late",
     "Steps off Saturday after Thursday's storm forced the first "
     "postponement ever.",
     "Macy's \u00b7 AP"),
    ("montevideo", 12, "MONTEVIDEO, URUGUAY", "CONFIRMED", "SOSA SCORES THE WINNER",
     "AMERICAS \u00b7 SPORT", "Palmeiras Win the Libertadores",
     "Sosa scores as Palmeiras beat Estudiantes in the final in "
     "Montevideo.",
     "Flashscore \u00b7 CONMEBOL"),
    ("pretoria", 13, "PRETORIA, SOUTH AFRICA", "OFFICIAL", "STATE FUNERAL",
     "AFRICA \u00b7 MEMORIAL", "South Africa Buries Mlambo-Ngcuka",
     "A state funeral honours the country's first woman deputy "
     "president.",
     "The Presidency \u00b7 SABC"),
]

# ALSO briefs: (number, place lead, full explanation, source)
BRIEFS = [
    (14, "Gulf of Aden", "gunmen boarded a ship, then left; the crew were safe.", "UKMTO", "MIDDLE EAST"),
    (15, "Novoshakhtinsk", "Ukraine says its drones hit a Russian oil refinery.", "Al Jazeera", "EUROPE"),
    (16, "Tirana", "a student protest turned violent; police fired tear gas at crowds.", "Reuters", "EUROPE"),
    (17, "Stockholm", "Saab won a \u20ac450m order for radars for Ukraine.", "Reuters", "EUROPE"),
    (18, "Brussels", "the EU delayed its hybrid CO2 rule for cars.", "Reuters", "EUROPE"),
    (19, "Manchester", "Brentford won 4\u20130 at Man United, Saturday's shock.", "Reuters", "EUROPE"),
    (20, "Gaza City", "an Israeli drone strike killed one man and wounded others.", "Anadolu", "MIDDLE EAST"),
    (21, "Bethlehem", "the Christmas season opened in Manger Square.", "AP", "MIDDLE EAST"),
    (22, "Lagos", "senator Adebule died at 56, Lagos mourned.", "BusinessDay", "AFRICA"),
    (23, "Juba", "voter sign-up for South Sudan's elections was extended.", "NEC", "AFRICA"),
    (24, "Saly", "Senegal beat Ghana 4\u20132 in beach soccer.", "CAF", "AFRICA"),
    (25, "Bhopal", "India's women won the hockey title in the final.", "Hockey India", "S. & C. ASIA"),
    (26, "Savar", "garment workers went back after days of unrest over pay.", "TBS", "S. & C. ASIA"),
    (27, "Donghae", "President Lee broke ground on a large AI data hub.", "Yonhap", "EAST ASIA"),
    (28, "Tokyo", "Ilia Malinin won the NHK Trophy and a Grand Prix Final place.", "Japan Times", "EAST ASIA"),
    (29, "Kamchatka", "a magnitude 6.7 quake struck offshore; no damage reported.", "USGS", "EAST ASIA"),
    (30, "Dili", "Timor-Leste marked 51 years of independence.", "Presidency", "SE ASIA"),
    (31, "World Cup", "Canada reached the Women's World Cup, beating Panama.", "AP", "AMERICAS"),
    (32, "Columbus", "Ohio State routed Michigan 45\u20130, the rivalry's biggest margin ever.", "AP", "AMERICAS"),
    (33, "Piura", "rivers burst their banks as floods hit Peru and Ecuador.", "AP", "AMERICAS"),
    (34, "Philadelphia", "the Union beat New England 1\u20130 to level their playoff series.", "AP", "AMERICAS"),
    (35, "Mrauk-U", "air strikes hit a market and homes, killing at least 19.", "AFP", "SE ASIA"),
    (36, "Milan", "Inter thrashed Genoa 4\u20130 at San Siro.", "AFP", "EUROPE"),
    (37, "Bologna", "Spain beat Britain 2\u20130 to reach the Davis Cup final.", "Reuters", "EUROPE"),
    (38, "Madrid", "Alav\u00e9s stunned Real Madrid 2\u20131; Bellingham was sent off.", "Reuters", "EUROPE"),
    (39, "Ipswich", "Ipswich twice fought back to draw 2\u20132 with Aston Villa.", "Sky Sports", "EUROPE"),
    (40, "Space", "a telescope imaged a black hole's jet bending toward Earth.", "Phys.org", "WORLD"),
]

DATE_CHECK = ("Every story on this page happened, or was first reported, on "
              "Saturday 28 November 2026. Left out as other days' news: the "
              "Magway school strike, Myanmar (Thu 26) \u00b7 two MSF guards "
              "killed in Gaza (Fri 27) \u00b7 Uganda's Ebola vaccine trial "
              "(Fri 27) \u00b7 Kenya's cult verdict (Fri 27) \u00b7 London's "
              "energy-cap rise (Wed 25) \u00b7 Tokyo's birth figures (4 Nov) "
              "\u00b7 S&P's France outlook cut (Fri 27) \u00b7 Spain's election "
              "and the Davis Cup final (Sun 29). Also checked: the Nizhyn "
              "factory strike was Friday's \u2014 only its toll was confirmed "
              "Saturday, so it is not counted as a Saturday strike. Markets "
              "were closed on Saturday: no closing prices are shown.")

FOOTER = ("HOW SURE \u2014 OFFICIAL: an authority's own word or count \u00b7 "
          "CONFIRMED: a wire or two sources \u00b7 REPORTED: one named "
          "outlet \u00b7 CLAIM: one side's word, unverified. Scenes are "
          "drawings, not photographs.")

# map pins: story number -> (lon, lat)
PINS = {1: (71, 34.5), 2: (121, 25), 3: (30.5, 50.4), 4: (97.6, 19.6),
        5: (145, -37.8), 6: (35.2, 31.8), 7: (46.7, 24.6), 8: (-58, -51.7),
        9: (-74, 40.7), 10: (24.8, 35.2), 11: (-73.4, 40.7),
        12: (-56.2, -34.9), 13: (28.2, -25.7)}
