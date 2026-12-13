import streamlit as st
import matplotlib.pyplot as plt
import matplotlib.patches as patches
import matplotlib.path as mpath
import numpy as np

st.set_page_config(page_title="Święty Mikołaj PRO", page_icon="🎅", layout="centered")

st.title("🎅 Święty Mikołaj — Wersja Zaawansowana")

# --- PANEL BOCZNY (KONTROLKI) ---
st.sidebar.header("🎨 Personalizacja Mikołaja")

pora_dnia = st.sidebar.selectbox(
    "Sceneria / Pora dnia",
    ["Magiczna Noc", "Zorza Polarna", "Złoty Zachód"]
)

kolor_stroju = st.sidebar.selectbox(
    "Kolor płaszcza",
    ["Klasyczna Czerwień", "Królewski Granat", "Szmaragdowa Zieleń", "Złoto-Czarny Drip"]
)

st.sidebar.subheader("Dodatki i efekty")
pokaz_czapke = st.sidebar.checkbox("Czapka Mikołaja", value=True)
tryb_cool = st.sidebar.checkbox("🕶️ Tryb Cool (Okulary + Złoty łańcuch)", value=False)
pokaz_prezenty = st.sidebar.checkbox("🎁 Worek i prezenty", value=True)
pokaz_snieg = st.sidebar.checkbox("❄️ Intensywna śnieżyca", value=True)
liczba_platkow = st.sidebar.slider("Gęstość śniegu", 20, 250, 120) if pokaz_snieg else 0

# Palety kolorów
palety_stroju = {
    "Klasyczna Czerwień": {"main": "#c62828", "dark": "#8e0000", "fur": "#f5f5f5", "fur_shadow": "#d6d6d6"},
    "Królewski Granat": {"main": "#1565c0", "dark": "#003c8f", "fur": "#f5f5f5", "fur_shadow": "#cfd8dc"},
    "Szmaragdowa Zieleń": {"main": "#2e7d32", "dark": "#005005", "fur": "#fff8e1", "fur_shadow": "#e0d8c0"},
    "Złoto-Czarny Drip": {"main": "#212121", "dark": "#000000", "fur": "#ffd54f", "fur_shadow": "#ffb300"},
}
stroj = palety_stroju[kolor_stroju]

# Kolory skóry (ciemna karnacja z cieniowaniem)
SKORA_GLOWNA = "#5c3824"
SKORA_CIEN = "#422616"
SKORA_SWIATLO = "#754931"

# --- RYSOWANIE SCENY ---
fig, ax = plt.subplots(figsize=(7, 8.5))
ax.set_xlim(-10, 10)
ax.set_ylim(-10, 12)
ax.set_aspect('equal')
ax.axis('off')

# 1. Tło nieba (gradient warstwowy)
if pora_dnia == "Magiczna Noc":
    niebo_kolory = ["#070b19", "#0d1b3e", "#162d66", "#234696"]
elif pora_dnia == "Zorza Polarna":
    niebo_kolory = ["#05141a", "#0a2e36", "#114b4f", "#1b7a6e"]
else:
    niebo_kolory = ["#2c1654", "#6a1b4d", "#b83b5e", "#f08a5d"]

y_poziomy = [12, 6, 1, -3, -7]
for i in range(4):
    ax.add_patch(patches.Rectangle((-10, y_poziomy[i+1]), 20, y_poziomy[i] - y_poziomy[i+1], color=niebo_kolory[i]))

# Zorza polarna (fale)
if pora_dnia == "Zorza Polarna":
    x_aurora = np.linspace(-10, 10, 200)
    for offset, alpha, col in [(6.5, 0.25, "#00e676"), (7.5, 0.18, "#00b0ff"), (8.2, 0.15, "#d500f9")]:
        y_aurora = offset + np.sin(x_aurora * 0.5) * 1.2 + np.cos(x_aurora * 0.2) * 0.8
        ax.fill_between(x_aurora, y_aurora, y_aurora + 2.2, color=col, alpha=alpha, lw=0)

# Księżyc i gwiazdy
ksiezyc_x = 6.8
ksiezyc_y = 9.0
ax.add_patch(patches.Circle((ksiezyc_x, ksiezyc_y), 1.8, color="#fff9c4", alpha=0.15))
ax.add_patch(patches.Circle((ksiezyc_x, ksiezyc_y), 1.3, color="#fffde7"))
ax.add_patch(patches.Circle((ksiezyc_x - 0.3, ksiezyc_y + 0.2), 0.25, color="#f0e68c", alpha=0.5))
ax.add_patch(patches.Circle((ksiezyc_x + 0.4, ksiezyc_y - 0.3), 0.35, color="#f0e68c", alpha=0.4))

np.random.seed(101)
gw_x = np.random.uniform(-9.5, 9.5, 45)
gw_y = np.random.uniform(1.5, 11.5, 45)
ax.scatter(gw_x, gw_y, color="white", s=np.random.uniform(5, 25, 45), marker="*", alpha=0.85)

# 2. Góry i zaspy śnieżne w tle
ax.add_patch(patches.Polygon([(-10, -5), (-5, 0.5), (1, -5)], color="#1c315e" if pora_dnia != "Złoty Zachód" else "#4a2545"))
ax.add_patch(patches.Polygon([(-2, -5), (4.5, 1.2), (10, -5)], color="#253f75" if pora_dnia != "Złoty Zachód" else "#632b56"))

# Choinki z warstwami śniegu
def rysuj_choinke(cx, cy, skala):
    ax.add_patch(patches.Rectangle((cx - 0.25*skala, cy - 0.8*skala), 0.5*skala, 0.9*skala, color="#3e2723"))
    for i in range(3):
        szer = (2.2 - i * 0.45) * skala
        wys = 2.0 * skala
        y0 = cy + i * 1.2 * skala
        ax.add_patch(patches.Polygon([(cx - szer, y0), (cx + szer, y0), (cx, y0 + wys)], color="#14452f"))
        # Śnieg na gałęziach
        ax.add_patch(patches.Polygon([(cx - szer*0.5, y0 + wys*0.5), (cx + szer*0.5, y0 + wys*0.5), (cx, y0 + wys)], color="#e3f2fd"))

rysuj_choinke(-7.8, -5.2, 1.1)
rysuj_choinke(-5.5, -5.8, 0.75)
rysuj_choinke(7.6, -5.0, 1.25)

# Ziemia (zaspy)
x_ziemia = np.linspace(-10, 10, 100)
y_ziemia_tyl = -5.5 + 0.6 * np.sin(x_ziemia * 0.35)
ax.fill_between(x_ziemia, -10, y_ziemia_tyl, color="#cfd8dc")
y_ziemia_przod = -6.3 + 0.5 * np.cos(x_ziemia * 0.4)
ax.fill_between(x_ziemia, -10, y_ziemia_przod, color="#f5f9fc")

# Cień pod Mikołajem
ax.add_patch(patches.Ellipse((0, -7.2), 7.5, 1.2, color="#b0bec5", alpha=0.6))

# 3. WOREK I PREZENTY (opcjonalnie)
if pokaz_prezenty:
    # Worek za plecami po lewej
    ax.add_patch(patches.Ellipse((-4.5, -4.5), 3.6, 4.5, angle=15, color="#8d6e63"))
    ax.add_patch(patches.Ellipse((-4.7, -4.5), 3.0, 4.0, angle=15, color="#a1887f"))
    # Pudełko prezentowe po prawej
    ax.add_patch(patches.Rectangle((3.5, -7.2), 2.2, 2.0, color="#fdd835", ec="#f57f17", lw=1.5))
    ax.add_patch(patches.Rectangle((4.4, -7.2), 0.4, 2.0, color="#d32f2f"))
    ax.add_patch(patches.Rectangle((3.5, -6.4), 2.2, 0.4, color="#d32f2f"))
    # Mniejszy prezent
    ax.add_patch(patches.Rectangle((2.4, -7.4), 1.4, 1.3, color="#29b6f6", ec="#0277bd", lw=1.5))
    ax.add_patch(patches.Rectangle((2.95, -7.4), 0.3, 1.3, color="#ffffff"))

# 4. POSTAĆ MIKOŁAJA (Z CIENIOWANIEM)
# Buty i nogi
ax.add_patch(patches.FancyBboxPatch((-2.5, -7.2), 2.0, 1.0, boxstyle="round,pad=0.1,rounding_size=0.3", color="#1a1a1a"))
ax.add_patch(patches.FancyBboxPatch((0.5, -7.2), 2.0, 1.0, boxstyle="round,pad=0.1,rounding_size=0.3", color="#1a1a1a"))
ax.add_patch(patches.Rectangle((-2.1, -6.2), 1.6, 2.2, color=stroj["dark"]))
ax.add_patch(patches.Rectangle((0.5, -6.2), 1.6, 2.2, color=stroj["dark"]))

# Płaszcz (zaokrąglony tułów + cień po prawej stronie)
ax.add_patch(patches.FancyBboxPatch((-3.2, -3.8), 6.4, 5.8, boxstyle="round,pad=0.2,rounding_size=1.2", color=stroj["main"]))
ax.add_patch(patches.FancyBboxPatch((0.8, -3.8), 2.4, 5.8, boxstyle="round,pad=0.2,rounding_size=1.0", color=stroj["dark"], alpha=0.45))

# Dolne i środkowe futerko płaszcza
ax.add_patch(patches.FancyBboxPatch((-3.5, -4.2), 7.0, 0.9, boxstyle="round,pad=0.1,rounding_size=0.4", color=stroj["fur"]))
ax.add_patch(patches.Rectangle((-0.55, -3.8), 1.1, 5.8, color=stroj["fur"]))

# Pas i złota klamra
ax.add_patch(patches.Rectangle((-3.35, -1.3), 6.7, 0.9, color="#1a1a1a"))
ax.add_patch(patches.FancyBboxPatch((-0.8, -1.45), 1.6, 1.2, boxstyle="round,pad=0.05,rounding_size=0.2", fill=False, edgecolor="#ffd54f", linewidth=3.5))

# Ręce, mankiety i dłonie (ciemna skóra)
# Lewa ręka (uniesiona w geście pozdrowienia)
ax.add_patch(patches.FancyBboxPatch((-5.2, 0.2), 2.3, 1.4, boxstyle="round,pad=0.1,rounding_size=0.5", angle=25, color=stroj["main"]))
ax.add_patch(patches.Circle((-5.2, 1.4), 0.75, color=stroj["fur"]))
ax.add_patch(patches.Circle((-5.6, 1.7), 0.65, color=SKORA_GLOWNA))

# Prawa ręka
ax.add_patch(patches.FancyBboxPatch((2.9, -0.8), 2.3, 1.4, boxstyle="round,pad=0.1,rounding_size=0.5", angle=-25, color=stroj["dark"]))
ax.add_patch(patches.Circle((5.1, -0.9), 0.75, color=stroj["fur_shadow"]))
ax.add_patch(patches.Circle((5.4, -1.2), 0.65, color=SKORA_CIEN))

# Złoty łańcuch (w trybie Cool)
if tryb_cool:
    katy = np.linspace(np.pi * 1.15, np.pi * 1.85, 30)
    lx = 2.0 * np.cos(katy)
    ly = 2.2 + 2.2 * np.sin(katy)
    ax.plot(lx, ly, color="#ffd54f", lw=5, solid_capstyle="round")
    ax.add_patch(patches.Circle((0, -0.05), 0.45, color="#ffd54f", ec="#ff8f00", lw=1.5))

# Głowa i uszy (ciemnoskóry Mikołaj)
ax.add_patch(patches.Circle((-1.95, 3.3), 0.45, color=SKORA_CIEN))
ax.add_patch(patches.Circle((1.95, 3.3), 0.45, color=SKORA_CIEN))
ax.add_patch(patches.Circle((0, 3.4), 1.95, color=SKORA_GLOWNA))
# Subtelne rozświetlenie czoła i policzków
ax.add_patch(patches.Ellipse((-0.4, 4.1), 1.6, 0.8, color=SKORA_SWIATLO, alpha=0.6))
ax.add_patch(patches.Circle((-0.95, 3.0), 0.35, color="#8d493a", alpha=0.55))
ax.add_patch(patches.Circle((0.95, 3.0), 0.35, color="#8d493a", alpha=0.55))

# Gęsta, warstwowa broda i wąsy
kępki_brody = [
    (-1.6, 2.3, 0.85), (1.6, 2.3, 0.85),
    (-1.4, 1.3, 0.95), (1.4, 1.3, 0.95),
    (-0.9, 0.4, 1.0), (0.9, 0.4, 1.0),
    (0.0, -0.2, 1.15), (0.0, 0.8, 1.1)
]
for bx, by, br in kępki_brody:
    ax.add_patch(patches.Circle((bx, by), br, color=stroj["fur_shadow"]))
for bx, by, br in kępki_brody:
    ax.add_patch(patches.Circle((bx - 0.08, by + 0.08), br * 0.9, color=stroj["fur"]))

# Wąsy i uśmiech
ax.add_patch(patches.Ellipse((-0.65, 2.35), 1.3, 0.55, angle=15, color=stroj["fur"]))
ax.add_patch(patches.Ellipse((0.65, 2.35), 1.3, 0.55, angle=-15, color=stroj["fur"]))
ax.add_patch(patches.Arc((0, 2.15), 0.9, 0.6, theta1=200, theta2=340, color="#ffffff", lw=2.5))

# Nos
ax.add_patch(patches.Circle((0, 2.95), 0.38, color=SKORA_CIEN))
ax.add_patch(patches.Circle((-0.08, 3.03), 0.32, color=SKORA_SWIATLO))

# Brwi, oczy lub okulary przeciwsłoneczne
ax.add_patch(patches.Ellipse((-0.7, 4.15), 0.75, 0.22, angle=10, color=stroj["fur"]))
ax.add_patch(patches.Ellipse((0.7, 4.15), 0.75, 0.22, angle=-10, color=stroj["fur"]))

if tryb_cool:
    # Okulary przeciwsłoneczne
    ax.add_patch(patches.FancyBboxPatch((-1.45, 3.25), 1.2, 0.65, boxstyle="round,pad=0.05,rounding_size=0.15", color="#111111", ec="#ffd54f", lw=1.5))
    ax.add_patch(patches.FancyBboxPatch((0.25, 3.25), 1.2, 0.65, boxstyle="round,pad=0.05,rounding_size=0.15", color="#111111", ec="#ffd54f", lw=1.5))
    ax.plot([-0.25, 0.25], [3.65, 3.65], color="#ffd54f", lw=2.5)
    # Odblask na szkłach
    ax.plot([-1.2, -0.8], [3.4, 3.75], color="white", alpha=0.4, lw=2)
    ax.plot([0.5, 0.9], [3.4, 3.75], color="white", alpha=0.4, lw=2)
else:
    # Oczy z błyskiem
    ax.add_patch(patches.Circle((-0.7, 3.6), 0.26, color="white"))
    ax.add_patch(patches.Circle((0.7, 3.6), 0.26, color="white"))
    ax.add_patch(patches.Circle((-0.7, 3.6), 0.15, color="#1a1a1a"))
    ax.add_patch(patches.Circle((0.7, 3.6), 0.15, color="#1a1a1a"))
    ax.add_patch(patches.Circle((-0.75, 3.66), 0.05, color="white"))
    ax.add_patch(patches.Circle((0.65, 3.66), 0.05, color="white"))

# 5. Czapka Mikołaja (z miękkim zagięciem i puszystym pomponem)
if pokaz_czapke:
    czapka_punkty = [(-2.0, 4.6), (2.0, 4.6), (2.5, 6.2), (3.4, 5.2), (1.2, 7.2), (-0.8, 6.6)]
    ax.add_patch(patches.Polygon(czapka_punkty, closed=True, color=stroj["main"]))
    # Obszycie czapki
    ax.add_patch(patches.FancyBboxPatch((-2.2, 4.35), 4.4, 0.75, boxstyle="round,pad=0.05,rounding_size=0.35", color=stroj["fur"]))
    # Puszysty pompon
    ax.add_patch(patches.Circle((3.5, 5.1), 0.65, color=stroj["fur_shadow"]))
    ax.add_patch(patches.Circle((3.42, 5.18), 0.58, color=stroj["fur"]))

# 6. Śnieżyca na pierwszym planie
if pokaz_snieg and liczba_platkow > 0:
    np.random.seed(77)
    sx = np.random.uniform(-9.8, 9.8, liczba_platkow)
    sy = np.random.uniform(-9.8, 11.8, liczba_platkow)
    rozmiary = np.random.uniform(8, 45, liczba_platkow)
    przezroczystosc = np.random.uniform(0.35, 0.9, liczba_platkow)
    ax.scatter(sx, sy, color="white", s=rozmiary, alpha=przezroczystosc, edgecolors="none")

st.pyplot(fig)

# Podpis pod grafiką
st.caption(f"Aktywna sceneria: **{pora_dnia}** | Strój: **{kolor_stroju}**")
