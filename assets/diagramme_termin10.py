"""Diagramme für den Foliensatz Termin 10 „Resilienz der Zukunft“.

Aufruf im Projektordner:  python assets/diagramme_termin10.py
Benötigt: matplotlib und die Schrift Inter (Fallback: DejaVu Sans).
Die PNG-Dateien landen in Präsentationen/Termin-10/assets/.
Gestaltung wie die Diagramme in Termin 1–9 (Inter, Navy-Rahmen, helle Flächen).
Alle Darstellungen sind schematisch; Zahlen stammen aus den in quellen.qmd genannten Quellen.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Präsentationen" / "Termin-10" / "assets"

NAVY = "#1f3a5f"
RED = "#c0392b"
GREEN = "#2e7d4f"
GREY = "#555555"
LGREY = "#9a9a9a"
CREAM = "#fbf6e6"
ICE = "#eef3f8"
ROSE = "#f8efe9"
MINT = "#ecf5ef"
PINK = "#f9e9e9"
LILAC = "#f0edf6"
ORANGE = "#d9822b"

_inter = [f.name for f in font_manager.fontManager.ttflist if f.name == "Inter"]
plt.rcParams.update({
    # DejaVu Sans als Fallback für Symbole wie ✔ und ✘, die Inter nicht enthält
    "font.family": ["Inter", "DejaVu Sans"] if _inter else ["DejaVu Sans"],
    "font.size": 12,
    "axes.edgecolor": "#222222",
})


def save(fig, name):
    OUT.mkdir(parents=True, exist_ok=True)
    fig.savefig(OUT / name, dpi=200, bbox_inches="tight", facecolor="white", pad_inches=0.25)
    plt.close(fig)


def canvas(w, h, xl, yl):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(0, xl)
    ax.set_ylim(0, yl)
    ax.set_aspect("equal")
    ax.axis("off")
    return fig, ax


def box(ax, x, y, w, h, text="", fc=ICE, ec=NAVY, fs=12, color="#222222", bold=True, lw=2.2):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.18",
                                fc=fc, ec=ec, lw=lw))
    if text:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs, color=color,
                fontweight="bold" if bold else "normal", linespacing=1.35)


def text(ax, x, y, s, size=12, color="#222222", bold=False, ha="center", va="center", **kw):
    ax.text(x, y, s, ha=ha, va=va, fontsize=size, color=color,
            fontweight="bold" if bold else "normal", linespacing=1.35, **kw)


def arrow(ax, a, b, color=GREY, rad=0.0, lw=2.2, style="-|>", ms=18):
    ax.add_patch(FancyArrowPatch(a, b, arrowstyle=style, mutation_scale=ms, color=color, lw=lw,
                                 connectionstyle=f"arc3,rad={rad}"))


def cross(ax, x, y, w, h, color=RED):
    ax.plot([x + 0.05, x + w - 0.05], [y + 0.05, y + h - 0.05], color=color, lw=3, alpha=0.35)
    ax.plot([x + 0.05, x + w - 0.05], [y + h - 0.05, y + 0.05], color=color, lw=3, alpha=0.35)


def timeline(ax, yt, marks, x0=0.4, x1=12.6, band=None):
    """Waagerechte Zeitleiste; marks = (x, Zeit, Text, Farbe, oben?)."""
    ax.plot([x0, x1], [yt, yt], color="#222222", lw=2)
    if band:
        bx0, bx1 = band
        ax.add_patch(FancyBboxPatch((bx0, yt - 0.18), bx1 - bx0, 0.36, boxstyle="round,pad=0,rounding_size=0.1",
                                    fc=PINK, ec=RED, lw=1.5))
    for x, d, lab, c, up in marks:
        ax.plot([x, x], [yt - 0.25, yt + 0.25], color=c, lw=3.5)
        if up:
            text(ax, x, yt + 0.75, d, 11, c, bold=True)
            text(ax, x, yt + 2.0, lab, 9.2, "#222222")
        else:
            text(ax, x, yt - 0.75, d, 11, c, bold=True)
            text(ax, x, yt - 2.0, lab, 9.2, "#222222")



# --------------------------------------------------------------------------------------
def woche_30_november_2026():
    """Einstieg: Die Woche vom 30. November 2026 – KI-Entdeckungen und Post-Quanten-Kryptografie."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Die Woche vom 30. November 2026 · Stand: 6. Dezember 2026",
        fc=CREAM, ec=ORANGE, fs=9.8, color="#222222")
    timeline(ax, 4.75, [(1.4, "30.11.", "Anthropic: vier Papiere\nzu Gitter-Kryptografie;\nGutachter: Aufwand\n„galaktisch“", NAVY, True),
                       (4.7, "2.12.", "NSA: Umstellung „sofort“\nbeschleunigen · NSA, CISA,\nONCD: keine unmittelbare,\ngroßflächige Bedrohung", RED, False),
                       (8.2, "3.12.", "BSI: zügig umstellen;\neigene Fristen\nunter Vorbehalt", ORANGE, True),
                       (11.5, "5.12.", "Anthropic und OpenAI:\neigene Umstellung\nbis Mitte 2027", GREEN, False)])
    box(ax, 0.3, 0.1, 12.4, 1.3, "Was genau gefunden wurde, ist nicht öffentlich –\nOrganisationen müssen trotzdem entscheiden",
        fc=ICE, ec=NAVY, fs=9.2)
    save(fig, "woche-30-november-2026.png")


# --------------------------------------------------------------------------------------
def mosca_ungleichung():
    """Mosca: Schutzdauer x plus Migrationsdauer y gegen die Zeit z bis zum Bruch."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    text(ax, 6.5, 9.15, "Wann wird es kritisch?", 13.5, NAVY, bold=True)
    x0 = 1.0
    ax.plot([x0, x0], [3.4, 8.3], color="#222222", lw=2)
    text(ax, x0, 8.55, "heute", 9.5, "#222222", bold=True)
    box(ax, x0, 6.6, 4.2, 1.2, "y: Migration\n(oft 10–20 Jahre)", fc=ICE, ec=NAVY, fs=8.8, color=NAVY)
    box(ax, x0 + 4.2, 6.6, 6.4, 1.2, "", fc=CREAM, ec=ORANGE)
    text(ax, x0 + 4.45, 7.2, "x: Wie lange müssen\n    die Daten geheim bleiben?", 8.8, "#222222", bold=True, ha="left")
    box(ax, x0, 4.4, 7.6, 1.2, "z: Zeit bis zum Bruch – unbekannt", fc=MINT, ec=GREEN, fs=8.8, color=GREEN)
    ax.add_patch(FancyBboxPatch((x0 + 7.6, 3.6), 3.0, 4.5, boxstyle="round,pad=0,rounding_size=0.12",
                                fc=PINK, ec=RED, lw=1.8, alpha=0.55))
    text(ax, x0 + 9.1, 4.15, "Lücke:\nDaten ungeschützt", 8.6, RED, bold=True)
    box(ax, 0.3, 1.75, 12.4, 1.35, "Gilt x + y > z, sind Daten schon heute gefährdet –\n„Harvest now, decrypt later“",
        fc=PINK, ec=RED, fs=9.2, color=RED)
    box(ax, 0.3, 0.1, 12.4, 1.35, "z schrumpft: Gidney 2025 – RSA-2048 mit < 1 Mio. Qubits in < 1 Woche\n(Schätzung 2019: 20 Mio.) · Dezember 2026: KI-Entdeckungen",
        fc=ICE, ec=NAVY, fs=8.6, bold=False)
    text(ax, 12.6, 9.15, "nach Mosca", 7.5, GREY, ha="right")
    save(fig, "mosca-ungleichung.png")


# --------------------------------------------------------------------------------------
def pqc_fristen():
    """Fristen für die Umstellung auf Post-Quanten-Kryptografie: NIST oben, EU/BSI unten."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    text(ax, 6.5, 9.2, "Die Uhr läuft", 13.5, NAVY, bold=True)

    def xy(year):
        return 1.4 + (year - 2024) * (10.2 / 11)

    yt = 5.15
    ax.plot([xy(2024) - 0.5, xy(2035) + 0.6], [yt, yt], color="#222222", lw=2)
    for yr in range(2024, 2036, 2):
        ax.plot([xy(yr), xy(yr)], [yt - 0.12, yt + 0.12], color="#222222", lw=1.5)
        text(ax, xy(yr), yt - 0.42, str(yr), 7.8, GREY)
    # heute
    ax.plot([xy(2026.93)], [yt], marker="v", color=RED, ms=11)
    text(ax, xy(2026.93) + 0.75, yt + 0.42, "heute", 8, RED, bold=True)
    text(ax, 0.35, 8.25, "NIST", 9.5, NAVY, bold=True, ha="left")
    text(ax, 0.35, 1.95, "EU · BSI", 9.5, ORANGE, bold=True, ha="left")
    upper = [(2024.6, "Aug. 2024\nFIPS 203–205\nML-KEM, ML-DSA", 2.7),
             (2026.8, "Okt. 2026\nIR 8547\nfinal", 1.7),
             (2031.0, "nach 2030\nRSA, ECC\n„deprecated“", 2.1),
             (2035.0, "nach 2035\n„disallowed“", 2.1)]
    for yr, s, w in upper:
        x = xy(yr)
        x_box = min(max(x, 0.3 + w / 2), 12.7 - w / 2)
        box(ax, x_box - w / 2, 6.3, w, 1.6, s, fc=ICE, ec=NAVY, fs=7.6, color=NAVY)
        ax.plot([x, x], [yt, 6.3], color=NAVY, lw=1.2)
    lower = [(2026.99, "Ende 2026\nalle EU-Staaten\nhaben begonnen", 2.4),
             (2031.0, "Ende 2030 Hochrisiko\nquantensicher · ab\nEnde 2031 nur hybrid*", 3.1),
             (2035.0, "2035\nso weit wie\nmöglich alles", 2.0)]
    for yr, s, w in lower:
        x = xy(yr)
        x_box = min(max(x, 0.3 + w / 2), 12.7 - w / 2)
        box(ax, x_box - w / 2, 2.45, w, 1.75, s, fc=CREAM, ec=ORANGE, fs=7.6, color="#222222")
        ax.plot([x, x], [4.2, yt], color=ORANGE, lw=1.2)
    box(ax, 0.3, 0.1, 12.4, 1.25, "* BSI-Leitlinie · BSI am 3.12.2026: Fristen unter Vorbehalt –\nbei weiteren KI-Fortschritten deutlich kürzer",
        fc=PINK, ec=RED, fs=8.4, color=RED)
    save(fig, "pqc-fristen.png")


# --------------------------------------------------------------------------------------
def roca_estland_2017():
    """ROCA 2017: Schwachstelle in der RSA-Schlüsselerzeugung, Estland sperrt 760.000 Zertifikate."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Herbst 2017 · ROCA (CVE-2017-15361)", fc=PINK, ec=RED, fs=9.8, color=RED)
    cols = [("Schwachstelle", "Fehler in der RSA-\nSchlüsselerzeugung einer\nChip-Bibliothek: privater\nSchlüssel aus dem\nöffentlichen berechenbar", PINK, RED),
            ("Estland", "760.000 Ausweise\n(ausgegeben 2014–2017)\nbetroffen · Zertifikate\nam 3. Nov. 2017\ngesperrt", CREAM, ORANGE),
            ("Ausweg", "Fernaktualisierung:\nneue Schlüssel auf\nelliptischen Kurven ·\nbis 8. Dez. rund\n330.000 erneuert", MINT, GREEN)]
    for i, (t, s, fc, ec) in enumerate(cols):
        x = 0.3 + i * 4.2
        box(ax, x, 3.35, 3.9, 4.35, "", fc=fc, ec=ec)
        text(ax, x + 1.95, 7.1, t, 10.2, ec, bold=True)
        text(ax, x + 1.95, 5.05, s, 8.2)
        if i < 2:
            arrow(ax, (x + 3.9, 5.5), (x + 4.2, 5.5), color=GREY, lw=2, ms=12)
    box(ax, 0.3, 1.65, 12.4, 1.4, "Was half: Fernaktualisierung seit 2016 · mehrere Krypto-Bibliotheken im Chip ·\nSperren statt Widerrufen · Mobile-ID als zweiter Weg",
        fc=CREAM, ec=ORANGE, fs=8.4, bold=False)
    box(ax, 0.3, 0.1, 12.4, 1.3, "Kein Missbrauch bekannt – aber rund 5.000 Dienste\nhingen an diesem einen Vertrauensanker",
        fc=ICE, ec=NAVY, fs=9.0)
    save(fig, "roca-estland-2017.png")


# --------------------------------------------------------------------------------------
def autonomie_stufen():
    """Stufen von Automatisierung bis Autonomie: Wo steht der Mensch?"""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    text(ax, 6.5, 9.2, "Von der Regel zur Autonomie", 13.5, NAVY, bold=True)
    steps = [("Regel", "Failover,\nAlarm", "Mensch\nentscheidet"),
             ("Empfehlung", "System\nschlägt vor", "Mensch\nentscheidet"),
             ("Freigabe", "System handelt\nnach Freigabe", "Human in\nthe Loop"),
             ("Veto", "System handelt,\nMensch kann\nstoppen", "Human on\nthe Loop"),
             ("Autonom", "System handelt\nallein", "Human out\nof the Loop")]
    fills = [ICE, ICE, CREAM, CREAM, PINK]
    edges = [NAVY, NAVY, ORANGE, ORANGE, RED]
    for i, (t, s, m) in enumerate(steps):
        x = 0.3 + i * 2.5
        y0 = 2.2
        h = 3.3 + i * 0.55
        box(ax, x, y0, 2.3, h, "", fc=fills[i], ec=edges[i])
        text(ax, x + 1.15, y0 + h - 0.45, t, 9.4, edges[i], bold=True)
        text(ax, x + 1.15, y0 + h - 1.4, s, 7.8)
        text(ax, x + 1.15, y0 + 0.65, m, 7.6, GREY, bold=True)
    arrow(ax, (0.5, 8.35), (12.5, 8.35), color=RED, lw=2.2, ms=16)
    text(ax, 6.5, 8.7, "Geschwindigkeit und Skalierung", 8.6, RED, bold=True)
    arrow(ax, (12.5, 1.65), (0.5, 1.65), color=NAVY, lw=2.2, ms=16)
    text(ax, 6.5, 1.3, "Eingriffsmöglichkeit und Nachvollziehbarkeit", 8.6, NAVY, bold=True)
    text(ax, 6.5, 0.4, "Schematisch, keine Norm: Entscheidend ist, auf welcher Stufe welche Entscheidung liegt", 7.6, GREY)
    save(fig, "autonomie-stufen.png")


# --------------------------------------------------------------------------------------
def knight_capital_2012():
    """Knight Capital 2012: Fehler im automatischen Handel, 45 Minuten, über 460 Mio. USD."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "1. August 2012 · Knight Capital, US-Wertpapierhandel", fc=PINK, ec=RED, fs=9.8, color=RED)
    timeline(ax, 4.75, [(1.4, "vor 9:30", "97 automatische\nE-Mails melden\neinen Fehler –\nniemand reagiert", ORANGE, True),
                       (4.8, "9:30", "auf 1 von 8 Servern\nfehlt das Update –\nalter Code wird aktiv", RED, False),
                       (8.3, "45 Minuten", "über 4 Mio. Orders\nfür 212 Kunden-\naufträge", RED, True),
                       (11.6, "Ergebnis", "Verlust über\n460 Mio. US-Dollar", RED, False)],
             band=(4.8, 10.0))
    box(ax, 0.3, 0.1, 12.4, 1.3, "SEC: keine wirksamen automatischen Limits, kein Verfahren für\nden Störfall – 12 Mio. US-Dollar Strafe",
        fc=ICE, ec=NAVY, fs=8.8)
    save(fig, "knight-capital-2012.png")


# --------------------------------------------------------------------------------------
def boeing_737max_mcas():
    """Boeing 737 MAX: MCAS reagiert auf einen fehlerhaften Sensor."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Boeing 737 MAX · Lion Air 610 (Okt. 2018), Ethiopian 302 (März 2019)",
        fc=PINK, ec=RED, fs=9.2, color=RED)
    chain = [("1 Sensor", "Anstellwinkel-\nsensor liefert\nfalschen Wert", PINK, RED),
             ("MCAS", "Automatik drückt\ndie Nase wieder-\nholt nach unten", PINK, RED),
             ("Cockpit", "MCAS fehlte\nzunächst in\nden Handbüchern", CREAM, ORANGE),
             ("Folge", "zwei Abstürze,\n346 Tote", PINK, RED)]
    for i, (t, s, fc, ec) in enumerate(chain):
        x = 0.3 + i * 3.15
        box(ax, x, 4.0, 2.8, 3.7, "", fc=fc, ec=ec)
        text(ax, x + 1.4, 7.1, t, 10, ec, bold=True)
        text(ax, x + 1.4, 5.4, s, 8.2)
        if i < 3:
            arrow(ax, (x + 2.8, 5.85), (x + 3.15, 5.85), color=GREY, lw=2, ms=12)
    box(ax, 0.3, 1.75, 12.4, 1.9, "Nachbesserung: zwei Sensoren · nur einmal auslösen ·\nPilot kann immer übersteuern · Flugverbot USA März 2019 bis Nov. 2020",
        fc=MINT, ec=GREEN, fs=8.6, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.25, "Automatik braucht unabhängige Eingaben und einen Override,\nden Menschen kennen und beherrschen",
        fc=ICE, ec=NAVY, fs=8.8)
    save(fig, "boeing-737max-mcas.png")


# --------------------------------------------------------------------------------------
def toeslagen():
    """Toeslagenaffaire: Risikomodell, Betrugsverdacht, Rücktritt der Regierung."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Niederlande · Kinderbetreuungszuschlag (Toeslagenaffaire)",
        fc=CREAM, ec=ORANGE, fs=9.6, color="#222222")
    cols = [("Risikomodell", "bewertet Anträge –\nMerkmal u. a.\n„Niederländer\nja/nein“", ICE, NAVY),
            ("Verdacht", "pauschaler\nBetrugsvorwurf,\nRückforderungen\nohne Begründung", PINK, RED),
            ("Folge", "Tausende Familien\nverschuldet – über-\nproportional mit\nausländischen Wurzeln", PINK, RED)]
    for i, (t, s, fc, ec) in enumerate(cols):
        x = 0.3 + i * 4.2
        box(ax, x, 3.75, 3.9, 3.95, "", fc=fc, ec=ec)
        text(ax, x + 1.95, 7.1, t, 10.2, ec, bold=True)
        text(ax, x + 1.95, 5.25, s, 8.3)
        if i < 2:
            arrow(ax, (x + 3.9, 5.7), (x + 4.2, 5.7), color=GREY, lw=2, ms=12)
    box(ax, 0.3, 1.7, 12.4, 1.75, "Dez. 2020 Untersuchungsbericht „Ongekend onrecht“ · 15. Jan. 2021 Rücktritt\nder Regierung · Dez. 2021 Datenschutz-Bußgeld 2,75 Mio. Euro",
        fc=CREAM, ec=ORANGE, fs=8.4, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.2, "Effizient und konsistent – aber nicht legitim", fc=ICE, ec=NAVY, fs=9.6)
    save(fig, "toeslagen.png")


# --------------------------------------------------------------------------------------
def post_office_horizon():
    """Post Office Horizon: Software meldet Fehlbeträge, Betreiber werden verurteilt."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Großbritannien · Post Office, Buchhaltungssoftware Horizon",
        fc=CREAM, ec=ORANGE, fs=9.6, color="#222222")
    timeline(ax, 4.75, [(1.5, "1999–2015", "Horizon meldet\nFehlbeträge in\nPostfilialen", ORANGE, True),
                       (4.9, "Strafverfahren", "über 900 Betreiber\nverurteilt – „das\nSystem stimmt“", RED, False),
                       (8.3, "2019", "High Court:\nHorizon hatte\nFehler", NAVY, True),
                       (11.5, "2024", "Gesetz hebt\ndie Urteile auf", GREEN, False)],
             band=(1.5, 8.3))
    box(ax, 0.3, 0.1, 12.4, 1.3, "Der Computer „hat recht“ – und niemand fühlt sich verantwortlich",
        fc=ICE, ec=NAVY, fs=9.4)
    save(fig, "post-office-horizon.png")


if __name__ == "__main__":
    woche_30_november_2026()
    mosca_ungleichung()
    pqc_fristen()
    roca_estland_2017()
    autonomie_stufen()
    knight_capital_2012()
    boeing_737max_mcas()
    toeslagen()
    post_office_horizon()
    print("Diagramme erzeugt in", OUT)
