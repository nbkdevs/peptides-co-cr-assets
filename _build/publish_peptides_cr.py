#!/usr/bin/env python3
"""Paced CLI publisher for peptides.co.cr (START OFFSET: 75 minutes after builds pass)."""
import json, os, re, shutil, subprocess, sys, time, urllib.request, urllib.error
from datetime import datetime, timezone, timedelta
from pathlib import Path

BASE = Path("/workspace/softrank/peptides-bulk/peptides.co.cr")
LOG = BASE / "_build/publish.log"
PKT = timezone(timedelta(hours=5))

JAVA_HOME = "/home/box/sdk/jdk-17.0.21+9"
ENV = os.environ.copy()
ENV["JAVA_HOME"] = JAVA_HOME
ENV["PATH"] = (
    f"{JAVA_HOME}/bin:/home/box/.local/bin:/home/box/mm/root/envs/tools/bin:"
    f"/workspace/tools/flutter/bin:/home/box/dart-sdk/bin:/home/box/.pub-cache/bin:"
    f"/home/box/.cargo/bin:{ENV.get('PATH', '')}"
)

def log(msg):
    ts = datetime.now(PKT).strftime("%Y-%m-%d %H:%M:%S PKT")
    line = f"[{ts}] {msg}"
    print(line, flush=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(line + "\n")

def run(cmd, cwd=None, timeout=240, inp=None):
    p = subprocess.run(cmd, cwd=cwd, env=ENV, input=inp, capture_output=True, text=True, timeout=timeout)
    out = (p.stdout or "") + ("\n" + p.stderr if p.stderr else "")
    out = re.sub(r"https://[^@\s]+@", "https://***@", out)
    return p.returncode, out.strip()

def check_url(url):
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
        with urllib.request.urlopen(req, timeout=20) as resp:
            body = resp.read(200000).decode("utf-8", "ignore")
            has_link = "peptides.co.cr" in body
            m = re.search(r'<a[^>]*href="https://peptides\.co\.cr[^"]*"[^>]*>', body, re.I)
            rel = ""
            if m:
                rm = re.search(r'rel="([^"]+)"', m.group(0), re.I)
                rel = rm.group(1) if rm else "dofollow(no rel)"
            return {"http": resp.status, "has_link": has_link, "rel": rel}
    except Exception as e:
        return {"http": 0, "has_link": False, "err": str(e)[:120]}

START_OFFSET_SEC = int(os.environ.get("START_OFFSET_SEC", "4500")) # 75 minutes
GH_INTERVAL_SEC = int(os.environ.get("GH_INTERVAL_SEC", "305"))    # >= 5 minutes

REPOS = [
    {"name": "calculadora-dilucion-molar-cr", "homepage": "https://peptides.co.cr/", "desc": "Calculadora de dilución seriada (C1V1=C2V2) y conversión de molaridad para laboratorio en español (Node.js, Python y Go).", "tag": "v1.0.0"},
    {"name": "planificador-estabilidad-vial-cr", "homepage": "https://peptides.co.cr/", "desc": "Planificador de estabilidad de viales liofilizados y soluciones de laboratorio por temperatura y ciclos térmicos (Web, Firefox y Flutter)."},
    {"name": "analizador-secuencia-masa-cr", "homepage": "https://peptides.co.cr/productos/", "desc": "Analizador fisicoquímico de secuencias de aminoácidos: peso molecular (Da), carga neta a pH 7, pI y GRAVY (Rust, Dart y VS Code)."},
    {"name": "verificador-lote-coa-lab-cr", "homepage": "https://peptides.co.cr/peptide-category/copper-dermatological-peptides/", "desc": "Validador de registros de Certificado de Análisis (COA) de laboratorio: pureza HPLC, tolerancia MS y masa neta (PHP, Ruby, Docker y Edge).", "tag": "v1.0.0"},
    {"name": "guia-almacenamiento-lab-cr", "homepage": "https://peptides.co.cr/", "desc": "Guía de referencia en español sobre almacenamiento de muestras, cadena de frío y revisión de certificados de análisis de laboratorio."},
]

def main():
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
    (BASE / "_build/publish-started.marker").write_text(datetime.now(PKT).isoformat(), encoding="utf-8")
    log("Offset complete. Initializing clean git repos...")

    report = {"started_pkt": datetime.now(PKT).isoformat(), "github": {}, "cli": {}, "verified": {}}

    # 1. Clean build artifacts and init git
    for r in REPOS:
        rdir = BASE / r["name"]
        for d in ["packages/crates/target", "packages/pypi/dist", "packages/pypi/build", "packages/pub/.dart_tool", "app/build", "app/.dart_tool", "app/android/.gradle"]:
            p = rdir / d
            if p.exists():
                shutil.rmtree(p, ignore_errors=True)
        for g in (rdir / "packages/rubygems").glob("*.gem") if (rdir / "packages/rubygems").exists() else []:
            g.unlink(missing_ok=True)
        if not (rdir / ".git").exists():
            run(["git", "init", "-b", "main"], cwd=rdir)
        run(["git", "add", "-A"], cwd=rdir)
        run(["git", "-c", "user.name=NBK Devs", "-c", "user.email=nbkdevs@gmail.com", "commit", "-m", f"Initial release of {r['name']} v1.0.0"], cwd=rdir)

    # 2. Push 5 GitHub repos spaced >= 5 min apart
    tok = os.environ["GITHUB_TOKEN"]
    headers = {"Authorization": f"token {tok}", "Accept": "application/vnd.github+json", "Content-Type": "application/json", "User-Agent": "nbkdevs-publisher"}
    gh_blocked = False
    for idx, r in enumerate(REPOS):
        name = r["name"]
        rdir = BASE / name
        if idx > 0 and not gh_blocked:
            log(f"Waiting {GH_INTERVAL_SEC}s before next GitHub repo ({name})...")
            time.sleep(GH_INTERVAL_SEC)
        if gh_blocked:
            report["github"][name] = {"ok": False, "url": f"https://github.com/nbkdevs/{name}", "out": "Skipped after GitHub rate limit"}
            continue
        try:
            exists = False
            try:
                urllib.request.urlopen(urllib.request.Request(f"https://api.github.com/repos/nbkdevs/{name}", headers=headers))
                exists = True
            except urllib.error.HTTPError:
                pass
            payload = json.dumps({"name": name, "description": r["desc"], "homepage": r["homepage"], "private": False, "has_issues": True}).encode()
            req = urllib.request.Request(
                f"https://api.github.com/repos/nbkdevs/{name}" if exists else "https://api.github.com/user/repos",
                data=payload, headers=headers, method="PATCH" if exists else "POST"
            )
            with urllib.request.urlopen(req) as resp:
                code = resp.status
            run(["git", "remote", "remove", "origin"], cwd=rdir)
            run(["git", "remote", "add", "origin", f"https://github.com/nbkdevs/{name}.git"], cwd=rdir)
            rc, out = run(["git", "push", f"https://nbkdevs:{tok}@github.com/nbkdevs/{name}.git", "main", "-q"], cwd=rdir)
            if rc != 0:
                raise RuntimeError(out[-300:])
            if r.get("tag"):
                run(["git", "tag", "-f", r["tag"]], cwd=rdir)
                run(["git", "push", f"https://nbkdevs:{tok}@github.com/nbkdevs/{name}.git", f"refs/tags/{r['tag']}", "-q"], cwd=rdir)
            report["github"][name] = {"ok": True, "http": code, "url": f"https://github.com/nbkdevs/{name}"}
            log(f"GitHub OK: {name}")
        except Exception as e:
            msg = str(e)
            report["github"][name] = {"ok": False, "url": f"https://github.com/nbkdevs/{name}", "out": msg[:300]}
            log(f"GitHub FAIL {name}: {msg[:200]}")
            if "403" in msg or "rate limit" in msg.lower():
                gh_blocked = True

    # 3. Go module index trigger (pkg.go.dev)
    rc, out = run(["go", "list", "-m", "github.com/nbkdevs/calculadora-dilucion-molar-cr@v1.0.0"], cwd=BASE / "calculadora-dilucion-molar-cr")
    if rc != 0:
        env_go = ENV.copy()
        env_go["GOPROXY"] = "https://proxy.golang.org"
        p = subprocess.run(["go", "list", "-m", "github.com/nbkdevs/calculadora-dilucion-molar-cr@v1.0.0"], cwd=BASE, env=env_go, capture_output=True, text=True, timeout=60)
        rc, out = p.returncode, (p.stdout + p.stderr).strip()
    report["cli"]["go"] = {"ok": rc == 0, "url": "https://pkg.go.dev/github.com/nbkdevs/calculadora-dilucion-molar-cr", "out": out[-300:]}
    log(f"Go proxy trigger: ok={rc==0}")

    # 4. npm (Tool A)
    rc, out = run(["npm", "publish", "--access", "public", f"--//registry.npmjs.org/:_authToken={os.environ['NPM_TOKEN']}"], cwd=BASE / "calculadora-dilucion-molar-cr/packages/npm")
    report["cli"]["npm"] = {"ok": rc == 0, "url": "https://www.npmjs.com/package/calculadora-dilucion-molar-cr", "out": out[-300:]}
    log(f"npm: ok={rc==0}")
    time.sleep(45)

    # 5. PyPI (Tool A)
    pydir = BASE / "calculadora-dilucion-molar-cr/packages/pypi"
    if (pydir / "dist").exists(): shutil.rmtree(pydir / "dist")
    rc_b, out_b = run(["python3", "-m", "build"], cwd=pydir)
    if rc_b == 0:
        files = [str(p) for p in (pydir / "dist").glob("*")]
        rc, out = run(["twine", "upload", "-u", "__token__", "-p", os.environ["PYPI_TOKEN"], "--non-interactive", *files], cwd=pydir)
    else:
        rc, out = rc_b, out_b
    report["cli"]["pypi"] = {"ok": rc == 0, "url": "https://pypi.org/project/calculadora-dilucion-molar-cr/", "out": out[-300:]}
    log(f"PyPI: ok={rc==0}")
    time.sleep(45)

    # 6. crates.io (Tool C)
    rc, out = run(["cargo", "publish", "--token", os.environ["CARGO_REGISTRY_TOKEN"], "--allow-dirty"], cwd=BASE / "analizador-secuencia-masa-cr/packages/crates")
    report["cli"]["crates"] = {"ok": rc == 0, "url": "https://crates.io/crates/analizador_secuencia_masa_cr", "out": out[-300:]}
    log(f"crates.io: ok={rc==0}")
    time.sleep(45)

    # 7. pub.dev (Tool C)
    rc, out = run(["dart", "pub", "publish", "--force"], cwd=BASE / "analizador-secuencia-masa-cr/packages/pub")
    report["cli"]["pub"] = {"ok": rc == 0, "url": "https://pub.dev/packages/analizador_secuencia_masa_cr", "out": out[-300:]}
    log(f"pub.dev: ok={rc==0}")
    time.sleep(45)

    # 8. RubyGems (Tool D)
    gdir = BASE / "verificador-lote-coa-lab-cr/packages/rubygems"
    for old in gdir.glob("*.gem"): old.unlink()
    rc_b, out_b = run(["gem", "build", "verificador_lote_coa_lab_cr.gemspec"], cwd=gdir)
    if rc_b == 0:
        gem_file = str(next(gdir.glob("*.gem")))
        rc, out = run(["gem", "push", gem_file], cwd=gdir, timeout=45, inp="\n")
        Path(gem_file).unlink(missing_ok=True)
    else:
        rc, out = rc_b, out_b
    report["cli"]["rubygems"] = {"ok": rc == 0, "url": "https://rubygems.org/gems/verificador_lote_coa_lab_cr", "out": out[-300:]}
    log(f"RubyGems: ok={rc==0}")
    time.sleep(45)

    # 9. Docker Hub (Tool D via ocipush + README PATCH)
    ddir = BASE / "verificador-lote-coa-lab-cr/packages/docker"
    ENV["DOCKERHUB_USER"] = "iamnazzal"
    oci_cmd = [
        "/workspace/softrank/tools/ocipush/ocipush",
        "-base", "node:22-alpine",
        "-dir", str(ddir),
        "-dest", "iamnazzal/verificador-lote-coa-lab-cr",
        "-tags", "1.0.0,latest",
        "-cmd", "node /app/server.js",
        "-user", "node",
        "-port", "8080/tcp",
        "-env", "NODE_ENV=production;PORT=8080",
        "-health", "wget -q -O /dev/null http://127.0.0.1:8080/api/salud || exit 1",
        "-labels", "org.opencontainers.image.title=verificador-lote-coa-lab-cr;org.opencontainers.image.source=https://github.com/nbkdevs/verificador-lote-coa-lab-cr;org.opencontainers.image.url=https://peptides.co.cr/peptide-category/copper-dermatological-peptides/;org.opencontainers.image.licenses=MIT",
    ]
    rc, out = run(oci_cmd, cwd=BASE, timeout=240)
    readme_http = None
    if rc == 0:
        try:
            readme_txt = (ddir / "README.md").read_text(encoding="utf-8")
            lreq = urllib.request.Request(
                "https://hub.docker.com/v2/users/login/",
                data=json.dumps({"username": "iamnazzal", "password": os.environ["DOCKERHUB_TOKEN"]}).encode(),
                headers={"Content-Type": "application/json"}, method="POST"
            )
            with urllib.request.urlopen(lreq) as resp:
                jwt = json.loads(resp.read().decode())["token"]
            preq = urllib.request.Request(
                "https://hub.docker.com/v2/repositories/iamnazzal/verificador-lote-coa-lab-cr/",
                data=json.dumps({"description": "Validador COA de laboratorio (HPLC y MS) con interfaz web y API JSON en español", "full_description": readme_txt}).encode(),
                headers={"Content-Type": "application/json", "Authorization": f"JWT {jwt}"}, method="PATCH"
            )
            with urllib.request.urlopen(preq) as resp:
                readme_http = resp.status
        except Exception as e:
            readme_http = f"ERR:{e}"
    report["cli"]["docker"] = {"ok": rc == 0, "url": "https://hub.docker.com/r/iamnazzal/verificador-lote-coa-lab-cr", "readme_http": readme_http, "out": out[-300:]}
    log(f"Docker Hub: ok={rc==0} readme={readme_http}")
    time.sleep(45)

    # 10. Hugging Face Space (Tool B)
    try:
        from huggingface_hub import HfApi
        hf_dir = BASE / "planificador-estabilidad-vial-cr/space"
        api = HfApi(token=os.environ["HF_TOKEN"])
        repo_id = "iamnazzal/planificador-estabilidad-vial-cr"
        api.create_repo(repo_id=repo_id, repo_type="space", space_sdk="static", exist_ok=True, private=False)
        api.upload_folder(folder_path=str(hf_dir), repo_id=repo_id, repo_type="space", commit_message="Initial release of planificador-estabilidad-vial-cr")
        report["cli"]["hf"] = {"ok": True, "url": f"https://huggingface.co/spaces/{repo_id}"}
        log("Hugging Face Space: OK")
    except Exception as e:
        report["cli"]["hf"] = {"ok": False, "url": "https://huggingface.co/spaces/iamnazzal/planificador-estabilidad-vial-cr", "out": str(e)[-300:]}
        log(f"Hugging Face Space FAIL: {e}")
    time.sleep(45)

    # 11. GitHub Pages (Tool E)
    pages_url = "https://nbkdevs.github.io/guia-almacenamiento-lab-cr/"
    try:
        if not report["github"].get("guia-almacenamiento-lab-cr", {}).get("ok"):
            raise RuntimeError("Tool E GitHub repository was not published")
        req = urllib.request.Request(
            "https://api.github.com/repos/nbkdevs/guia-almacenamiento-lab-cr/pages",
            data=json.dumps({"source": {"branch": "main", "path": "/docs"}, "build_type": "legacy"}).encode(),
            headers=headers, method="POST"
        )
        with urllib.request.urlopen(req, timeout=30) as resp:
            code = resp.status
        report["cli"]["github_pages"] = {"ok": True, "url": pages_url, "http": code}
        log(f"GitHub Pages enabled: HTTP {code}")
    except Exception as e:
        report["cli"]["github_pages"] = {"ok": False, "url": pages_url, "out": str(e)[:300]}
        log(f"GitHub Pages FAIL: {e}")

    # 12. Verify live pages
    time.sleep(20)
    urls_to_check = {
        "github_a": "https://github.com/nbkdevs/calculadora-dilucion-molar-cr",
        "npm": "https://www.npmjs.com/package/calculadora-dilucion-molar-cr",
        "pypi": "https://pypi.org/project/calculadora-dilucion-molar-cr/",
        "crates": "https://crates.io/crates/analizador_secuencia_masa_cr",
        "pub": "https://pub.dev/packages/analizador_secuencia_masa_cr",
        "rubygems": "https://rubygems.org/gems/verificador_lote_coa_lab_cr",
        "docker": "https://hub.docker.com/r/iamnazzal/verificador-lote-coa-lab-cr",
        "hf": "https://huggingface.co/spaces/iamnazzal/planificador-estabilidad-vial-cr",
        "github_pages": "https://nbkdevs.github.io/guia-almacenamiento-lab-cr/",
    }
    for k, u in urls_to_check.items():
        report["verified"][k] = check_url(u)

    report["finished_pkt"] = datetime.now(PKT).isoformat()
    (BASE / "publish-report.json").write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    log("ALL DONE. Wrote publish-report.json")

if __name__ == "__main__":
    main()
