# Status — peptides.co.cr

- **Site**: https://peptides.co.cr/ (Spanish, Costa Rica)
- **Tracking sheet**: https://docs.google.com/spreadsheets/d/1sbFX5cbo1PEu9Qz3tza3flIhing32hlx8tbFqilNWY8/edit (tab `peptides.co.cr`)
- **Browser kits index**: `/workspace/softrank/peptides-bulk/peptides.co.cr/browser-kits/INDEX.md`
- **CLI Publisher**: Running in background with 75-minute START OFFSET (started ~4:12 PM PKT → publishing starts **5:27 PM PKT**, GitHub repos spaced 5 min apart, all CLI registries + verification complete ~**5:55 PM PKT**).
  - Log: `/workspace/softrank/peptides-bulk/peptides.co.cr/_build/publish.log`
  - Report: `/workspace/softrank/peptides-bulk/peptides.co.cr/publish-report.json`

## Target pages & exact anchors
- Homepage: `https://peptides.co.cr/` — anchor: `péptidos de investigación en Costa Rica`
- Catalog: `https://peptides.co.cr/productos/` — anchor: `catálogo de péptidos en Costa Rica`
- Copper peptides category: `https://peptides.co.cr/peptide-category/copper-dermatological-peptides/` — anchor: `péptidos de cobre para investigación en Costa Rica`
- Privacy (Edge privacy field): `https://peptides.co.cr/politica-de-privacidad/`

## Five tools built & tested
- **Tool A**: `calculadora-dilucion-molar-cr` (Go, npm, PyPI — C1V1=C2V2 serial dilution & molarity converter) → Homepage
- **Tool B**: `planificador-estabilidad-vial-cr` (HF Space, Firefox MV3 ext, Flutter ARM-only signed APK — lab vial stability & freeze-thaw planner) → Homepage
- **Tool C**: `analizador-secuencia-masa-cr` (Rust crate, Dart pub.dev, VS Code VSIX — amino acid sequence MW/pI/charge/GRAVY analyzer) → Catalog
- **Tool D**: `verificador-lote-coa-lab-cr` (PHP Packagist, RubyGem, Docker Hub web/API, Edge MV3 ext, SourceForge zip — COA HPLC/MS batch verifier) → About
- **Tool E**: `guia-almacenamiento-lab-cr` (GitHub Pages reference site `https://nbkdevs.github.io/guia-almacenamiento-lab-cr/` — cold-chain & COA reference) → Homepage

## Platform status summary
- **CLI Scheduled (5:27–5:55 PM PKT)**: GitHub (5 repos), Go Packages, npm (+jsDelivr, UNPKG), PyPI, crates.io (+docs.rs), pub.dev, RubyGems (+RubyDoc.info), Docker Hub, Hugging Face Space, GitHub Pages.
- **Browser Kits Ready** (parent submits, paced): Edge Add-ons, Firefox AMO, Amazon Appstore (11 locales via 1 signed APK), SourceForge, GitLab, Bitbucket, Codeberg, Packagist, VS Code Marketplace, Product Hunt, Indie Hackers, Chrome Web Store theme.
- **Excluded / Blocked**:
  - Google Play & AppBrain: Not in order ($100 tier only)
  - Chrome Web Store theme: Kit Ready
  - NuGet: Substituted (noindex on new packages)
  - CocoaPods & Snapcraft: Substituted (no new sign-ups)
  - Peerlist, ClawHub, libraries.io, npm.io, PyPI Stats: Removed – low value
  - Read the Docs: Conditional kit for Tool A; use only if parent has existing access
  - Open VSX: On Hold (namespace `nbkdevs` unverified)
