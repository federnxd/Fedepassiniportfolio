#!/usr/bin/env python3
"""Genera el sitio de Mitica Studio desde una sola fuente.

  /brand.css             la identidad: colores y tipografias. Un solo lugar.
  /navbar.css            la barra fija. Acotada, para convivir con estilos ajenos.
  /styles.css            el resto de las paginas propias.
  /index.html            la landing
  /books|designs|remotejobs/index.html   marcadores
  /audio/index.html      la pagina de Fede: se le inyecta la barra, nada mas.

  scratchpad/landing_mitica_v1.html      copia de revision, con todo adentro
"""

import base64
import pathlib
import re

REPO = pathlib.Path(__file__).resolve().parent.parent
SVG = REPO / "brand"    # las marcas que usa el sitio
SCRATCH = REPO / "tools"

FONTS = (
    "https://fonts.googleapis.com/css2?family=Cinzel:wght@400;700"
    "&family=EB+Garamond:ital,wght@0,400;0,500;1,400"
    "&family=Montserrat:wght@400;500;700&display=swap"
)

BRANCHES = [
    ("audio", "AUDIO", "/audio", "#1E4D5C", "Audio production and post-production."),
    ("books", "BOOKS", "/books", "#8B5A3C", "Our publishing house."),
    ("designs", "DESIGNS", "/designs", "#2F7F73", "Graphic design, image and video."),
    ("jobs", "JOBS", "/remotejobs", "#6B4E8C", "Open remote roles we can refer you to."),
]

MOTTO = "What is made well is not forgotten."

HOLDERS = [
    ("books", "books", "M&iacute;tica Books opens soon. Our first titles are on their way."),
    ("designs", "designs", "M&iacute;tica Designs opens soon."),
    ("remotejobs", "jobs", "M&iacute;tica Jobs opens soon."),
]

# El menu interno del portfolio de audio.
AUDIO_MENU = [
    ("#projects", "My Projects"),
    ("#about", "About Me"),
    ("#contact", "Contact"),
]

# ---------------------------------------------------------------------
# CSS
# ---------------------------------------------------------------------

BRAND_CSS = """/* =================================================================
   MÍTICA STUDIO — la identidad.
   ESTE ES EL ÚNICO LUGAR donde viven los colores y las tipografías.
   Cambiar una línea de acá cambia el sitio entero.
   ================================================================= */
:root {
  --ink:        #0B0E10;   /* fondo de página */
  --ink-soft:   #141A1E;   /* superficies */
  --cream:      #F4EBD9;   /* texto principal */
  --cream-dim:  #A9A49A;   /* texto secundario */
  --rule:       rgba(244,235,217,.14);

  --studio:     #161B1F;
  --audio:      #1E4D5C;
  --books:      #8B5A3C;
  --designs:    #2F7F73;
  --jobs:       #6B4E8C;

  /* Las dos letras del logo (LOGO-MITICA-STUDIO.md §6.3 y §6.4).
     MÍTICA está calcada, no es una fuente: Cinzel 700 es lo más parecido.
     STUDIO y las palabras de rama son Montserrat 700 con espaciado amplio. */
  --display: "Cinzel", Georgia, serif;
  --word:    "Montserrat", system-ui, sans-serif;
  --serif:   "EB Garamond", Georgia, "Times New Roman", serif;
  --sans:    "Montserrat", system-ui, -apple-system, "Segoe UI", sans-serif;

  --bar-h: 64px;
  --gutter: 24px;
  --maxw: 1140px;
}
"""

NAVBAR_CSS = """/* =================================================================
   MÍTICA STUDIO — la barra fija.
   Todo acá cuelga de .mitica-bar, para poder montarla en una página
   que ya tiene estilos propios sin pisarle nada.
   ================================================================= */
.mitica-bar, .mitica-bar * { box-sizing: border-box; }

.mitica-bar {
  position: sticky;
  top: 0;
  z-index: 900;
  height: var(--bar-h, 64px);
  background: rgba(11,14,16,.92);
  backdrop-filter: blur(12px);
  -webkit-backdrop-filter: blur(12px);
  border-bottom: 1px solid var(--rule, rgba(244,235,217,.14));
  font-family: var(--sans, system-ui, sans-serif);
  line-height: 1.6;
}

.mitica-bar a { text-decoration: none; color: inherit; }
.mitica-bar img { display: block; }

.mitica-bar .bar-in {
  height: 100%;
  width: 100%;
  max-width: var(--maxw, 1140px);
  margin-inline: auto;
  padding-inline: var(--gutter, 24px);
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.mitica-bar .brand { display: flex; align-items: center; gap: 11px; flex-shrink: 0; }

/* el tile del logo es casi del color de la barra: un borde lo separa */
.mitica-bar .brand-mark {
  width: 34px;
  height: 34px;
  border-radius: 5px;
  border: 1px solid rgba(244,235,217,.22);
}

/* reproduce la composición del logo: MÍTICA calcado + STUDIO en sans espaciada */
.mitica-bar .brand-name {
  display: inline-flex;
  align-items: baseline;
  gap: .5em;
  text-transform: uppercase;
  white-space: nowrap;
  color: var(--cream, #F4EBD9);
}

.mitica-bar .bn-mitica { font-family: var(--display, Georgia, serif); font-weight: 700; font-size: 16px; letter-spacing: .03em; }
.mitica-bar .bn-word   { font-family: var(--word, sans-serif);        font-weight: 700; font-size: 10px; letter-spacing: .2em; }

.mitica-bar .nav {
  display: flex;
  align-items: center;
  gap: 8px;
  margin: 0;
  padding: 0;
  list-style: none;
  height: 100%;
}

.mitica-bar .nav-item { position: relative; display: flex; align-items: center; height: 100%; }

/* Cada botón lleva el color de su rama, el mismo del logo. En reposo apenas
   se insinúa; al pasar el mouse el borde se enciende y el fondo se tiñe. */
.mitica-bar .nav-link {
  display: inline-block;
  padding: 7px 13px;
  border: 1px solid rgba(244,235,217,.22);
  border-color: color-mix(in srgb, var(--brand, #F4EBD9) 62%, transparent);
  border-radius: 5px;
  font-size: 11.5px;
  font-weight: 500;
  letter-spacing: .13em;
  color: var(--cream-dim, #A9A49A);
  white-space: nowrap;
  transition: color .18s, background-color .18s, border-color .18s;
}

.mitica-bar .nav-link:hover,
.mitica-bar .nav-link:focus-visible,
.mitica-bar .nav-item[data-open="true"] > .nav-link,
.mitica-bar .nav-link[aria-current="page"] {
  color: var(--cream, #F4EBD9);
  border-color: rgba(244,235,217,.45);
  border-color: color-mix(in srgb, var(--brand, #F4EBD9) 100%, transparent);
  background: rgba(244,235,217,.07);
  background: color-mix(in srgb, var(--brand, #F4EBD9) 26%, transparent);
}

/* ---- el desplegable de AUDIO ---- */
/* se abre hacia la derecha, alineado al borde izquierdo de su botón */
.mitica-bar .nav-menu {
  position: absolute;
  top: 100%;
  left: 0;
  right: auto;
  min-width: 212px;
  padding: 7px;
  background: #11161A;
  border: 1px solid var(--rule, rgba(244,235,217,.14));
  border-radius: 7px;
  box-shadow: 0 14px 34px rgba(0,0,0,.5);
  opacity: 0;
  visibility: hidden;
  transform: translateY(-5px);
  transition: opacity .15s, transform .15s, visibility .15s;
}

.mitica-bar .nav-item:hover > .nav-menu,
.mitica-bar .nav-item:focus-within > .nav-menu,
.mitica-bar .nav-item[data-open="true"] > .nav-menu {
  opacity: 1;
  visibility: visible;
  transform: translateY(0);
}

.mitica-bar .nav-menu a {
  display: block;
  padding: 7px 11px;
  border-radius: 4px;
  font-size: 13px;
  font-weight: 400;
  letter-spacing: .01em;
  color: var(--cream-dim, #A9A49A);
  white-space: nowrap;
  transition: color .15s, background-color .15s;
}

.mitica-bar .nav-menu a:hover,
.mitica-bar .nav-menu a:focus-visible {
  color: var(--cream, #F4EBD9);
  background: rgba(244,235,217,.08);
}

.mitica-bar .nav-menu hr {
  margin: 6px 11px;
  border: 0;
  border-top: 1px solid var(--rule, rgba(244,235,217,.14));
}

/* la franja del color de la rama, arriba del desplegable */
.mitica-bar .nav-menu::before {
  content: "";
  position: absolute;
  inset: 0 0 auto 0;
  height: 2px;
  border-radius: 7px 7px 0 0;
  background: var(--menu-accent, var(--audio, #1E4D5C));
}

/* la barra es fija: al llegar por un enlace con ancla, la sección tiene que
   frenar DEBAJO de ella y no quedar tapada. Va acá porque es culpa de la barra. */
:target { scroll-margin-top: calc(var(--bar-h, 64px) + 14px); }
html { scroll-behavior: smooth; }

@media (max-width: 720px) {
  .mitica-bar { --gutter: 16px; --bar-h: 58px; }
  .mitica-bar .brand-name { display: none; }
  .mitica-bar .nav { gap: 6px; }
  .mitica-bar .nav-link { padding: 6px 9px; font-size: 11.5px; letter-spacing: .1em; }
  /* en pantalla angosta se alinea al borde derecho, para no salirse */
  .mitica-bar .nav-menu { left: auto; right: 0; min-width: 196px; max-height: 64svh; overflow-y: auto; }
  .mitica-bar .nav-menu a { padding: 9px 11px; }
}

@media (prefers-reduced-motion: reduce) {
  .mitica-bar * { transition: none !important; }
}
"""

PAGE_CSS = """/* =================================================================
   MÍTICA STUDIO — las páginas propias (landing y marcadores).
   La identidad está en brand.css; la barra, en navbar.css.
   ================================================================= */
*, *::before, *::after { box-sizing: border-box; }

html { -webkit-text-size-adjust: 100%; }

body {
  margin: 0;
  min-height: 100svh;
  display: flex;
  flex-direction: column;
  background: var(--ink);
  color: var(--cream);
  font-family: var(--sans);
  font-size: 17px;
  line-height: 1.6;
  -webkit-font-smoothing: antialiased;
}

/* el contenido se centra en el alto sobrante */
main {
  flex: 1 0 auto;
  display: flex;
  flex-direction: column;
  justify-content: center;
}

img { display: block; max-width: 100%; height: auto; }
a { color: inherit; text-decoration: none; }

.wrap {
  width: 100%;
  max-width: var(--maxw);
  margin-inline: auto;
  padding-inline: var(--gutter);
}

/* ---------------- bloque central ---------------- */
.hero {
  padding: clamp(26px, 4.5vh, 56px) 0 clamp(26px, 4.5vh, 52px);
  text-align: center;
}

.hero-mark {
  width: clamp(184px, 26vh, 268px);
  aspect-ratio: 1 / 1;
  margin-inline: auto;
  border-radius: 12px;
}

.motto {
  font-family: var(--serif);
  font-weight: 400;
  font-size: clamp(1.5rem, 1.1rem + 1.7vw, 2.5rem);
  line-height: 1.22;
  letter-spacing: .005em;
  margin: clamp(20px, 3.2vh, 36px) auto 0;
  max-width: 19em;
  text-wrap: balance;
}

/* ---------------- las cuatro puertas ---------------- */
/* algo más angosto que el resto: baja el alto de los tiles sin achicarlos de más */
.doors.wrap { max-width: 1000px; }

.doors {
  display: grid;
  grid-template-columns: repeat(4, 1fr);
  gap: clamp(13px, 1.7vw, 20px);
  padding-bottom: clamp(20px, 3.5vh, 44px);
}

.door { display: flex; flex-direction: column; gap: 12px; }

.door-mark {
  width: 100%;
  aspect-ratio: 1 / 1;
  border-radius: 10px;
  outline: 1px solid transparent;
  outline-offset: 3px;
  transition: outline-color .2s, transform .2s;
}

.door:hover .door-mark,
.door:focus-visible .door-mark {
  outline-color: var(--brand);
  transform: translateY(-3px);
}

.door-line {
  margin: 0;
  font-size: 13.5px;
  line-height: 1.55;
  min-height: 3.1em;        /* reserva dos líneas: las cuatro quedan parejas */
  color: var(--cream-dim);
  transition: color .2s;
}

.door:hover .door-line,
.door:focus-visible .door-line { color: var(--cream); }

/* ---------------- páginas marcador ---------------- */
.holder-line {
  margin: clamp(14px, 2.2vh, 22px) auto 0;
  max-width: 30em;
  font-size: 15px;
  color: var(--cream-dim);
  text-wrap: balance;
}

/* ---------------- pie ---------------- */
.foot {
  flex-shrink: 0;
  border-top: 1px solid var(--rule);
  padding: clamp(14px, 2.2vh, 22px) 0 clamp(16px, 2.6vh, 26px);
}

.foot-in {
  display: flex;
  flex-wrap: wrap;
  gap: 10px 22px;
  justify-content: space-between;
  font-size: 13px;
  color: var(--cream-dim);
}

/* ---------------- adaptación ---------------- */
@media (max-width: 920px) { .doors { grid-template-columns: repeat(2, 1fr); } }

@media (max-width: 720px) { :root { --gutter: 16px; --bar-h: 58px; } }

@media (max-width: 420px) {
  .doors { grid-template-columns: 1fr; gap: 26px; }
  .door { flex-direction: row; align-items: center; gap: 16px; }
  .door-mark { width: 104px; flex-shrink: 0; }
}

@media (prefers-reduced-motion: reduce) { * { transition: none !important; } }
"""

# En pantallas tactiles no hay "pasar el mouse": el primer toque abre el menu.
NAV_JS = """<script>
(function () {
  var bar = document.querySelector('.mitica-bar');
  if (!bar) return;
  var fine = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
  if (fine) return;                       // con mouse alcanza el CSS
  bar.querySelectorAll('.nav-item > .nav-menu').forEach(function (menu) {
    var item = menu.parentNode, link = item.querySelector('.nav-link');
    link.addEventListener('click', function (e) {
      if (item.getAttribute('data-open') !== 'true') {
        e.preventDefault();               // el primer toque abre; el segundo entra
        item.setAttribute('data-open', 'true');
      }
    });
  });
  document.addEventListener('click', function (e) {
    bar.querySelectorAll('[data-open="true"]').forEach(function (it) {
      if (!it.contains(e.target)) it.removeAttribute('data-open');
    });
  });
})();
</script>"""


# ---------------------------------------------------------------------
# HTML
# ---------------------------------------------------------------------

def embedded(name):
    data = (SVG / name).read_bytes()
    return "data:image/svg+xml;base64," + base64.b64encode(data).decode("ascii")


def asset(prefix):
    return lambda name: f"{prefix}brand/{name}"


def navbar(url_for, home, current=None, audio_prefix="/audio"):
    """La barra. `audio_prefix` es '' dentro de la propia pagina de audio,
    asi sus anclas no recargan."""
    icono = url_for("mitica-studio_icono_1x1.svg")
    items = []
    for _slug, label, route, color, _line in BRANCHES:
        cur = ' aria-current="page"' if route == current else ""
        brand = f'style="--brand: {color}; --menu-accent: {color}"'
        if route != "/audio":
            items.append(
                f'          <li class="nav-item" {brand}>'
                f'<a class="nav-link"{cur} href="{route}">{label}</a></li>'
            )
            continue
        menu = "\n".join(
            "              <hr>" if a is None
            else f'              <a href="{audio_prefix}{a}">{t}</a>'
            for a, t in AUDIO_MENU
        )
        items.append(
            f'          <li class="nav-item" {brand}>\n'
            f'            <a class="nav-link"{cur} href="{route}" aria-haspopup="true">{label}</a>\n'
            f'            <div class="nav-menu" role="menu" aria-label="Audio sections">\n'
            f"{menu}\n"
            f"            </div>\n"
            f"          </li>"
        )
    nav = "\n".join(items)

    return f"""  <header class="mitica-bar">
    <div class="bar-in">
      <a class="brand" href="{home}" aria-label="M&iacute;tica Studio &mdash; home">
        <img class="brand-mark" src="{icono}" alt="" width="1000" height="1000">
        <span class="brand-name"><span class="bn-mitica">M&iacute;tica</span><span class="bn-word">Studio</span></span>
      </a>
      <ul class="nav" aria-label="Sections">
{nav}
      </ul>
    </div>
  </header>"""


def shell(title, description, head_extra, body, url_for, prefix, current=None):
    home = prefix if prefix else "/"
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{description}">
<link rel="icon" href="{url_for('mitica-studio_icono_1x1.svg')}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{FONTS}" rel="stylesheet">
{head_extra}
</head>
<body>

{navbar(url_for, home, current)}

{body}

  <footer class="foot">
    <div class="foot-in wrap">
      <span>&copy; 2026 M&iacute;tica Studio</span>
      <span>mitica-studio.com</span>
    </div>
  </footer>

{NAV_JS}
</body>
</html>
"""


def landing(url_for, head_extra, prefix=""):
    doors = "\n".join(
        f"""        <a class="door" href="{route}" style="--brand: {color}">
          <img class="door-mark" src="{url_for(f'mitica-{slug}_A_1x1.svg')}" alt="Mítica {label.title()}" width="1000" height="1000">
          <p class="door-line">{line}</p>
        </a>"""
        for slug, label, route, color, line in BRANCHES
    )
    body = f"""  <main>
    <section class="hero wrap">
      <img class="hero-mark" src="{url_for('mitica-studio_A_1x1.svg')}" alt="M&iacute;tica Studio" width="1000" height="1000">
      <h1 class="motto">{MOTTO}</h1>
    </section>

    <nav class="doors wrap" aria-label="Branches">
{doors}
    </nav>
  </main>"""
    return shell(
        "M&iacute;tica Studio",
        "M&iacute;tica Studio &mdash; audio production, publishing and design.",
        head_extra, body, url_for, prefix,
    )


def holder(route, slug, line, url_for, head_extra, prefix):
    label = dict((s, l) for s, l, *_ in BRANCHES)[slug]
    body = f"""  <main>
    <section class="hero wrap">
      <img class="hero-mark" src="{url_for(f'mitica-{slug}_A_1x1.svg')}" alt="M&iacute;tica {label.title()}" width="1000" height="1000">
      <h1 class="motto">In the workshop.</h1>
      <p class="holder-line">{line}</p>
    </section>
  </main>"""
    return shell(
        f"M&iacute;tica {label.title()}",
        line.replace("&iacute;", "i"),
        head_extra, body, url_for, prefix, current=f"/{route}",
    )


# ---------------------------------------------------------------------
# la pagina de audio: se le injerta la barra, su contenido no se toca
# ---------------------------------------------------------------------

OPEN, CLOSE = "<!-- MITICA-NAV -->", "<!-- /MITICA-NAV -->"
H_OPEN, H_CLOSE = "<!-- MITICA-HERO -->", "<!-- /MITICA-HERO -->"

AUDIO_HERO = f"""{H_OPEN}
        <div class="hero-cover">
            <img class="mitica-hero-logo" src="../brand/mitica-audio_A_1x1.svg"
                 alt="M&iacute;tica Audio" width="1000" height="1000">
            <p class="mitica-hero-name">Federico Passini</p>
            <p class="mitica-hero-role">Audio production and post-production specialist</p>
            <p class="mitica-hero-tag">Making your sound unforgettable.</p>
        </div>
        {H_CLOSE}"""

# Ajustes propios, al final del head: no se toca el CSS de Fede, se corrige encima.
AUDIO_CSS = """    <!-- MITICA-FIX -->
    <style>
      /* El hero traia la portada como imagen de fondo, con la leyenda dibujada
         adentro. Ahora el logo y la leyenda son contenido real. */
      .hero-cover {
        background-image: none !important;
        background-color: var(--ink, #0B0E10) !important;
        color: var(--cream, #F4EBD9) !important;
        /* la barra vieja era flotante y estos 50px la compensaban; la nueva
           ocupa su lugar, asi que sobraban y cortaban los botones de abajo */
        margin-top: 0 !important;
        height: auto !important;
        min-height: calc(100svh - var(--bar-h, 64px) - 142px);
        gap: clamp(10px, 1.6vh, 18px);
        padding: clamp(24px, 4vh, 48px) 24px;
      }

      .mitica-hero-logo {
        width: clamp(230px, 46vh, 470px);
        height: auto;
        aspect-ratio: 1 / 1;
        border-radius: 12px;
      }

      /* misma jerarquia que el logo: el nombre en la romana, el rol en sans espaciada */
      .mitica-hero-name {
        margin: clamp(6px, 1.4vh, 14px) 0 0;
        font-family: var(--display, Georgia, serif);
        font-weight: 700;
        font-size: clamp(1.7rem, 1.1rem + 2.5vw, 3.1rem);
        line-height: 1.1;
        letter-spacing: .03em;
        text-transform: uppercase;
        color: var(--cream, #F4EBD9);
      }

      .mitica-hero-role {
        margin: 0;
        font-family: var(--word, sans-serif);
        font-weight: 700;
        font-size: clamp(.76rem, .64rem + .5vw, 1.04rem);
        letter-spacing: .19em;
        line-height: 1.45;
        text-transform: uppercase;
        text-wrap: balance;
        color: var(--cream, #F4EBD9);
      }

      .mitica-hero-tag {
        margin: clamp(4px, 1vh, 10px) 0 0;
        max-width: 34em;
        font-family: var(--serif, Georgia, serif);
        font-size: clamp(1.08rem, .98rem + .4vw, 1.34rem);
        line-height: 1.4;
        color: var(--cream-dim, #A9A49A);
        text-wrap: balance;
      }

      .hero-buttons-container { padding-bottom: 18px; }

      /* Los tres botones venian con el azul, rojo y verde genericos de la
         plantilla. Pasan a la paleta de marca, con jerarquia:
         ver el trabajo manda, sobre mi acompaña, contacto cierra. */
      .hero-buttons .btn {
        background: var(--audio, #1E4D5C) !important;
        border: 2px solid var(--audio, #1E4D5C) !important;
        color: var(--cream, #F4EBD9) !important;
        font-weight: 600;
        letter-spacing: .02em;
      }

      .hero-buttons .btn:hover { background: #2A6679 !important; border-color: #2A6679 !important; }

      .hero-buttons .btn-about {
        background: transparent !important;
        color: var(--audio, #1E4D5C) !important;
      }

      .hero-buttons .btn-about:hover {
        background: var(--audio, #1E4D5C) !important;
        color: var(--cream, #F4EBD9) !important;
      }

      .hero-buttons .btn-outline {
        background: var(--studio, #161B1F) !important;
        border-color: var(--studio, #161B1F) !important;
        color: var(--cream, #F4EBD9) !important;
      }

      .hero-buttons .btn-outline:hover { background: #262E35 !important; border-color: #262E35 !important; }

      /* en una ventana baja el conjunto no entra junto con los botones:
         se achica por altura, no por ancho */
      @media (max-height: 820px) {
        .mitica-hero-logo { width: clamp(190px, 39vh, 400px); }
        .hero-cover { padding-block: clamp(14px, 2.2vh, 30px); gap: clamp(6px, 1.1vh, 12px); }
      }

      @media (max-width: 720px) {
        .hero-cover { min-height: calc(100svh - var(--bar-h, 58px) - 150px); }
      }
    </style>
    <!-- /MITICA-FIX -->"""


def graft_audio():
    page = REPO / "audio" / "index.html"
    t = page.read_text(encoding="utf-8")

    bar = (OPEN + "\n"
           + navbar(asset("../"), "../", current="/audio", audio_prefix="")
           + "\n" + CLOSE)

    if OPEN in t:                                   # ya injertada: se reemplaza
        t = re.sub(re.escape(OPEN) + r".*?" + re.escape(CLOSE), bar, t, flags=re.S)
        how = "barra actualizada"
    else:                                           # primera vez: ocupa el lugar del header
        t, n = re.subn(r"<header>.*?</header>", bar, t, count=1, flags=re.S)
        if not n:
            raise SystemExit("no encontre el <header> de la pagina de audio")
        how = "barra injertada en lugar del header viejo"

    # el hero: el logo y la leyenda, en lugar de la portada de fondo
    if H_OPEN in t:
        t = re.sub(re.escape(H_OPEN) + r".*?" + re.escape(H_CLOSE), AUDIO_HERO, t, flags=re.S)
    else:
        t, n = re.subn(r'<div class="hero-cover">\s*</div>', AUDIO_HERO, t, count=1)
        if not n:
            raise SystemExit("no encontre el div .hero-cover vacio")
        how += " + hero rehecho"

    # los estilos de la barra, sin tocar los suyos
    if "../navbar.css" not in t:
        t = t.replace("<style>",
                      '<link rel="stylesheet" href="../brand.css">\n'
                      '    <link rel="stylesheet" href="../navbar.css">\n    <style>', 1)
        how += " + estilos enlazados"

    # las fuentes de marca: se comprueban aparte, no vienen con el CSS
    if "fonts.googleapis" not in t:
        t = t.replace("<style>",
                      '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
                      '    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
                      f'    <link href="{FONTS}" rel="stylesheet">\n    <style>', 1)
        how += " + fuentes enlazadas"

    # los ajustes propios van DESPUES de su <style>, para pisarlo
    if "<!-- MITICA-FIX -->" in t:
        t = re.sub(r"    <!-- MITICA-FIX -->.*?<!-- /MITICA-FIX -->", AUDIO_CSS, t, flags=re.S)
    else:
        t = t.replace("</head>", AUDIO_CSS + "\n</head>", 1)
        how += " + ajustes de hero"

    if "mitica-bar" in t and NAV_JS not in t:
        t = t.replace("</body>", NAV_JS + "\n</body>", 1)
        how += " + script tactil"

    page.write_text(t, encoding="utf-8")
    return how


# ---------------------------------------------------------------------
# salida
# ---------------------------------------------------------------------

(REPO / "brand.css").write_text(BRAND_CSS, encoding="utf-8")
(REPO / "navbar.css").write_text(NAVBAR_CSS, encoding="utf-8")
(REPO / "styles.css").write_text(PAGE_CSS, encoding="utf-8")

HEAD = ('<link rel="stylesheet" href="{p}brand.css">\n'
        '<link rel="stylesheet" href="{p}navbar.css">\n'
        '<link rel="stylesheet" href="{p}styles.css">')

(REPO / "index.html").write_text(
    landing(asset(""), HEAD.format(p="")), encoding="utf-8")

for route, slug, line in HOLDERS:
    d = REPO / route
    d.mkdir(exist_ok=True)
    (d / "index.html").write_text(
        holder(route, slug, line, asset("../"), HEAD.format(p="../"), "../"),
        encoding="utf-8")

print("  audio/index.html       " + graft_audio())

(SCRATCH / "landing_mitica_v1.html").write_text(
    landing(embedded, f"<style>\n{BRAND_CSS}\n{NAVBAR_CSS}\n{PAGE_CSS}</style>"),
    encoding="utf-8")

for p in ["brand.css", "navbar.css", "styles.css", "index.html",
          "books/index.html", "designs/index.html", "remotejobs/index.html"]:
    print(f"  {p:22} {(REPO / p).stat().st_size / 1024:6.1f} KB")
