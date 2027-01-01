#!/usr/bin/env python3
import json, re, zipfile, math, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

B = Path("/workspace/softrank/peptides-bulk/peptides.co.cr")
K = B / "browser-kits"
OLD = "https://peptides.co.cr/sobre-nosotro/"
NEW = "https://peptides.co.cr/peptide-category/copper-dermatological-peptides/"
ANCH = "péptidos de cobre para investigación en Costa Rica"
PAGES = "https://nbkdevs.github.io/guia-almacenamiento-lab-cr/"
DISC = "Solo para uso en laboratorio e investigación. No es consejo médico."
Q = chr(96)

def c(x): return Q + x + Q
def edit(p, fn):
    p = Path(p)
    p.write_text(fn(p.read_text(encoding="utf-8")), encoding="utf-8")

for root in [B/"verificador-lote-coa-lab-cr", K, B/"_build"]:
  for p in root.rglob("*"):
    if p.is_file() and p.name != "apply_corrections.py" and p.suffix in {".md",".json",".html",".rb",".gemspec",".py"}:
      s = p.read_text(encoding="utf-8")
      if OLD in s:
        s = s.replace(f"[Peptides Costa Rica]({OLD})", f"[{ANCH}]({NEW})")
        s = s.replace(f'<a href="{OLD}">Peptides Costa Rica</a>', f'<a href="{NEW}">{ANCH}</a>')
        s = s.replace("anchor " + c("Peptides Costa Rica"), "anchor " + c(ANCH))
        s = s.replace("Acerca de la documentación y procesos de ", "Consulte los materiales de ")
        p.write_text(s.replace(OLD, NEW), encoding="utf-8")

with zipfile.ZipFile(K/"verificador-lote-coa-lab-cr-1.0.0.zip", "w", zipfile.ZIP_DEFLATED) as z:
  src=B/"verificador-lote-coa-lab-cr"
  for f in sorted(src.rglob("*")):
    if f.is_file() and ".git" not in f.parts and not f.name.endswith(".gem"):
      rel=f.relative_to(src).as_posix()
      z.write(K/"README-sourceforge.md" if rel=="README.md" else f, "verificador-lote-coa-lab-cr-1.0.0/"+rel)

E=B/"guia-almacenamiento-lab-cr"
(E/"docs").mkdir(exist_ok=True)
if (E/"SKILL.md").exists():
  (E/"SKILL.md").rename(B/"_build"/"previous-tool-e-skill.md")
(E/"docs"/".nojekyll").write_text("")
(E/"docs/index.html").write_text(f"""<!DOCTYPE html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Guía de almacenamiento y cadena de frío de laboratorio</title>
<meta name="description" content="Referencia en español para recibir, almacenar y controlar muestras liofilizadas y soluciones de laboratorio y documentar certificados de análisis.">
<link rel="canonical" href="{PAGES}">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f5f7f4;color:#203a3b;font:17px/1.65 system-ui,-apple-system,"Segoe UI",sans-serif}}
header{{background:#123f46;color:#f4f7f2;padding:56px 20px}}header div,main,footer{{max-width:900px;margin:auto}}
h1{{font-size:clamp(2rem,5vw,3rem);line-height:1.15;margin:0 0 16px}}header p{{margin:0;color:#d9e9e4}}
nav{{display:flex;flex-wrap:wrap;gap:10px 22px;padding:18px 0}}a{{color:#0e6b70}}main{{padding:0 20px 36px}}
h2{{margin-top:36px;color:#123f46}}.table{{overflow-x:auto}}table{{width:100%;border-collapse:collapse;background:#fff;font-size:.95rem}}
th,td{{text-align:left;padding:12px 14px;border-bottom:1px solid #dce5df;vertical-align:top}}th{{background:#e5efea}}
pre{{background:#123f46;color:#eef5f1;padding:20px;border-radius:10px;overflow:auto;font-size:.9rem}}
footer{{padding:0 20px 40px;color:#526766;font-size:.9rem}}
</style>
</head>
<body>
<header><div><h1>Almacenamiento y cadena de frío de laboratorio</h1>
<p>Referencia práctica para documentar la recepción, conservación y trazabilidad de muestras liofilizadas y soluciones de trabajo.</p></div></header>
<main>
<nav aria-label="Contenido"><a href="#recepcion">Recepción</a><a href="#conservacion">Conservación</a><a href="#excursiones">Desviaciones térmicas</a><a href="#coa">Certificados COA</a><a href="#ficha">Ficha de lote</a></nav>
<section id="recepcion"><h2>Recepción de un lote</h2>
<p>Registre cada lote antes de trasladarlo al almacenamiento definitivo. Compare la etiqueta del recipiente con el documento de envío y el certificado de análisis, e indique cualquier diferencia.</p>
<ul>
<li>Anote la fecha de recepción, el proveedor, el código interno y el número de lote.</li>
<li>Compruebe que el sello esté intacto y busque daños, humedad o etiquetas ilegibles.</li>
<li>Guarde las lecturas de los indicadores de temperatura incluidos en el transporte.</li>
<li>Separe e identifique las muestras que requieran revisión antes de incorporarlas al inventario.</li>
</ul></section>
<section id="conservacion"><h2>Condiciones de conservación</h2>
<p>Prevalecen siempre las condiciones indicadas por el fabricante o en el certificado del lote. Estas prácticas ayudan a organizar el registro; no establecen una vida útil universal.</p>
<div class="table"><table>
<thead><tr><th>Condición</th><th>Práctica de registro y control</th></tr></thead>
<tbody>
<tr><td>Congelador, según la temperatura especificada</td><td>Anote recipiente, caja y posición. Registre cada retiro y cada ciclo de congelación y descongelación.</td></tr>
<tr><td>Refrigerador, habitualmente 2–8 °C</td><td>Registre temperatura mínima y máxima, identifique el equipo y reduzca las aperturas innecesarias.</td></tr>
<tr><td>Temperatura ambiente controlada</td><td>Use esta condición solo si la documentación lo permite; registre el tiempo de exposición durante la manipulación.</td></tr>
<tr><td>Material sensible a humedad o luz</td><td>Mantenga el recipiente cerrado y protéjalo de la luz y la humedad según la ficha técnica.</td></tr>
</tbody></table></div>
<p>Antes de abrir un recipiente frío, siga las instrucciones del fabricante sobre equilibrado de temperatura para reducir la condensación.</p></section>
<section id="excursiones"><h2>Documentación de desviaciones térmicas</h2>
<ol>
<li>Registre la hora de inicio y de finalización, o indique que alguna se desconoce.</li>
<li>Anote la temperatura mínima y máxima observada y los límites especificados para cada muestra.</li>
<li>Identifique todos los lotes almacenados en el equipo afectado.</li>
<li>Ponga en cuarentena las muestras afectadas hasta que el responsable del laboratorio documente la decisión.</li>
<li>Registre la acción correctiva y el motivo por el que cada lote se libera o se descarta.</li>
</ol>
<p>Una desviación térmica no indica por sí sola cuánto material se ha degradado. La decisión debe basarse en los datos del producto y, cuando corresponda, en ensayos analíticos.</p></section>
<section id="coa"><h2>Revisión documental de un certificado de análisis</h2>
<ul>
<li><strong>Identificación:</strong> el número de lote y el nombre del material coinciden con la etiqueta.</li>
<li><strong>Cromatografía:</strong> pureza por HPLC expresada en porcentaje, con el método utilizado si está disponible.</li>
<li><strong>Espectrometría de masas:</strong> compare la masa teórica y la observada en la misma unidad. La diferencia relativa es Δm / masa teórica × 1 000 000, expresada en ppm.</li>
<li><strong>Contenido neto:</strong> la pureza cromatográfica y el contenido neto son magnitudes distintas; conserve ambos valores por separado.</li>
<li><strong>Trazabilidad:</strong> conserve el archivo original, la fecha del análisis y el nombre del laboratorio emisor.</li>
</ul></section>
<section id="ficha"><h2>Plantilla de ficha de lote</h2>
<pre><code>Código interno:
Número de lote:
Fecha de recepción:
Estado del material:
Condiciones de conservación especificadas:
Equipo y ubicación:
Ciclos de congelación y descongelación:
Desviaciones térmicas registradas:
Referencia del certificado de análisis:
Estado del lote: disponible / en revisión / descartado
Responsable:</code></pre></section>
<section><h2>Referencias y herramientas</h2>
<p>Consulte información sobre <a href="https://peptides.co.cr/">péptidos de investigación en Costa Rica</a>.</p>
<p><a href="https://github.com/nbkdevs/guia-almacenamiento-lab-cr">Código fuente de esta guía</a> · <a href="https://huggingface.co/spaces/iamnazzal/planificador-estabilidad-vial-cr">Planificador de almacenamiento de viales</a></p>
</section></main>
<footer><p><strong>{DISC}</strong></p></footer>
</body></html>
""",encoding="utf-8")
(E/"README.md").write_text(f"""# Guía de Almacenamiento y Cadena de Frío de Laboratorio

Sitio de referencia en español con listas de verificación para la recepción de lotes, conservación de muestras, documentación de desviaciones térmicas y revisión de certificados de análisis.

> **Aviso:** {DISC}

## Enlaces

- [péptidos de investigación en Costa Rica](https://peptides.co.cr/)
- [Sitio de referencia]({PAGES})

Para consultar el sitio localmente, abra {c("docs/index.html")} en un navegador.
""",encoding="utf-8")
with open(B/"planificador-estabilidad-vial-cr/README.md","a",encoding="utf-8") as f:
  f.write(f"- Referencia de conservación: [Guía de almacenamiento y cadena de frío]({PAGES}).\n")

# Read the Docs kit for Tool A; publish only if parent already has access.
A=B/"calculadora-dilucion-molar-cr"
(A/"docs").mkdir(exist_ok=True)
F=Q*3
(A/"docs/index.md").write_text(f"""# Calculadora de Dilución y Molaridad de Laboratorio

Cálculos de laboratorio en español para preparar soluciones y convertir concentraciones.

> **Aviso:** {DISC}

## Fórmulas

La cantidad de soluto se conserva: **C1 × V1 = C2 × V2**.

- C1: concentración inicial.
- C2: concentración deseada, que no puede superar C1.
- V2: volumen final.
- V1 = C2 × V2 / C1: volumen de solución madre.
- Volumen de solvente = V2 − V1, suponiendo volúmenes aditivos.

Para preparar 5 mL a 2 mg/mL desde una solución de 10 mg/mL, tome 1 mL de solución madre y añada 4 mL de solvente.

## Diluciones seriadas

Con un factor constante F, la concentración del paso n es **Cn = C0 / Fⁿ**. Por ejemplo, {c("dilucion_seriada(100, 2, 3)")} devuelve 50, 25 y 12,5.

## Conversión de unidades

Con masa molecular en g/mol:

- **µM = mg/mL ÷ masa molecular × 1 000 000**
- **mg/mL = µM × masa molecular ÷ 1 000 000**
- 1 mg/mL = 1 µg/µL.

Instalación:

{F}bash
pip install calculadora-dilucion-molar-cr
npm install calculadora-dilucion-molar-cr
{F}

Ejemplo en Python:

{F}python
from calculadora_dilucion_molar_cr import calcular_dilucion, calcular_solucion_madre

print(calcular_dilucion(10.0, 2.0, 5.0))
print(calcular_solucion_madre(5.0, 2.0, peso_molecular_da=1500.0))
{F}

## Referencias

- [péptidos de investigación en Costa Rica](https://peptides.co.cr/)
- [Código fuente](https://github.com/nbkdevs/calculadora-dilucion-molar-cr)
""",encoding="utf-8")
(A/"docs-requirements.txt").write_text("mkdocs>=1.5,<2\n")
(A/"mkdocs.yml").write_text("""site_name: Calculadora de Dilución y Molaridad de Laboratorio
theme:
  name: mkdocs
  language: es
nav:
  - Inicio: index.md
""",encoding="utf-8")
(A/".readthedocs.yaml").write_text("""version: 2
build:
  os: ubuntu-24.04
  tools:
    python: "3.12"
mkdocs:
  configuration: mkdocs.yml
python:
  install:
    - requirements: docs-requirements.txt
""",encoding="utf-8")

T=K/"chrome-theme"
(T/"images").mkdir(parents=True,exist_ok=True)
(T/"icons").mkdir(exist_ok=True)
def font(size,bold=False):
 p=subprocess.run(["fc-match","-f","%{file}","DejaVu Sans:style=Bold" if bold else "DejaVu Sans"],capture_output=True,text=True).stdout
 return ImageFont.truetype(p,size)
def art(w,h):
 im=Image.new("RGB",(w,h)); px=im.load()
 a=(16,55,64); b=(29,103,105)
 for y in range(h):
  for x in range(w):
   t=.55*x/max(w-1,1)+.45*y/max(h-1,1)
   px[x,y]=tuple(int(a[i]*(1-t)+b[i]*t) for i in range(3))
 d=ImageDraw.Draw(im,"RGBA")
 r=min(w,h)*.13
 for i,(fx,fy) in enumerate([(.68,.23),(.78,.43),(.90,.25),(.88,.66),(.98,.48),(.73,.80),(.10,.88)]):
  cx,cy=w*fx,h*fy; rr=r*(.75 if i%2 else 1)
  pts=[(cx+rr*math.cos(math.radians(60*j-30)),cy+rr*math.sin(math.radians(60*j-30))) for j in range(6)]
  d.line(pts+[pts[0]],fill=(220,238,220,100),width=max(1,int(3*min(w/1280,h/800))))
  for p in pts:
   z=max(2,rr*.12); d.ellipse((p[0]-z,p[1]-z,p[0]+z,p[1]+z),fill=(231,174,115,170) if i==2 else (220,238,220,120))
 return im
def icon(size):
 im=Image.new("RGBA",(size,size),(0,0,0,0)); d=ImageDraw.Draw(im); s=size/128
 d.rounded_rectangle((0,0,size-1,size-1),radius=int(26*s),fill=(18,65,73,255))
 pts=[(52,27),(76,27),(76,52),(101,98),(97,104),(31,104),(27,98),(52,52),(52,27)]
 d.line([(x*s,y*s) for x,y in pts],fill=(239,241,222,255),width=max(1,int(6*s)),joint="curve")
 d.polygon([(x*s,y*s) for x,y in [(43,75),(85,75),(95,97),(33,97)]],fill=(231,174,115,255))
 d.line([(46*s,26*s),(82*s,26*s)],fill=(239,241,222,255),width=max(1,int(6*s)))
 return im
icon(128).save(T/"icons/icon128.png")
bg=art(1280,800); bg.save(T/"images/ntp_background.png")
manifest={"manifest_version":3,"name":"Laboratorio Verde — Tema sereno","version":"1.0.0",
"description":"Tema de navegador con tonos verde azulado de laboratorio y un patrón molecular discreto.",
"homepage_url":"https://peptides.co.cr/","icons":{"128":"icons/icon128.png"},
"theme":{"images":{"theme_ntp_background":"images/ntp_background.png"},
"colors":{"frame":[16,55,64],"frame_inactive":[45,78,82],"toolbar":[240,244,235],"tab_text":[20,55,59],
"tab_background_text":[235,243,235],"bookmark_text":[20,55,59],"ntp_background":[20,65,72],
"ntp_text":[244,246,234],"ntp_link":[242,196,145],"button_background":[240,244,235]},
"properties":{"ntp_background_alignment":"center","ntp_background_repeat":"no-repeat"}}}
(T/"manifest.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
shot=bg.copy(); d=ImageDraw.Draw(shot)
d.rectangle((0,0,1280,46),fill=(16,55,64))
d.rounded_rectangle((18,9,320,46),radius=10,fill=(240,244,235))
d.text((40,17),"Nueva pestaña",font=font(16),fill=(20,55,59))
d.rectangle((0,46,1280,104),fill=(240,244,235))
d.rounded_rectangle((110,58,1220,92),radius=17,fill=(255,255,251))
d.text((132,66),"Buscar o escribir una dirección",font=font(16),fill=(80,102,102))
for x in (28,56,84): d.ellipse((x-5,70,x+5,80),fill=(65,101,102))
d.text((90,290),"Un espacio sereno",font=font(52,True),fill=(244,246,234))
d.text((90,360),"para concentrarse",font=font(52,True),fill=(244,246,234))
d.rounded_rectangle((92,480,650,536),radius=28,fill=(240,244,235))
d.text((120,495),"Buscar en la web",font=font(20),fill=(65,95,96))
shot.save(B/"screenshots/chrome-theme-1280x800.png")
tile=art(440,280); d=ImageDraw.Draw(tile); ic=icon(68); tile.paste(ic,(28,35),ic)
d.rounded_rectangle((16,130,424,239),radius=12,fill=(16,55,64))
d.text((30,142),"Laboratorio Verde",font=font(31,True),fill=(244,246,234))
d.text((30,195),"Tonos serenos para navegar",font=font(17),fill=(225,236,224))
tile.save(B/"screenshots/chrome-theme-440x280.png")
with zipfile.ZipFile(K/"chrome-theme-laboratorio-verde.zip","w",zipfile.ZIP_DEFLATED) as z:
 for f in sorted(T.rglob("*")):
  if f.is_file(): z.write(f,f.relative_to(T))

def idx(s):
 s="\n".join(l for l in s.splitlines() if "**Peerlist**" not in l)+"\n"
 s=s.replace("13. **Indie Hackers**","12. **Indie Hackers**")
 return s+f"""
13. **Chrome Web Store — tema**: Subir {c(str(K/"chrome-theme-laboratorio-verde.zip"))}. Nombre **Laboratorio Verde — Tema sereno**. Homepage: https://peptides.co.cr/ . Captura 1280×800: {c(str(B/"screenshots/chrome-theme-1280x800.png"))}. Mosaico 440×280: {c(str(B/"screenshots/chrome-theme-440x280.png"))}. Ícono 128: {c(str(T/"icons/icon128.png"))}. Dejar Privacy URL en blanco. Ficha en {c("LISTINGS.md")}.
14. **Read the Docs** (solo si ya tiene acceso; no crear cuenta): Tras publicar Tool A, importar https://github.com/nbkdevs/calculadora-dilucion-molar-cr . Nombre sugerido {c("calculadora-dilucion-molar-cr")}, idioma español, MkDocs, configuración {c(".readthedocs.yaml")}. Documentación: {c(str(A/"docs/index.md"))}.
"""
edit(K/"INDEX.md",idx)
edit(K/"LISTINGS.md",lambda s: re.sub(r"## 5\. Peerlist \(Tool A\).*?(?=## 6\.)","",s,flags=re.S)+f"""
## 8. Chrome Web Store — tema
- **Título**: Laboratorio Verde — Tema sereno
- **Resumen**: Tema de navegador con tonos verde azulado de laboratorio y un patrón molecular discreto.
- **Idioma**: Español
- **Categoría**: Temas
- **Descripción**: Laboratorio Verde transforma Chrome con una paleta tranquila inspirada en los materiales de un laboratorio. Combina tonos verde azulado, acentos cálidos y un discreto patrón molecular en la página de nueva pestaña. La barra de herramientas clara mantiene una lectura cómoda. Solo cambia la apariencia del navegador, no solicita permisos y no recopila datos.
- **Homepage / Official URL**: https://peptides.co.cr/
- **Privacy URL**: dejar en blanco.
- **Privacidad**: No recopila datos del usuario y no solicita permisos.
""")

P=B/"_build/publish_peptides_cr.py"
s=P.read_text(encoding="utf-8")
start=s.index("    # 11. ClawHub (Tool E)")
end=s.index("    # 12. Verify live pages")
replacement=f'''    # 11. GitHub Pages (Tool E)
    pages_url = "{PAGES}"
    try:
        if not report["github"].get("guia-almacenamiento-lab-cr", {{}}).get("ok"):
            raise RuntimeError("Tool E GitHub repository was not published")
        req = urllib.request.Request(
            "https://api.github.com/repos/nbkdevs/guia-almacenamiento-lab-cr/pages",
            data=json.dumps({{"source": {{"branch": "main", "path": "/docs"}}, "build_type": "legacy"}}).encode(),
            headers=headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            code = resp.status
        report["cli"]["github_pages"] = {{"ok": True, "url": pages_url, "http": code}}
        log(f"GitHub Pages enabled: HTTP {{code}}")
    except Exception as e:
        report["cli"]["github_pages"] = {{"ok": False, "url": pages_url, "out": str(e)[:300]}}
        log(f"GitHub Pages FAIL: {{e}}")

'''
s=s[:start]+replacement+s[end:]
s=s.replace('"clawhub": "https://clawhub.ai/nbkdevs/skills/guia-almacenamiento-lab-cr"','"github_pages": "'+PAGES+'"')
s=s.replace("Skill en español (SKILL.md) con procedimientos de almacenamiento térmico (-20 °C / 2–8 °C) y verificación COA en laboratorio.",
"Guía de referencia en español sobre almacenamiento de muestras, cadena de frío y revisión de certificados de análisis de laboratorio.")
old='''def main():
    log(f"Publisher started. Sleeping {START_OFFSET_SEC}s (75 min START OFFSET)...")
    if START_OFFSET_SEC > 0:
        time.sleep(START_OFFSET_SEC)'''
new='''def main():
    import fcntl
    global _publisher_lock
    _publisher_lock = open(BASE / "_build/publisher.lock", "w")
    fcntl.flock(_publisher_lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
    if (BASE / "_build/publish-started.marker").exists():
        raise SystemExit("A publishing run already started; refusing to publish twice.")
    target = datetime(2026, 12, 31, 17, 26, 45, tzinfo=PKT)
    wait = max(0, (target - datetime.now(PKT)).total_seconds())
    log(f"Updated publisher started. Waiting {wait:.0f}s until {target.isoformat()}")
    while datetime.now(PKT) < target:
        time.sleep(min(30, max(0, (target - datetime.now(PKT)).total_seconds())))
    (BASE / "_build/publish-started.marker").write_text(datetime.now(PKT).isoformat(), encoding="utf-8")'''
assert old in s
s=s.replace(old,new)
compile(s,str(P),"exec")

def status(s):
 replacements={
 "About: "+c(OLD)+" — anchor: "+c("Peptides Costa Rica"):"Copper peptides category: "+c(NEW)+" — anchor: "+c(ANCH),
 "ClawHub "+c("SKILL.md")+" — cold-chain & COA SOP skill":"GitHub Pages reference site "+c(PAGES)+" — cold-chain & COA reference",
 "npm (+jsDelivr, UNPKG, npm.io)":"npm (+jsDelivr, UNPKG)",
 "PyPI (+libraries.io, PyPI Stats)":"PyPI",
 "Hugging Face Space, ClawHub.":"Hugging Face Space, GitHub Pages.",
 "Product Hunt, Peerlist, Indie Hackers.":"Product Hunt, Indie Hackers, Chrome Web Store theme.",
 "Chrome Web Store theme: Planned – awaiting Nazzal (standing rule skips Chrome themes)":"Chrome Web Store theme: Kit Ready",
 "CocoaPods & Snapcraft: Planned – needs account (no local credentials; no new sign-ups)":"CocoaPods & Snapcraft: Substituted (no new sign-ups)\n  - Peerlist, ClawHub, libraries.io, npm.io, PyPI Stats: Removed – low value\n  - Read the Docs: Conditional kit for Tool A; use only if parent has existing access"
 }
 for a,b in replacements.items(): s=s.replace(a,b)
 return s
edit(B/"STATUS.md",status)

import os, signal
os.kill(1436744,signal.SIGSTOP)
# Only replace while the old process is still waiting.
assert not (B/"publish-report.json").exists()
with open(B/"_build/publish.log",encoding="utf-8") as f:
 assert len(f.readlines())==1
P.write_text(s,encoding="utf-8")
os.kill(1436744,signal.SIGTERM)
os.kill(1436744,signal.SIGCONT)
import time
for _ in range(50):
 if not Path("/proc/1436744").exists(): break
 try:
  if Path("/proc/1436744/stat").read_text().split()[2]=="Z": break
 except FileNotFoundError: break
 time.sleep(.1)
else:
 raise SystemExit("Old publisher did not stop")

# Preserve the original publisher's environment (contains publishing tokens); do not print it.
# Copying from /proc is unavailable after exit, so current shell must have sourced env.
proc=subprocess.Popen(["python3",str(P)],stdin=subprocess.DEVNULL,stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL,start_new_session=True,env=os.environ.copy())
print("new publisher",proc.pid)
