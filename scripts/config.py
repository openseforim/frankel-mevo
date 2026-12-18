"""Settings of the Mevo ha-Yerushalmi reader, used by build_site.py and make_scans.py."""

SHORT = "Frankel, Mevo ha-Yerushalmi"
TITLE_HE = "מבוא הירושלמי"
TITLE_HTML = "Zacharias Frankel, <i>Mevo ha-Yerushalmi</i>"
SUBTITLE = "Introduction to the Jerusalem Talmud, with an English translation paragraph by paragraph"
EDITION = "Breslau 1870"
SCAN_NAME = "the Potsdam scan"
NOTES_HEAD = "Frankel's notes"
REST = "The alphabetical lexicon of Chapter Four (pp. 55b–131b, letters א–ת) and the printed index (pp. 149a–158a)"

# page files are the pages of the Potsdam PDF (file pNNN = PDF page NNN; page 1 is the library's cover sheet).
# The Potsdam viewer has no stable page address that could be checked, so the link goes to the title record.
PAGES_DIR = "data/pages_all"


def scan_url(stem):
    return "https://digital.ub.uni-potsdam.de/content/titleinfo/320753"


PARTS = {
    1: ("The author's foreword",
        "How the Venice text is cited, the Leiden manuscript, and a disappointment at Erfurt",
        ["p012", "p013"]),
    2: ("The opening and Chapter One",
        "The four streams of the Oral Torah; the nation in the Land of Israel and the places of the academies",
        ["p014", "p015", "p016", "p017", "p018", "p019", "p020", "p021", "p022", "p023", "p024", "p025"]),
    3: ("Chapter Two (part 1): Pronunciation and expressions",
        "Syriac and Greek in the Yerushalmi; Galilean pronunciation; alphabetical glossary of Yerushalmi expressions",
        ["p026", "p027", "p028", "p029", "p030", "p031", "p032", "p033", "p034", "p035", "p036", "p037", "p038"]),
    4: ("Chapter Two (part 2): The style of the Yerushalmi",
        "Idiomatic formulas and constructions of the Yerushalmi; contrasts with Bavli style; orthographic notes",
        ["p039", "p040", "p041", "p042", "p043", "p044", "p045", "p046", "p047", "p048", "p049-1"]),
    5: ("Chapter Three (part 1): Presentation of the Mishnah and baraita",
        "Opening of Chapter Three; Mishnah variants, the Tosefta, halakhic midrashim, and baraitot in the Yerushalmi and Bavli",
        ["p049+1", "p050", "p051", "p052", "p053", "p054", "p055", "p056", "p057", "p058", "p059", "p060", "p061", "p062", "p063", "p064", "p065", "p066", "p067", "p068"]),
    6: ("Chapter Three (part 2): The method of study of the Yerushalmi and the Bavli",
        "Conciseness versus dialectic; how the Yerushalmi interprets the Mishnah, handles disputes, and transmits sugyot",
        ["p069", "p070", "p071", "p072", "p073", "p074", "p075", "p076", "p077", "p078", "p079", "p080", "p081", "p082", "p083", "p084", "p085", "p086", "p087", "p088", "p089", "p090", "p091", "p092-1"]),
    7: ("Chapter Three (part 3): Babylonian and Palestinian Amoraim across the two Talmuds",
        "Babylonian and Palestinian sages cited in the other Talmud; divergence between parallel traditions; R. Dimi and the scholars who traveled west",
        ["p092+1", "p093", "p094", "p095", "p096", "p097", "p098", "p099", "p100", "p101", "p102-1"]),
    8: ("Chapter Three (part 4): The arrangers and arrangement of the Yerushalmi",
        "Missing orders and tractates; whether the Yerushalmi was arranged before the Bavli; how its sugyot were redacted",
        ["p102+1", "p103", "p104", "p105", "p106", "p107", "p108", "p109", "p110-1"]),
    9: ("Chapter Three (part 5): Aggadot of the Yerushalmi and the Bavli",
        "Character of Yerushalmi aggadah; medical passages, folk tales, and later midrashic expansions in Genesis Rabbah and Yalkut",
        ["p110+1", "p111", "p112", "p113", "p114", "p115", "p116", "p117", "p118", "p119-1"]),
    10: ("Chapter Four: Order of the Amoraim (introduction and closing note on names)",
        "Rules for amoraic chronology and generations (pp. 53b–55b) and closing note on Hebrew, Greek, Roman, and Syriac names (pp. 131b–132a); alphabetical lexicon (pp. 55b–131b) deferred",
        ["p119+1", "p120", "p121", "p122", "p123-1", "p275", "p276-1"]),
    11: ("Chapter Five (part 1): Commentators and textual quality of the Yerushalmi",
        "Reception among the Geonim and Rishonim; commentators on the Yerushalmi; scribal corruptions and how to emend them",
        ["p276+1", "p277", "p278", "p279", "p280", "p281", "p282", "p283", "p284", "p285", "p286", "p287", "p288", "p289-1"]),
    12: ("Chapter Five (part 2): Printed editions and manuscripts of the Yerushalmi",
        "The Venice, Cracow, Krotoszyn, and Zhitomir editions; the Leiden manuscript, its glosses, and the commentaries on it",
        ["p289+1", "p290", "p291", "p292", "p293", "p294", "p295", "p296", "p297", "p298"]),
    13: ("Additions and Errata",
        "Addenda to the text (pp. 143b–148b) and printed errata (p. 158b); the printed index (pp. 149a–158a) is deferred",
        ["p299", "p300", "p301", "p302", "p303", "p304", "p305", "p306", "p307", "p308", "p309", "p329"]),
}

ABOUT = """Zacharias Frankel (1801–1875), chief rabbi of Dresden and from 1854 the first head of the Jewish Theological
Seminary at Breslau, wrote <i>Mevo ha-Yerushalmi</i> (Breslau 1870) as the first modern introduction to the Jerusalem
Talmud: its origin, redaction and language, and an alphabetical lexicon of the amoraim of the Land of Israel. It is
still used for the sages of the Yerushalmi, and it has never been translated."""

# A page spec 'p049-1' cuts at the 1st heading of the page. The print numbers the notes from 1 on each page (or
# marks one with '*'); the reader numbers them through the part. A call: a number or '*' and ')' right after a word;
# not a page reference "(ד' 21)", "צד 21)", "דף 21)". No Sefaria links on the citations.
SPLIT_AT = "heading"
FN_SEQ = "all"
CALL_RE = r"""(?<=[א-ת׳״'"“”„.),?!])(?<!ד')(?<!צד)(?<!דף)\s?(\*|\d{1,2})\)"""
CITE = False
# The paragraph "About this text" at the top of each part page ({pages}, {edition}, {scan_name} are filled in).
PART_ABOUT = """Pp. {pages} ({edition}). One row is one heading or one paragraph of the print; the author's own
footnotes, if any, follow the text. Boxes marked "p. N" in the Hebrew show where a printed page begins; they link to
{scan_name}, and the <b>Scan</b> button at the top shows the page beside the text. References in
<span class="ref">[gray brackets]</span> are the translator's. <a class="warn" href="#notes">⚠</a> marks an uncertain
rendering. The Hebrew was checked against the scan line by line; spelling and abbreviations are as printed."""

BACKGROUND_BLURB = "Frankel, the Breslau seminary, and the study of the Yerushalmi."

INDEX_BODY = """<h2>The Hebrew text</h2>
<ul>
<li><b>Base text:</b> the first edition, Breslau 1870. Scan: University Library Potsdam,
<a href="https://digital.ub.uni-potsdam.de/content/titleinfo/320753">Digitales Brandenburg 320753</a> (Public Domain Mark).</li>
<li><b>OCR:</b> Kraken with the PP-OCRv6 model, line by line, then checked against the scan by eye.</li>
</ul>

<h2>Method</h2>
<ul>
<li><b>Rows.</b> One row is one heading or one paragraph of the print.</li>
<li><b>English.</b> Close to the Hebrew; Frankel's references are kept as he gives them, with the translator's additions
in gray brackets.</li>
<li><b>Uncertain renderings</b> have the mark ⚠ and a note at the end of the page.</li>
<li><b>Translator.</b> The translation is by Gemini (Google) (Part 1 by Claude, Anthropic), directed and reviewed by Ezra Brand.</li>
<li><b>Scope of Chapter Four and Index.</b> The alphabetical lexicon of the amoraim (leaves 55b–131b, letters א–ת) and the printed index (leaves 149a–158a) are deferred for now; after Chapter Four's methodological introduction (53b–55b) this edition moves to its closing note on amoraic names (131b–132a), Chapter Five, Additions, and Errata.</li>
</ul>

<h2>Translations that exist</h2>
<ul><li>None known.</li></ul>"""

WORK = {"schema": 1, "slug": "frankel-mevo", "order": 36, "kind": "translation",
        "title": "Zacharias Frankel, *Mevo ha-Yerushalmi*", "short_title": "*Mevo ha-Yerushalmi*", "title_he": TITLE_HE,
        "author": "Zacharias Frankel (1801–1875)",
        "status_label": "Complete · 13 parts (without the lexicon of Chapter Four)",
        "start": "part-01.html", "start_label": "The author's foreword",
        "summary": "The first modern introduction to the Jerusalem Talmud, with an English translation paragraph by paragraph.",
        "base_edition": {"label": "Breslau 1870; Potsdam scan", "scan_url": "https://digital.ub.uni-potsdam.de/content/titleinfo/320753"},
        "method": "Paragraph-aligned Hebrew and English; Hebrew from Kraken OCR checked against the scan.",
        "cite": "Zacharias Frankel, *Mevo ha-Yerushalmi*, Hebrew text with English translation, ed. Ezra Brand. Open Seforim",
        "url": "https://openseforim.org/frankel-mevo/", "repo": "https://github.com/openseforim/frankel-mevo", "doi": "10.5281/zenodo.24559622",
        "licence": {"name": "CC BY-SA 4.0", "url": "https://creativecommons.org/licenses/by-sa/4.0/"}}
