MOODLE = (
    "https://cs.elfak.ni.ac.rs/nastava/mod/forum/search.php?id={}&words=&phrase="
    "&notwords=&fullwords=&timefromrestrict=1&fromday=1&frommonth=1&fromyear=2000"
    "&fromhour=0&fromminute=0&hfromday=0&hfrommonth=0&hfromyear=0&hfromhour=0"
    "&hfromminute=0&htoday=1&htomonth=1&htoyear=1&htohour=1&htominute=1&forumid=&subject=&user="
)

MOODLE_PAGES = {
    "aip":  (100, "1451709304632512694"),
    "uur":  (84,  "1451709334495957053"),
    "lp":   (115, "1451709526440017960"),
    "dmat": (17,  "1451709614939832422"),
    "oop":  (41,  "1451709479652688109"),
    "pj":   (82,  "1451709778874208409"),
    "sp":   (114, "1451709547298426891"),
    "tg":   (54,  "1503407691949801642"),
    "is":   (24,  "1486362741911457893"),
    "os":   (108, "1451711309828722768"),
    "ps":   (74,  "1486362857955262625"),
    "rm":   (86,  "1451711212113891480"),
    "rmas": (77,  "1503407622173360138"),
    "si":   (2,   "1486362980311367731"),
    "ti":   (78,  "1451711248604467362"),
    "rg":   (75,  "1562826135190900828"),
    "nbp":  (36,  "1562827423559585882"),
    "pp":   (70,  "1562828139263172658"),
    "zi":   (81,  "1562828791242428426"),
    "vi":   (107, "1562829431192424518"),
}

PAGES = {
    **{k: (MOODLE.format(cid), "time", ch) for k, (cid, ch) in MOODLE_PAGES.items()},
    "sip":         ("https://sip.elfak.ni.ac.rs/",                  "#novosti ul li p", "1451713292845187185"),
    "oet1":        ("https://eth.elfak.ni.ac.rs/?cat=4",            "#content",         "1457420454359990434"),
    "oet2":        ("https://eth.elfak.ni.ac.rs/?cat=5",            "#content",         "1457420835425095860"),
    "fizika":      ("https://mikro.elfak.ni.ac.rs/predmeti/fizika", "#main",            "1457420870170448108"),
    "cs-homepage": ("https://cs.elfak.ni.ac.rs/nastava/",           "#site-news-forum", "1504952790689255564"),
}