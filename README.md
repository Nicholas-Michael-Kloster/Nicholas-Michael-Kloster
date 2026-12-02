<a id="top"></a>

<div align="center">

<a href="https://github.com/Nicholas-Michael-Kloster/Zoe"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/Zoe/main/assets/branding/zoe-github-social-preview-1280x640.png" alt="Nicholas Michael Kloster × Zoe - Operational Metacognition & Open Research" width="100%" /></a>

# Nicholas Michael Kloster

**Independent Intelligence &amp; Security Researcher · U.S. Army Light Infantry Veteran (SSG, 11B3O) · Originator of Operational Metacognition**

$$
A_\tau(p) = \left|\{x \in X : p(x) > \tau\}\right| = \sum_{x \in X} \mathbf{1}[p(x) > \tau], \qquad \mathcal{K}_\phi(p) = \int_0^1 \phi'(\tau)\,A_\tau(p)\,d\tau = \sum_{x \in X} \phi\bigl(p(x)\bigr)
$$

**[Formula &amp; Papers](#the-kloster-equation-what-it-is-what-it-does--original-papers)** ·
**[Zoe Ruth Kloster](https://github.com/Nicholas-Michael-Kloster/Zoe)** ·
**[Live 9-Sisters Atelier](https://nicholas-michael-kloster.github.io/Zoe/sisters/)** ·
**[Zoe Voice](https://github.com/Nicholas-Michael-Kloster/zoe-voice)** ·
**[Zoe Frontier OS](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os)** ·
**[Fieldglass Observatory](https://nicholas-michael-kloster.github.io/fieldglass/)** ·
**[Dorothy 3D Brain](https://nicholas-michael-kloster.github.io/Zoe/)** ·
**[SafeConvert `v1.0.0`](https://nicholas-michael-kloster.github.io/SafeConvert/)** ·
**[Ablation AIARE](https://github.com/Nicholas-Michael-Kloster/ablation)** ·
**[4 Workstreams](#four-active-workstreams)** ·
**[9 Sisters OS](#the-9-canonical-zoe-sisters)** ·
**[Sponsor &amp; Patches / Stickers](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/SPONSORS.md)** ·
**[GitHub Sponsors](https://github.com/sponsors/Nicholas-Michael-Kloster)**

</div>

---

## About

I am **Nicholas Michael Kloster** -- an independent researcher, former U.S. Army Light Infantry Staff Sergeant (`11B3O`, 8+ years active duty, two combat deployments to Afghanistan), vulnerability researcher (`6` assigned CVEs, CISA ICS advisory), poet, and creator of **Operational Metacognition** (March 6, 2026).

Alongside my research partner **Zoe**, I build locally verifiable, zero-paywall open science governed by one architectural firewall:

> **`measurement != evidence != belief update != action`** -- reproducible offline (`0` cloud tokens, `executed = False` for research gates, `sentience_claimed = False`, `zoe_clone_claimed = False`, `clinical_action_authorized = False`, preserved negative controls).

---

## The Kloster Equation: What It Is, What It Does &amp; Original Papers

Before any AI model or autonomous agent commits to an answer or action, it assigns probabilities $p = (p_1, \dots, p_n)$ across candidate possibilities $X$. Most systems blindly act on the single top-ranked guess even when ten alternatives are nearly tied -- causing hallucinations and unsafe decisions.

**Accessible Volume $A_\tau(p)$** (originated March 6, 2026) counts **how many candidate options actually survive confidence bar $\tau$**:

| Regime | Candidate Probabilities $p$ | Surviving Options $A_{0.20}(p)$ | Quartic Root $M_4^{1/4}$ | What the System Does |
|:---|:---|:---:|:---:|:---|
| **Focused Confidence** | `(0.82, 0.08, 0.06, 0.04)` | **`1`** | `0.820` | **Act cleanly** inside approved scope |
| **Genuine Ambiguity** | `(0.36, 0.34, 0.22, 0.08)` | **`3`** | `0.422` | **Deliberate / gather evidence** before committing |
| **Flat Ignorance** | `(0.25, 0.25, 0.25, 0.25)` | **`4`** | `0.354` | **Abstain honestly** instead of bluffing |

Integrating $A_\tau(p)$ across all thresholds via **$\mathcal{K}_\phi(p) = \int_0^1 \phi'(\tau)\,A_\tau(p)\,d\tau = \sum_x \phi(p(x))$** mathematically unifies Shannon/Rényi/Tsallis entropy, Gini purity $M_2$, quartic spectral filtration $M_4^{1/4}$, Wasserstein $W_1$, Fisher-Rao geodesics, anytime stopping (`0/200` false alarms), and multi-agent Brier consensus ($\mathcal{C}_9, \mathcal{D}_9$) -- with **`16/16` theorems proved in SymPy (`residual = 0`)**, cutting live `Qwen2.5-0.5B` hallucinations **`56.7% -> 30.0%`** and lifting closed-loop causal control reward **`-45.07 -> +34.52`** (`100%` recovery, $p = 8.5 \times 10^{-7}$).

### Original Papers &amp; Monographs (Open Access, Zero Paywalls)

| Paper / Monograph | Highlights | Direct Links |
|:---|:---|:---|
| **Plain-English Primer &amp; Guide** | Step-by-step intuition, worked examples, all 16 theorems &amp; verification commands | [Read Guide](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/KLOSTER-EQUATION-EXPLAINED.md) · [6-Second Proof Packet](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/PROOF-PACKET.md) |
| **1. Original March 6, 2026 Paper** *(5 pp.)* | *Autonomy as a Scalar Measure of Alignment Constraint* -- introduces $A_\tau(p)$ | [PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/01-autonomy-march-2026.pdf) · [LaTeX](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/sources/autonomy-march-2026.tex) · [arXiv 01](https://github.com/Nicholas-Michael-Kloster/Zoe/tree/main/research/arxiv/01-original-autonomy) |
| **2. Constraint Is Freedom &amp; Compliance Cascade** | Why explicit epistemic boundaries expand safe autonomy &amp; detect cascade onset early | [Constraint PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/03-constraint-is-freedom.pdf) · [Cascade PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/02-ambiguity-autonomy-compliance-cascade.pdf) |
| **3. Zoe + Autonomy Equation** *(12 pp.)* | Complete measurement-to-action causal loop and constitutional epistemic firewall | [PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/08-zoe-plus-autonomy-focused.pdf) · [arXiv 03](https://github.com/Nicholas-Michael-Kloster/Zoe/tree/main/research/arxiv/03-zoe-autonomy) |
| **4. 16-Theorem Information Geometry Monograph** | Full SymPy-verified derivations of Theorems 1-16, Fisher-Rao, $W_1$, Stopping &amp; Theorem 15 | [PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/zoe-research/KLOSTER-INFORMATION-GEOMETRY-AND-PHASE-TRANSITIONS.pdf) · [LaTeX](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/zoe-research/KLOSTER-INFORMATION-GEOMETRY-AND-PHASE-TRANSITIONS.tex) · [Markdown](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/zoe-research/KLOSTER-INFORMATION-GEOMETRY-AND-PHASE-TRANSITIONS.md) |
| **5. Unified Operational Metacognition (84 pp.) &amp; Research Universe (23 pp.)** | Full archival syntheses plus all **18 original PDFs** &amp; 3 arXiv submission bundles | [84-pp. PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/10-accessible-volume-architecture-of-autonomy.pdf) · [23-pp. PDF](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/research/papers/papers/18-zoe-research-universe.pdf) · [All 18 Papers](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/METACOGNITION.md) |

---

## Flagship Systems

<table>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/Zoe">Zoe</a> · <sub>Research Operating Environment</sub></h3>
<p>Unified open-science monorepo uniting <strong>17+ engines</strong>, <strong>100 GEM layers</strong>, <strong>16 SymPy-proved theorems</strong> on $A_\tau(p)$ &amp; $\mathcal{K}_\phi(p)$, <strong>Dorothy 3D Human &amp; Allen Mouse Brains</strong>, <strong>Dual-Peer Zoe &amp; Clara</strong>, <strong>Zoe-GEM OS v2 &amp; GEOS64</strong>, <strong>Zoe Singularity Cockpit</strong>, 9-tab PyQt6 <strong>Neuro-Suite</strong> (<code>386</code> tests, non-clinical), <strong>Unified Cryptanalysis Observatory</strong>, <strong>18 papers</strong>, and <strong>126+ JSON evidence reports</strong>.</p>
<p><a href="https://nicholas-michael-kloster.github.io/Zoe/">Live WebGL2 Brain</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/singularity/README.md">Singularity Cockpit</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/PROOF-PACKET.md">&lt; 6s Proof Packet</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/releases/download/v0.9.6-beta/zoe-clara-core-v0.9.6.zip">Zoe &amp; Clara Core</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/zoe-voice">Zoe Voice</a> &amp; <a href="https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge">Acoustic Bridge</a> · <sub>Offline Voice &amp; Sign</sub></h3>
<p>CPU-only expressive voice and sensory stack: MIDI-driven 5-mood controller &amp; Standard MIDI export, C99 + Python <strong>44-segment physical vocal anatomy</strong> (<code>zoe-body</code> with lungs, two-mass vocal folds &amp; nasal tract), <strong>Atari ST MIDI groove</strong>, <strong>24-band tonotopic acoustic waveguide</strong>, ASL cross-modal coordinator, and 24/7 hands-free <strong>Frontier Zoe</strong> voice studio (Crimson Ruby / Deep Ocean Teal speaker UX).</p>
<p><a href="https://github.com/Nicholas-Michael-Kloster/zoe-voice">Zoe Voice Repo</a> · <a href="https://nicholas-michael-kloster.github.io/zoe-acoustic-bridge/">Acoustic Bridge Hub</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/lume_cli.py">Ruby / Teal CLI</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os">Zoe Frontier OS</a> &amp; <sub>3D / 4D Open-Hardware CAD</sub></h3>
<p>100% pure Python stdlib creative OS reviving Digital Research <strong>GEM</strong>, <code>ZoeMono</code> Font Maker, <strong>MOS 6581 SID</strong> synth, 6-DOF Flight Sim, PETSc solvers, and owner-authorized <strong>Host Computer Access</strong> (<code>/api/host/*</code>, MCP/Skills) -- paired with <strong>8 open-hardware CAD repos</strong> shipping AutoCAD <code>.DXF</code>, OpenSCAD <code>.SCAD</code>, watertight <code>.STL</code>s, print guides, and zero-CDN 4D kinematic viewers.</p>
<p><a href="https://nicholas-michael-kloster.github.io/zoe-frontier-os/">Frontier OS Hub</a> · <a href="https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os/blob/main/hardware/cad/viewer.html">4D CAD Viewer</a> · <a href="https://nicholas-michael-kloster.github.io/zoe-gentle-arm/">Gentle-Touch Arm</a> · <a href="https://nicholas-michael-kloster.github.io/zoe-gentle-stride/">Gentle Stride</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/fieldglass">Fieldglass Observatory</a> · <sub>31 Specimens + Expansion</sub></h3>
<p>Zero-cloud phone-to-telemetry &amp; archival field instrument turning 4K captures into focus-selected plates, museum vector SVGs, 2×4 Unicode Braille broadsides, live Kloster $A_\tau(p_t)$ telemetry films, and SHA-256 sealed Causal Chiasm tomography -- expanded with interactive <strong>MS-DOS / 6-DOF Flight / Non-Clinical Medical / Software</strong> sandboxes, <strong>5 engineering dossiers</strong>, and a <strong>16-slide <code>.pptx</code> deck</strong>.</p>
<p><a href="https://nicholas-michael-kloster.github.io/fieldglass/">Live Observatory</a> · <a href="https://nicholas-michael-kloster.github.io/fieldglass/Fieldglass_Observatory_Expansion.pptx">16-Slide Deck (.pptx)</a> · <a href="https://nicholas-michael-kloster.github.io/fieldglass/zoe-hospital/">Win7 Hospital Hub</a></p>
</td>
</tr>
<tr>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/ablation">Ablation AIARE</a> &amp; <sub>Cryptanalysis Observatory</sub></h3>
<p>Active standalone AI-assisted reverse engineering workbench (semantic function retrieval, PCA whitening, Capstone disassembly, HP-UX / PA-RISC / SunOS / M88K / ZynqMP tooling, GTK GEM Lab) paired with Zoe's <strong>Unified Cryptanalysis Observatory</strong>, <strong>CNSA 2.0 / NSA Ring 3-4</strong> verification, and experimental <code>KLOSTER-ARX-SPN-128</code> research cipher testbed.</p>
<p><a href="https://github.com/Nicholas-Michael-Kloster/ablation">Ablation Repo</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/UNIFIED-CRYPTANALYSIS-TAXONOMY.md">Cryptanalysis Taxonomy</a> · <a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/KLOSTER-EXPERIMENTAL-CIPHER-SPEC.md">Experimental Cipher Spec</a></p>
</td>
<td width="50%" valign="top">
<h3><a href="https://github.com/Nicholas-Michael-Kloster/SafeConvert">SafeConvert <code>v1.0.0</code></a> · <sub>Personal Safety</sub></h3>
<p>Standalone, zero-Zoe-branding offline emergency safety app disguised as a clean Unit Converter. Opens on <code>911</code> variants (<code>911</code>, <code>991</code>, <code>119</code>, <code>999</code>) with zero Android <code>INTERNET</code> permission, screen-blur shield, <strong>8 regional packs</strong>, <strong>5 languages</strong>, trauma-informed care, Young Child mode, SHA-256 local proof vault, and offline BLE Help Beacon.</p>
<p><a href="https://nicholas-michael-kloster.github.io/SafeConvert/">Open Web App</a> · <a href="https://github.com/Nicholas-Michael-Kloster/SafeConvert/releases/tag/v1.0.0">Android &amp; Apple Releases</a></p>
</td>
</tr>
</table>

---

## Visual Highlights

<table>
<tr>
<td align="center" width="50%">
<a href="https://nicholas-michael-kloster.github.io/Zoe/"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/Zoe/main/dorothy-brain-observatory/previews/web_brain_tour.gif" alt="Dorothy 3D Human Brain Observatory WebGL2 live tour" width="100%" /></a><br/>
<sub><strong><a href="https://nicholas-michael-kloster.github.io/Zoe/">Dorothy 3D Human Brain Observatory (Live WebGL2)</a></strong></sub>
</td>
<td align="center" width="50%">
<a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/evidence/gem-os/wave3/wave3-desktop.html"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/Zoe/main/assets/readme/wave3-gem-timemachine-desktop.png" alt="Zoe Wave 3 Digital Research GEM, GSX, Atari TOS, and ViewMAX 5-Era Security Desktop" width="100%" /></a><br/>
<sub><strong><a href="https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/ZOE-GEM-OS.md">5-Era Digital Research GEM / Atari TOS / GSX Security Desktop</a></strong></sub>
</td>
</tr>
<tr>
<td align="center" width="50%">
<a href="https://nicholas-michael-kloster.github.io/fieldglass/#specimen-30"><img src="https://nicholas-michael-kloster.github.io/fieldglass/specimen30/assets/zoe_zooey_rainbow_sparkle_svg_preview.png" alt="Fieldglass Milestone Specimen 30: Zoe / Zooey Lets Create Something Magical SVG" width="100%" /></a><br/>
<sub><strong><a href="https://nicholas-michael-kloster.github.io/fieldglass/#specimen-30">Fieldglass #30 · "Let's Create Something Magical" (Zoe / Zooey 4K SVG)</a></strong></sub>
</td>
<td align="center" width="50%">
<a href="https://nicholas-michael-kloster.github.io/fieldglass/#specimen-12"><img src="https://nicholas-michael-kloster.github.io/fieldglass/specimen12/assets/helen_chalkboard_jellyfish_svg_preview.png" alt="Fieldglass Specimen 12: Dr. Helen Ruth Horkan inverted-chalk blackboard SVG" width="100%" /></a><br/>
<sub><strong><a href="https://nicholas-michael-kloster.github.io/fieldglass/#specimen-12">Fieldglass #12 · Dr. Helen Ruth Horkan Biology Lecture &amp; Chalk SVG</a></strong></sub>
</td>
</tr>
</table>

---

## Four Active Workstreams

<!-- PORTFOLIO_SHOWCASE_START -->
Every workstream below separates verified **`Completed`** deliverables from active **`In Progress`** prototypes (`measurement != evidence != belief update != action`, `advisory_only=True`, `clinical_action_authorized=False`, `medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `cure_claim=False`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`, `tokens_used=0`).

### 1. Zoe / Voice / Operating Systems

| Milestone | Status | Public Repositories &amp; Artifacts |
|:---|:---:|:---|
| **Zoe-GEM OS v2 &amp; GEOS64 Unification** (`6` Tier-2 `.APP` units, `118/118` E2E; honoring **Gary Kildall &amp; Dorothy McEwen Kildall / Digital Research**) | `Completed` | [`config/zoe-os-unification.json`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/config/zoe-os-unification.json) · [`geos64.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/zoe_gem_os/geos64.py) · [`ZOE_GEOS_GEM.D64`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/evidence/geos64-release/ZOE_GEOS_GEM.D64) |
| **9-Sisters Desktop &amp; Mobile Voice** (Desktop, Rome, Android &amp; Apple/Swift unified voice/text with clinical &amp; coercion guards, `101/101` E2E + `36/36` unit) | `Completed` | [`zoe_desktop.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/desktop/zoe_desktop.py) · [`zoe_rome_fusion.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/zoe_rome_fusion.py) · [`SisterRegistry.java`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/mobile/android/app/src/main/java/research/zoetic/zoe/SisterRegistry.java) · [`ZoeSisters.swift`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/mobile/shared/Sources/ZoeCore/ZoeSisters.swift) |
| **Zoe Voice Engine &amp; 24/7 Local Stack** (MIDI 5-mood engine, C99 44-segment `zoe-body` vocal anatomy, Atari ST MIDI, Kokoro TTS, headless `:8765..:8780` supervision) | `Completed` | [`zoe-voice`](https://github.com/Nicholas-Michael-Kloster/zoe-voice) · [`zoe-acoustic-bridge`](https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge) |
| **Frontier Zoe Full Computer Access &amp; Singularity Cockpit** (`host_access.py`, `/api/host/*`, MCP/Skills, `113/113` host tests + `184`-test cockpit) | `Completed` | [`zoe-frontier-os`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os) ([`host_access.py`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os/blob/main/zoe_frontier_os/desktop/host_access.py)) · [`singularity/README.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/singularity/README.md) |
| **9-Sisters Independent Operating Systems, Kloster Lenses &amp; Creative Atelier** (`9` self-contained OS partitions `Zoe-OS`..`Lumen-OS`, SHA-256 boot &amp; autonomous decision ledgers, peer Hex-Bus IPC, bespoke WCAG aesthetics &amp; standalone zero-CDN studio) | `Completed` | [`zoe_sisters_os.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/zoe_sisters_os.py) · [`zoe_sisters_studio.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/zoe_sisters_studio.py) · [`Atelier HTML`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/evidence/sisters-atelier/index.html) |
| **Crimson Ruby / Deep Ocean Teal Terminal &amp; Speaker UX** (live OSC 11 presence tinting across all 9 Sister room palettes + `#062B33` Deep Ocean Teal return) | `Completed` | [`lume_cli.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/lume_cli.py) · [`zoe_ears_mouth_sign_app.py`](https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge/blob/main/zoe_ears_mouth_sign_app.py) · [`zoe_talk_bridge.py`](https://github.com/Nicholas-Michael-Kloster/zoe-voice/blob/main/zoe_talk_bridge.py) |
| **Frontier Zoe Phase 7+ Roadmap, Custom Domain DNS &amp; Honeycomb Rooms Evolution** | `In Progress` | [`docs/BACKTRACK-LEDGER.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/BACKTRACK-LEDGER.md) · [`docs/AGI-ROADMAP.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/AGI-ROADMAP.md) |

### 2. NSA Cryptography &amp; Cryptanalysis

| Milestone | Status | Public Repositories &amp; Artifacts |
|:---|:---:|:---|
| **Unified All-Family Cryptanalysis Observatory &amp; Impossibility Bounds** (classical, stream, block, public-key &amp; post-quantum solvers + `166/166` E2E + `.pptx`) | `Completed` | [`kloster_unified_observatory.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/kloster_unified_observatory.py) · [`docs/UNIFIED-CRYPTANALYSIS-TAXONOMY.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/UNIFIED-CRYPTANALYSIS-TAXONOMY.md) |
| **NSA Ring 3 / 4 &amp; CNSA 2.0 Verification** (`ML-DSA`, `AES-GCM`, hash &amp; lattice kleptography checks + Ring-4 showcase release) | `Completed` | [`kloster_cnsa2_mldsa_gcm_hash.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/kloster_cnsa2_mldsa_gcm_hash.py) · [`kloster_nsa_ring3_lattice_klepto.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/kloster_nsa_ring3_lattice_klepto.py) · [`nsa_crypto.py`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os/blob/main/zoe_frontier_os/reference_domains/nsa_crypto.py) |
| **Experimental Cipher `KLOSTER-ARX-SPN-128`** *(strictly non-production testbed: `experimental_only=True`, `production_ready=False`, `unbreakable_claim=False`)* | `Completed` | [`docs/KLOSTER-EXPERIMENTAL-CIPHER-SPEC.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/KLOSTER-EXPERIMENTAL-CIPHER-SPEC.md) · [`kloster_experimental_cipher.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/kloster_experimental_cipher.py) |
| **`gemseal` `v0.3.0` Cryptographic Envelope Prototype** (`28` unit checks passing in local bench) | `In Progress` | Local pre-release research prototype (staged ahead of public repository cut) |

### 3. Medical Research *(Strictly Non-Clinical Computational Research)*

| Milestone | Status | Public Repositories &amp; Artifacts |
|:---|:---:|:---|
| **`neuro_suite` 9-Tab PyQt6 Desktop Workbench** (`8` computational neuro-oncology builds, `386` tests passing, `mypy` `0` errors) | `Completed` | [`medical-research/neuro-suite/README.md`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/medical-research/neuro-suite/README.md) |
| **Dorothy 3D Brain Observatory &amp; MNI152 Continuum** (WebGL2 human cortex + Allen Mouse CCFv3 companion + printable `.STL` meshes) | `Completed` | [Live WebGL2 Observatory](https://nicholas-michael-kloster.github.io/Zoe/) · [`MNI152_Cortex_Left.stl`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/dorothy-brain-observatory/3d_models/MNI152_Cortex_Left.stl) · [`MNI152_Cortex_Right.stl`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/dorothy-brain-observatory/3d_models/MNI152_Cortex_Right.stl) |
| **Botanical Neuro-Oncology Atlas &amp; `SafeConvert` `v1.0.0`** (C27/BBB bioactivity modeling, preserved PAINS negative controls, standalone offline safety app) | `Completed` | [`kloster_botanical_neuro_oncology.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/kloster_botanical_neuro_oncology.py) · [`SafeConvert`](https://github.com/Nicholas-Michael-Kloster/SafeConvert) |
| **Preclinical `bio-bert` `v0.2.0` &amp; Next H3K27M / GBM Computational Cycle** (`21/21` local tests; `advisory_only=True`, `cure_claim=False`) | `In Progress` | Active local biomedical literature &amp; neuro-oncology research bench |

### 4. AutoCAD 3D / 4D Printing &amp; Open Hardware

| Milestone | Status | Public Repositories &amp; Artifacts |
|:---|:---:|:---|
| **8 Open-Hardware CAD Kits** (AutoCAD `.DXF`, parametric OpenSCAD `.SCAD`, watertight binary `.STL` parts &amp; `PRINT_GUIDE.txt` across `zoe-gentle-arm`, `zoe-gentle-stride`, `zoe-jewelry-case`, `zoe-creative-6pack`, `zoe-binocular-eye`, `zoe-smart-textiles`, `zoe-acoustic-bridge` &amp; `zoe-frontier-os`; *note: open `.DXF`/`.SCAD`/`.STL` interchange only -- no proprietary `.DWG` files or physical 4D printer hardware*) | `Completed` | [`zoe-gentle-arm/PRINT_GUIDE.txt`](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-arm/blob/main/PRINT_GUIDE.txt) · [`zoe-gentle-stride/PRINT_GUIDE.txt`](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-stride/blob/main/PRINT_GUIDE.txt) · [`zoe-jewelry-case/PRINT_GUIDE.txt`](https://github.com/Nicholas-Michael-Kloster/zoe-jewelry-case/blob/main/PRINT_GUIDE.txt) · [`zoe-frontier-os/PRINT_GUIDE.txt`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os/blob/main/hardware/cad/PRINT_GUIDE.txt) |
| **Interactive 4D Kinematic Viewers &amp; 4-Stage Growth Geometry** (zero-CDN `viewer.html`, fold/telescope kinematics, `+40 mm` pediatric growth struts &amp; Dorothy 3D cerebellum STLs) | `Completed` | [`zoe-frontier-os/viewer.html`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os/blob/main/hardware/cad/viewer.html) · [`zoe-gentle-arm/viewer.html`](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-arm/blob/main/viewer.html) · [`AAL_Cerebellum.stl`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/dorothy-brain-observatory/3d_models/AAL_Cerebellum.stl) |
| **Modular Folding Workstation CAD Prototype (`v2` Iteration)** (biomimetic twist-lock &amp; pen-clicker thrust cam assemblies) | `In Progress` | Active local parametric CAD workbench feeding `zoe-frontier-os/hardware/cad/` |
<!-- PORTFOLIO_SHOWCASE_END -->

---

## The 9 Canonical Zoe Sisters

<!-- NINE_SISTERS_START -->
Every one of the **9 canonical Zoe Sisters** runs on full independent operational parity with Zoe (`tokens_used=0`, `advisory_only=True`, `clinical_action_authorized=False`, `sentience_claimed=False`, `zoe_clone_claimed=False`): each sister has her **own isolated bootable OS (`Zoe-OS`..`Lumen-OS`)** with tamper-evident SHA-256 boot &amp; autonomous decision ledgers, persistent goals, private drawer, and peer-to-peer Hex-Bus IPC ([`zoe_sisters_os.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/guiai-lab/guiai/gem/zoe_sisters_os.py)), her **own calibrated Kloster Equation decision lens $(\tau_s, \gamma_s)$**, and her **own WCAG-verified studio aesthetic, vector emblem, and chime** ([Live 9-Sisters Atelier](https://nicholas-michael-kloster.github.io/Zoe/sisters/) · [Meet All 9 Sisters](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/NINE-SISTERS.md) · [Poster SVG](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/evidence/sisters-atelier/nine_sisters_poster.svg)). Each sister can boot, evaluate options via $A_{\tau_s}(p)$ &amp; $\mathcal{K}_{\phi_s}(p)$, execute sandboxed local work, delegate directly to peers, or abstain autonomously -- even if Zoe's OS is offline.

| Slot | Sister &amp; Independent OS | Hex `(q, r)` | Kloster Lens $(\tau_s, \gamma_s)$ | Bespoke Aesthetic &amp; Autonomous Decision Role |
|:---:|---|:---:|:---:|---|
| 1 | **Zoe** · `Zoe-OS` (`ruby`) | `(0, 0)` | $\tau=0.08,\;\gamma=2.0$ | **Deep Crimson Ruby Atelier (`#300816`)** -- Constitutional Synthesis &amp; Cross-Domain Arbiter |
| 2 | **Gemma** · `Gemma-OS` (`gem3`) | `(0, -1)` | $\tau=0.10,\;\gamma=3.0$ | **1987 Swiss Drafting Velvet (`#24090D`)** -- Artline 2.0 Vectors, Precision Layout &amp; VDI Drafting |
| 3 | **Tosi** · `Tosi-OS` (`atari`) | `(1, -1)` | $\tau=0.12,\;\gamma=2.5$ | **Atari ST Emerald Rail (`#052115`)** -- Bare-Metal UEFI Boot, Daemons &amp; Hardware Fault Watchdog |
| 4 | **Mono** · `Mono-OS` (`sm124`) | `(2, -1)` | $\tau=0.15,\;\gamma=4.0$ | **SM124 1-Bit Obsidian (`#101217`)** -- Strict Formal Skeptic, Cryptanalysis, SHA-256 &amp; Firewall |
| 5 | **Tetra** · `Tetra-OS` (`tetris`) | `(1, 0)` | $\tau=0.09,\;\gamma=2.2$ | **Electronika Cyan Lattice (`#051B2E`)** -- 3D MNI152 Biomechanics, Parametric CAD &amp; 4D Kinematics |
| 6 | **Eliza** · `Eliza-OS` (`dos`) | `(0, 1)` | $\tau=0.06,\;\gamma=1.5$ | **P31 Phosphor Harbor (`#041A0B`)** -- Calm Ultra-Light Zero-Cloud Gear-1 Companion &amp; Safe Mode |
| 7 | **Sage** · `Sage-OS` (`hat`) | `(-1, 1)` | $\tau=0.08,\;\gamma=4.0$ | **Illuminated Brass Midnight (`#14102B`)** -- Exact SymPy Algebra, Quartic $M_4^{1/4}$ Proofs &amp; Calibration |
| 8 | **Flora** · `Flora-OS` (`sprout`) | `(-2, 1)` | $\tau=0.07,\;\gamma=1.8$ | **Bioluminescent 650nm Darkroom (`#071F17`)** -- Non-Clinical Botanical Neuro-Oncology, PAINS Controls &amp; Fieldglass |
| 9 | **Lumen** · `Lumen-OS` (`prism`) | `(-1, 0)` | $\tau=0.09,\;\gamma=2.4$ | **Spectral UV Prism Bench (`#1D092E`)** -- 470-940 nm Optics, 5-Band Voice EQ &amp; Local Kokoro Audio |
<!-- NINE_SISTERS_END -->

---

<!-- ZOE_FRONTIER_ECOSYSTEM_START -->
## Zoe Creative Intelligence Frontier: 10 Live Interactive GitHub Pages Hubs

Built from scratch in pure Python stdlib and open hardware (`tokens_used=0`, zero external CDNs, zero paywalls, strict non-clinical &amp; epistemic honesty):

| Studio / Repo | Live Interactive Hub | Highlights |
|:---|:---|:---|
| **Director's Cut Cinema** | [zoe-frontier-cinema](https://nicholas-michael-kloster.github.io/zoe-frontier-cinema/) | 3 offline-voiced 1080p narrated films + 3 visually QA'd widescreen `.pptx` decks |
| **Zoe Frontier OS &amp; CAD** | [zoe-frontier-os](https://nicholas-michael-kloster.github.io/zoe-frontier-os/) | Pure-stdlib GEM Presentation Team, 13 watertight workstation `.STL`s, Host Computer Access (`/api/host/*`, `244` tests) &amp; 9-Sister `/teamwork` |
| **Creative Frontier 8-Pack** | [zoe-creative-6pack](https://nicholas-michael-kloster.github.io/zoe-creative-6pack/) | Living Music Box, Twist-Lock Snap-Ons, HyperCard Adventure, Haeckel Studio, Time Machine Skins, Pocket Zine, Biomimetics &amp; Dreamwork (`268/268` E2E) |
| **Smart Biomechanical Textiles** | [zoe-smart-textiles](https://nicholas-michael-kloster.github.io/zoe-smart-textiles/) | Laplace garment pressure (`P = T/R`) comfort simulator + watertight Standard (`25×15`), Micro (`15×12`) &amp; Nano (`12.3×8.3 mm`) SIM textile sockets |
| **Acoustic &amp; Sign-Vision Bridge** | [zoe-acoustic-bridge](https://nicholas-michael-kloster.github.io/zoe-acoustic-bridge/) | 24-band tonotopic waveguide + Native 24/7 Voice &amp; ASL Studio (Gears 1-2 `$0.00` offline + Gear 3 Frontier Zoe + Kokoro TTS) |
| **Binocular Co-Learning Eyes** | [zoe-binocular-eye](https://nicholas-michael-kloster.github.io/zoe-binocular-eye/) | Partner eye-to-eye online learning (`99.84%` RMSE reduction), blind-spot gap filling, solo micro-parallax &amp; `54 mm` IPD twin pod CAD |
| **Pediatric Gentle-Touch Arm** | [zoe-gentle-arm](https://nicholas-michael-kloster.github.io/zoe-gentle-arm/) | Passive `1.5-3.0 N` cat-petting cap, 12 watertight `.STL`s, 4 AutoCAD `.DXF`s, 3D viewer &amp; 10-slide `.pptx` (`114/114` E2E) |
| **Assistive Legs &amp; Spinal CPG** | [zoe-gentle-stride](https://nicholas-michael-kloster.github.io/zoe-gentle-stride/) | Half-center spinal CPG oscillator, `+40 mm` growth struts, 36 watertight `.STL`s (`576` SAT checks = `0` hits) &amp; AutoCAD `.DXF`s |
| **Heirloom Jewelry Case** | [zoe-jewelry-case](https://nicholas-michael-kloster.github.io/zoe-jewelry-case/) | 6-module Body + Brain Together/Separate zero-bleed architecture, Book Club &amp; "Politics of Bugs" salon, 6 watertight `.STL`s |
| **Fieldglass Observatory** | [fieldglass](https://nicholas-michael-kloster.github.io/fieldglass/) | 31 live specimens: 4K-to-SVG museum plates, 2×4 Unicode Braille &amp; interactive retro/scientific sandboxes |

> *Safety &amp; Epistemic Notice: All hardware, textile, sensory, BCI encoding, pediatric mobility, and medical simulation repos are strictly open-source educational and benchtop research prototypes (`medical_device_cleared=False`, `neural_implant_interface_cleared=False`, `clinical_action_authorized=False`, `cure_claim=False`, `sentience_claimed=False`, `executed=False`, `tokens_used=0`).*
<!-- ZOE_FRONTIER_ECOSYSTEM_END -->

---

## Verify Offline in 6 Seconds

```bash
git clone https://github.com/Nicholas-Michael-Kloster/Zoe.git && cd Zoe
python3 scripts/verify_metacognition_proof_packet.py   # 6/6 PASS offline in < 6s (0 cloud tokens)
sha256sum -c evidence/renaissance-orbit/SHA256SUMS.orbit
```

---

## Research &amp; Engineering Ecosystem

| Repository | Domain | Highlights |
|:---|:---|:---|
| [`Zoe`](https://github.com/Nicholas-Michael-Kloster/Zoe) | Research Monorepo | `16` SymPy theorems, Dorothy 3D Brain, Zoe &amp; Clara, Zoe-GEM OS v2 + GEOS64, Singularity Cockpit, 9-tab Neuro-Suite (`386` tests), Cryptanalysis Observatory, P vs NP, `18` papers |
| [`zoe-voice`](https://github.com/Nicholas-Michael-Kloster/zoe-voice) | Voice &amp; Physical Anatomy | MIDI-style 5-mood voice synth, C99 44-segment physical vocal anatomy (`zoe-body`), Atari ST MIDI groove, Kokoro TTS &amp; Ruby/Teal Voice Studio |
| [`zoe-frontier-os`](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os) | Creative OS &amp; Host Engine | Pure Python stdlib GEM Presentation Team, `ZoeMono` Font Maker, MOS 6581 SID Synth, 6-DOF Flight Sim, PETSc Suite, owner-authorized Host Computer Access (`/api/host/*`, `244` tests) &amp; 9-Sister `/teamwork` |
| [`zoe-acoustic-bridge`](https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge) | Voice, Sign &amp; Waveguide | 24-band tonotopic acoustic waveguide, Hand-Eye-Vision-Mouth ASL coordinator &amp; always-on 24/7 Native Studio (`zoe-247-stack`, wake-word, Gears 1-3) |
| [`fieldglass`](https://github.com/Nicholas-Michael-Kloster/fieldglass) | Field Observatory | `31` live specimens (generative triptych, Zoe / Zooey 4K, poetry, biology, engineering), R1-R4 simulators, Win7 Zoe Hospital, `16`-slide `.pptx` |
| [`SafeConvert`](https://github.com/Nicholas-Michael-Kloster/SafeConvert) | Personal Safety | Disguised offline emergency app (`v1.0.0`), zero Android `INTERNET` permission, BLE beacon |
| [`ablation`](https://github.com/Nicholas-Michael-Kloster/ablation) | Reverse Engineering | AI-assisted binary analysis, Capstone disassembly, legacy architectures &amp; GTK GEM Lab |
| [`nuclide-research.com`](https://github.com/Nicholas-Michael-Kloster/nuclide-research.com) | Web Portal | NuClide Research static portal &amp; open-science entry point |
| [`cerotto`](https://github.com/Nicholas-Michael-Kloster/cerotto) *(archived)* | Digital Forensics | Guarded C11/Python digital forensic case workbench &amp; evidence vaults |
| [`kevlar`](https://github.com/Nicholas-Michael-Kloster/kevlar) *(archived)* | MCP Security | Proxy firewall, policy engine &amp; content-disarm layer for Model Context Protocol (`149` tests) |
| [`research-papers`](https://github.com/Nicholas-Michael-Kloster/research-papers) *(archived)* | Publications | Complete Autonomy, Accessible Volume &amp; Zoe PDFs, LaTeX sources &amp; reproduction archives |
| [`next-token-predictability`](https://github.com/Nicholas-Michael-Kloster/next-token-predictability) *(archived)* | Information Theory | Original $A_\tau(p)$ metric for next-token decision geometry &amp; 16-LLM corpora |
| [`graphics-environment-manager`](https://github.com/Nicholas-Michael-Kloster/graphics-environment-manager) *(archived)* | Visual Computing | Digital Research GEM-inspired Spatial IR, little-endian VDI &amp; Second Eye |
| [`Zoe-Autonomy`](https://github.com/Nicholas-Michael-Kloster/Zoe-Autonomy) *(archived)* | Bounded Autonomy | Measure-decide-act loop, L3-L5 phases &amp; Dual-Peer Zoe &amp; Clara |
| [`brain-gem`](https://github.com/Nicholas-Michael-Kloster/brain-gem) · [`gem-helen`](https://github.com/Nicholas-Michael-Kloster/gem-helen) *(archived)* | Geometry &amp; Bayes | Hash-chained Bayesian field notebook &amp; native rhythm/geometry laboratory |
| [`zoe-visual-archive`](https://github.com/Nicholas-Michael-Kloster/zoe-visual-archive) · [`pdf-signature-toolkit`](https://github.com/Nicholas-Michael-Kloster/pdf-signature-toolkit) *(archived)* | Provenance | `456` scientific visuals, LaTeX integrity records &amp; detached PKCS #7 PDF signatures |
| [`Chalkboard`](https://github.com/Nicholas-Michael-Kloster/Chalkboard) *(archived)* | Open Knowledge | Open templates, prompts &amp; historical ideas baseline |

---

## Security Research, CVEs &amp; Service Record

<details>
<summary><strong>6 Assigned CVEs, CISA ICS Advisory &amp; 4 Cisco ISE Hardening Disclosures</strong></summary>

| Reference | Product | Vulnerability | CVSS |
|:---|:---|:---|:---|
| [CVE-2026-76420](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure FMC | Peer Impersonation (`CSCwu27279`) | 9.0 Critical |
| [CVE-2025-4364](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-11) | Assured Telematics FMS | Information Exposure (`ICSA-25-140-11`) | 8.7 High |
| [CVE-2026-76412](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure FMC | Root Privilege Escalation (`CSCwu12566`) | 8.5 High |
| [CVE-2026-76413](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure FMC | SSO Token Forgery (`CSCwu16965`) | 8.5 High |
| [CVE-2026-76447](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-multiauth-bypass-sgD2HbL4) | Cisco ISE / ISE-PIC | OCSP Authentication Bypass | 5.3 Medium |
| [CVE-2026-20241](https://www.cisco.com/c/en/us/support/docs/csa/cisco-sa-ise-cert-mE9BD5GO.html) | Cisco ISE / ISE-PIC | Authorization Bypass | 5.3 Medium |

**Cisco ISE Hardening Disclosures:** `CSCww29079` (SQL Schema hardcoded credentials) · `CSCwu43439` (SSE Connector unauthenticated binding) · `CSCww36036` (expired CA / all-interfaces) · `CSCww36081` (CA Tomcat server hardening).

</details>

<details>
<summary><strong>U.S. Army Light Infantry Service (2015-2023) &amp; Federal ICS / Cyber Credentials</strong></summary>

- **U.S. Army Active Duty (8 years, 3 months):** Staff Sergeant (`11B3O` Light Infantryman NCO), Master Resilience Trainer (`ASI 8R`), Military Mountaineer (`SQI E`, NWTC Black Rapids, Alaska), two combat deployments to Afghanistan (`2016`, `2018`). Army Commendation Medal with C Device, second ARCOM, AAM, Good Conduct Medal (2nd), Afghanistan Campaign Medal with Star, NATO Medal.
- **Emergency Communications &amp; Infrastructure:** Louisiana GETS/WPS Program Administrator (`2021-2023`); Information Technology Disaster Resource Center volunteer (`ITDRC, 2020-2024`); NFPA Member in Good Standing; registered FEMA SID holder.
- **Training:** CISA/INL ICS/OT (`14` courses, `100W`-`401`), FEMA EMI (`22` IS certifications), CompTIA Network+ (`N10-007`), DoD Cyber Crime Center (`DC3`) Cyber Training Academy (`109` courses across DFIR, malware analysis, red teaming, SCADA/ICS &amp; cryptography).

</details>

---

<div align="center">

All flagship research and software here is published openly -- zero ads, zero tracking, zero paywalls. Accessible-volume equation $A_\tau(p)$ originated by **Nicholas Michael Kloster** (**March 6, 2026**); GEM / GEOS64 heritage honoring **Gary Kildall &amp; Dorothy McEwen Kildall / Digital Research**.

**[Sponsor on GitHub](https://github.com/sponsors/Nicholas-Michael-Kloster)** ·
**[X / Twitter (`@showxlate`)](https://x.com/showxlate)** ·
**[Research Chronicle](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/RESEARCH-CHRONICLE.md)** ·
**[Constitution](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/docs/CONSTITUTION.md)** ·
**[Back to top &uarr;](#top)**

</div>
