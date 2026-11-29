"""Diagramme für den Foliensatz Termin 9 „Sonderthemen: OT und KI“.

Aufruf im Projektordner:  python assets/diagramme_termin09.py
Benötigt: matplotlib und die Schrift Inter (Fallback: DejaVu Sans).
Die PNG-Dateien landen in Präsentationen/Termin-09/assets/.
Gestaltung wie die Diagramme in Termin 1–8 (Inter, Navy-Rahmen, helle Flächen).
Alle Darstellungen sind schematisch; Zahlen stammen aus den in quellen.qmd genannten Quellen.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib import font_manager  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "Präsentationen" / "Termin-09" / "assets"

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
def viasat_enercon_2022():
    """Viasat KA-SAT 2022: Angriff auf das Kommunikationsnetz, Windanlagen laufen weiter."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "24. Februar 2022 · Angriff auf das Satellitennetz KA-SAT (Viasat)",
        fc=PINK, ec=RED, fs=9.6, color=RED)
    box(ax, 0.3, 4.0, 3.7, 3.6, "", fc=PINK, ec=RED)
    text(ax, 2.15, 7.0, "Angreifer", 10.2, RED, bold=True)
    text(ax, 2.15, 5.3, "falsch konfiguriertes\nVPN-Gerät →\nManagement-\nsegment des Netzes", 8.4)
    arrow(ax, (4.0, 5.8), (4.6, 5.8), color=RED, lw=2.4, ms=15)
    box(ax, 4.6, 4.0, 3.9, 3.6, "", fc=PINK, ec=RED)
    text(ax, 6.55, 7.0, "Modems", 10.2, RED, bold=True)
    text(ax, 6.55, 5.3, "legitime Management-\nbefehle überschreiben\nden Flash-Speicher –\nZehntausende offline", 8.4)
    arrow(ax, (8.5, 5.8), (9.1, 5.8), color=GREY, lw=2.2, ms=14)
    box(ax, 9.1, 4.0, 3.6, 3.6, "", fc=MINT, ec=GREEN)
    text(ax, 10.9, 7.0, "Enercon", 10.2, GREEN, bold=True)
    text(ax, 10.9, 5.3, "rund 5.800 Wind-\nanlagen ohne Fern-\nüberwachung –\nsie liefen weiter", 8.4)
    box(ax, 0.3, 1.75, 12.4, 1.9, "Modems vor Ort getauscht · nach rund acht Wochen über 95 % wieder online\n"
        "Netzbetreiber behielten Zugriff · Meldung an das BSI · LTE als zweiter Weg",
        fc=CREAM, ec=ORANGE, fs=8.6, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.35, "Kollateralschaden: Ziel war die Ukraine –\ngetroffen wurde auch Energie-OT in Europa",
        fc=ICE, ec=NAVY, fs=9.2)
    save(fig, "viasat-enercon-2022.png")


# --------------------------------------------------------------------------------------
def safety_security_resilience():
    """Der Dreiklang Safety – Security – Resilience mit der Leitfrage je Begriff."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    text(ax, 6.5, 9.15, "Drei Begriffe – drei Fragen", 13.5, NAVY, bold=True)
    items = [("Safety", "Schützt die Anlage\nMenschen und\nUmwelt?", "Fehlfunktion,\nUnfall", MINT, GREEN),
             ("Security", "Schützen wir\ndie Anlage vor\nAngriffen?", "Manipulation,\nSabotage", ICE, NAVY),
             ("Resilience", "Läuft der Betrieb\nweiter oder kommt\ner schnell zurück?", "Ausfall,\nWiederanlauf", CREAM, ORANGE)]
    for i, (t, q, b, fc, ec) in enumerate(items):
        x = 0.3 + i * 4.2
        box(ax, x, 2.4, 3.9, 6.0, "", fc=fc, ec=ec)
        text(ax, x + 1.95, 7.7, t, 12, ec, bold=True)
        text(ax, x + 1.95, 5.9, q, 8.8)
        ax.plot([x + 0.4, x + 3.5], [4.7, 4.7], color=ec, lw=1, alpha=0.5)
        text(ax, x + 1.95, 3.65, b, 8.6, GREY)
    box(ax, 0.3, 0.2, 12.4, 1.8, "Rangfolge in der OT: Safety zuerst.\nEine Security-Maßnahme darf die Safety nie gefährden",
        fc=PINK, ec=RED, fs=9.4, color=RED)
    save(fig, "safety-security-resilience.png")


# --------------------------------------------------------------------------------------
def ki_abhaengigkeit():
    """KI als neue Abhängigkeitskette mit Angriffspunkten."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    text(ax, 6.5, 9.15, "Eine KI-Anwendung ist eine Kette", 13.5, NAVY, bold=True)
    chain = [("Daten", "Training,\nDokumente,\nE-Mails"), ("Modell", "eigenes oder\nvom Anbieter"),
             ("Anwendung", "Chatbot,\nAssistent,\nAgent"), ("Werkzeuge", "Rechte auf\nSysteme\nund Daten")]
    for i, (t, s) in enumerate(chain):
        x = 0.3 + i * 3.15
        box(ax, x, 5.0, 2.8, 3.1, "", fc=ICE, ec=NAVY)
        text(ax, x + 1.4, 7.5, t, 10.2, NAVY, bold=True)
        text(ax, x + 1.4, 6.05, s, 8.3)
        if i < 3:
            arrow(ax, (x + 2.8, 6.55), (x + 3.15, 6.55), color=GREY, lw=2, ms=12)
    threats = ["Poisoning", "Ausfall,\nDrift", "Prompt\nInjection", "zu viele\nRechte"]
    for i, t in enumerate(threats):
        x = 0.3 + i * 3.15
        box(ax, x, 2.75, 2.8, 1.6, t, fc=PINK, ec=RED, fs=8.8, color=RED)
        arrow(ax, (x + 1.4, 4.35), (x + 1.4, 5.0), color=RED, lw=1.6, ms=10)
    box(ax, 0.3, 1.5, 12.4, 0.95, "quer dazu: API-Schlüssel und Budget – wer zahlt jede Anfrage?",
        fc=CREAM, ec=ORANGE, fs=8.8, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.05, "Ein Neustart repariert keine vergifteten Daten",
        fc=ICE, ec=NAVY, fs=9.4)
    save(fig, "ki-abhaengigkeit.png")


# --------------------------------------------------------------------------------------
def tay_2016():
    """Microsoft Tay 2016: lernt aus Eingaben, wird in Stunden umgelernt."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "23. März 2016 · Microsoft startet den Chatbot Tay auf Twitter",
        fc=CREAM, ec=ORANGE, fs=9.6, color="#222222")
    timeline(ax, 4.75, [(1.2, "Start", "lernt aus\nGesprächen", NAVY, True),
                       (5.0, "erste Stunden", "koordinierte\nNutzergruppe füttert\ngezielt Hetze", RED, False),
                       (8.6, "< 24 Stunden", "Tay wiederholt\nund erzeugt\nbeleidigende Tweets", RED, True),
                       (11.8, "abgeschaltet", "Entschuldigung\nvon Microsoft\nam 25. März", GREEN, False)],
             band=(3.6, 9.8))
    box(ax, 0.3, 0.1, 12.4, 1.3, "Wer aus ungeprüften Eingaben lernt, lässt Angreifer mittrainieren –\nPoisoning braucht keinen Zugang zum Rechenzentrum",
        fc=ICE, ec=NAVY, fs=9.0)
    save(fig, "tay-2016.png")


# --------------------------------------------------------------------------------------
def echoleak_2025():
    """EchoLeak 2025: eine E-Mail wird zum Befehl für den Assistenten."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "EchoLeak · Microsoft 365 Copilot · CVE-2025-32711 (CVSS 9,3)",
        fc=PINK, ec=RED, fs=9.6, color=RED)
    steps = [("1  E-Mail", "Angreifer schickt\nNachricht mit\nversteckten\nAnweisungen", PINK, RED),
             ("2  Frage", "Nutzer fragt\nCopilot etwas\nganz Normales –\nkein Klick", ICE, NAVY),
             ("3  Kontext", "Copilot zieht\ndie E-Mail und\ninterne Daten\nheran", CREAM, ORANGE),
             ("4  Abfluss", "Antwort enthält\neinen Link, der\nDaten nach außen\nträgt", PINK, RED)]
    for i, (t, s, fc, ec) in enumerate(steps):
        x = 0.3 + i * 3.15
        box(ax, x, 3.3, 2.85, 4.35, "", fc=fc, ec=ec)
        text(ax, x + 1.42, 7.05, t, 9.8, ec, bold=True)
        text(ax, x + 1.42, 5.15, s, 8.2)
        if i < 3:
            arrow(ax, (x + 2.85, 5.5), (x + 3.15, 5.5), color=GREY, lw=2, ms=12)
    box(ax, 0.3, 1.75, 12.4, 1.25, "gemeldet von Aim Security im Januar 2025 · serverseitig behoben im Mai 2025\nlaut Microsoft kein Missbrauch bekannt",
        fc=MINT, ec=GREEN, fs=8.5, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.25, "Für ein Sprachmodell sind Daten und Befehle derselbe Text",
        fc=ICE, ec=NAVY, fs=9.6)
    save(fig, "echoleak-2025.png")


# --------------------------------------------------------------------------------------
def air_canada_2024():
    """Moffatt v. Air Canada: Der Chatbot ist Teil der Website."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "Moffatt v. Air Canada, 2024 BCCRT 149 · Entscheidung vom 14. Februar 2024",
        fc=CREAM, ec=ORANGE, fs=9.0, color="#222222")
    box(ax, 0.3, 3.4, 4.0, 4.3, "", fc=PINK, ec=RED)
    text(ax, 2.3, 7.1, "Chatbot", 10.2, RED, bold=True)
    text(ax, 2.3, 5.2, "Trauerfall-Tarif\nkann nachträglich\nbeantragt werden\n– falsch", 8.6)
    box(ax, 4.5, 3.4, 4.0, 4.3, "", fc=ICE, ec=NAVY)
    text(ax, 6.5, 7.1, "Webseite", 10.2, NAVY, bold=True)
    text(ax, 6.5, 5.2, "verlinkt im Chat:\nkeine nachträgliche\nErstattung\n– richtig", 8.6)
    box(ax, 8.7, 3.4, 4.0, 4.3, "", fc=MINT, ec=GREEN)
    text(ax, 10.7, 7.1, "Tribunal", 10.2, GREEN, bold=True)
    text(ax, 10.7, 5.2, "Air Canada haftet\nfür alles auf der\neigenen Website –\n812,02 CAD", 8.6)
    box(ax, 0.3, 1.75, 12.4, 1.3, "Argument der Airline: Der Chatbot sei für seine Aussagen selbst verantwortlich.\nDas Tribunal nannte das „bemerkenswert“ und wies es zurück",
        fc=CREAM, ec=ORANGE, fs=8.5, bold=False)
    box(ax, 0.3, 0.2, 12.4, 1.25, "Die Ausgabe der KI ist eine Aussage des Unternehmens",
        fc=ICE, ec=NAVY, fs=9.6)
    save(fig, "air-canada-2024.png")


# --------------------------------------------------------------------------------------
def llmjacking_2024():
    """LLMjacking 2024: gestohlene Cloud-Schlüssel, fremde Rechnung."""
    fig, ax = canvas(6.5, 4.8, 13, 9.6)
    box(ax, 0.3, 8.05, 12.4, 1.25, "LLMjacking · beschrieben vom Sysdig Threat Research Team, Mai 2024",
        fc=PINK, ec=RED, fs=9.4, color=RED)
    steps = [("Einstieg", "ungepatchte\nLaravel-Schwach-\nstelle\n(CVE-2021-3129)"),
             ("Schlüssel", "Cloud-Zugangsdaten\nausgelesen –\nZugriff auf\nzehn KI-Dienste"),
             ("Weiterverkauf", "Reverse Proxy\nverkauft den\nModellzugang\nan Dritte")]
    for i, (t, s) in enumerate(steps):
        x = 0.3 + i * 4.25
        box(ax, x, 3.9, 3.9, 3.7, "", fc=PINK if i else CREAM, ec=RED if i else ORANGE)
        text(ax, x + 1.95, 7.0, t, 10.2, RED if i else ORANGE, bold=True)
        text(ax, x + 1.95, 5.3, s, 8.5)
        if i < 2:
            arrow(ax, (x + 3.9, 5.75), (x + 4.25, 5.75), color=GREY, lw=2, ms=13)
    box(ax, 0.3, 1.75, 12.4, 1.8, "Rechenbeispiel von Sysdig: über 46.000 US-Dollar Modellkosten pro Tag –\n"
        "die Rechnung geht an das Opfer",
        fc=CREAM, ec=ORANGE, fs=9.0, color="#222222")
    box(ax, 0.3, 0.2, 12.4, 1.25, "Wallet DoS: Der Schaden ist die Rechnung, nicht der Ausfall",
        fc=ICE, ec=NAVY, fs=9.6)
    save(fig, "llmjacking-2024.png")


if __name__ == "__main__":
    viasat_enercon_2022()
    safety_security_resilience()
    ki_abhaengigkeit()
    tay_2016()
    echoleak_2025()
    air_canada_2024()
    llmjacking_2024()
    print("Diagramme erzeugt in", OUT)
