<div align="center">

<a href="https://www.nuclide-research.com/">
  <img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/branding/ablation-brand/repo/ablation-banner-dark.png" width="760" alt="Nuclide Research - ABLATION">
</a>

<h1>Nicholas Michael Kloster</h1>

<p>
  <a href="https://www.nuclide-research.com/"><b>Nuclide Research</b></a> · Kansas City<br/>
  I reverse engineer stripped binaries, build mathematical brakes for local AI, and publish the raw evidence.
</p>

<p>
  <a href="https://www.nuclide-research.com/">Portal</a> ·
  <a href="https://github.com/Nicholas-Michael-Kloster/ablation">ABL∀TION + GEM</a> ·
  <a href="https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate">zoe-metacog-gate</a> ·
  <a href="https://github.com/Nicholas-Michael-Kloster/Zoe">Zoe</a> ·
  <a href="https://github.com/Nicholas-Michael-Kloster/kevlar">Kevlar</a> ·
  <a href="papers/beyond-the-open-loop-scaling-frontier.pdf">Flagship Paper (PDF)</a> ·
  <a href="https://www.nuclide-research.com/evidence">SHA-256 Evidence</a>
</p>

<p>
  <a href="https://x.com/nicholasplus">@nicholasplus</a> ·
  <a href="https://www.instagram.com/nuclideresearch/">@nuclideresearch</a> ·
  <a href="https://www.tiktok.com/@creative.intel">@creative.intel</a> ·
  <a href="https://medium.com/@zellkernel">@zellkernel</a> ·
  <a href="mailto:ablation@nuclide-research.com">ablation@nuclide-research.com</a>
</p>

</div>

# I. [ABL∀TION v3.0 + GEM](https://github.com/Nicholas-Michael-Kloster/ablation) (`GPL-3.0-or-later` · Free & Open Source)

**Carving away binary noise across 37+ ISAs until only provable structure remains.**  
A standalone, Ghidra-free static and symbolic reverse-engineering platform and bicameral AI execution environment: **333 static analyzers**, **19-ISA flow-sensitive taint + Z3 path feasibility**, **`<200 ms` SHA-256 binary context reloads**, and **`0`-cloud-token air-gapped operation** - adopted internally by **Cisco PSIRT** for production vulnerability triage.

![GEM native workbench demo](https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-workbench-demo.gif)

```bash
git clone https://github.com/Nicholas-Michael-Kloster/ablation.git && cd ablation
python3 -m pip install -e .

ablation gui ./target.bin                                  # Left: Investigation Tree | Right: Embedded Agent + Zoe Safety Net
ablation headless ./firmware.elf --sarif results.sarif     # CI/CD triage + CellGemma min-cut + SHA-384 Merkle receipts
ablation search ./target.bin "network length reaches copy" # BGE + SAX semantic candidate sweep
ablation taint ./target.bin                                # Flow-sensitive interprocedural taint before lifting
ablation module create custom_tlv --binary ./target.bin --register  # Live AST-validated custom analyzer (Alt+M)
```

## Five Perspectives on ABL∀TION

### 1. New to Reverse Engineering: X-Raying Sealed Black Boxes Without Detonating Them
Every car brake controller, hospital router, power-grid relay, and phone runs on **compiled binaries**: software melted down into millions of raw machine bytes with all human labels ground off. When a flaw or backdoor hides inside vendor firmware, defenders usually face two bad options: trust the vendor on faith, or run the mystery code live to see what breaks.

**ABL∀TION** is an offline X-ray machine for sealed software. It never executes the suspicious program. Instead, it maps every hallway inside the binary, subtracts ordinary system boilerplate, traces whether outside attacker input can reach a dangerous operation, and seals its mathematical proof inside a tamper-evident cryptographic receipt.

### 2. For Ghidra, IDA Pro, and Binary Ninja Veterans: Taint Before Lift, Zero JVM Bloat
If you reverse engineer stripped firmware daily, you know the tax: waiting on a 16 GB Java VM project import, chasing hundreds of `system()` or `snprintf()` xrefs whose arguments turn out to be hardcoded `.rodata` strings, losing function overlays whenever a vendor ships a silent patch, and hitting a wall when a target is an IBM mainframe, HP-UX SOM binary, AIX `installp` archive, or bare-metal automotive ECU.

- **Parse once, reload in `<200 ms`:** [`BinaryContext`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/binary_context.py) parses ELF, PE, Mach-O, XCOFF, SOM, `a.out`, APK/XAPK, and flat ROMs once via LIEF, Capstone, and vectorized NumPy, caching the call graph by SHA-256 (`~8 s` down to `<200 ms` on a 50 MB stripped ARM64 binary).
- **Kill false positives *before* lifting:** [`SinkPropagator`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_propagator.py) discovers vendor wrapper chains, and [`SinkArgClassifier`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_arg_classifier.py) drops `RODATA_CONST` call sites up front. Flow-sensitive interprocedural [`TaintTracker`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/taint_tracker.py) and Z3 [`PathSolver`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/path_solver.py) narrow the binary to real candidates *before* [`BinaryLifter`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/binary_lifter.py) and Cooper-Harvey-Kennedy [`Structurizer`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/structurizer.py) emit `if/while/for` pseudo-C.
- **Signal-processing patch diffing & Go recovery:** [`GoFuncTable`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/go_pclntab.py) recovers `pclntab` (and `garble` stubs) to lift stripped Go semantic search from **`0.20` to `0.70+`**. [`DTWMatcher`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dtw_matcher.py) scores **`~0.91`** (vs **`~0.65`** 4-gram Jaccard) across patched functions, while $O(n \log n)$ STOMP [`MatrixProfileDiff`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/matrix_profile_diff.py) pinpoints the exact 3-5 inserted instructions.
- **Mainframes, legacy UNIX, FPGAs & 6 ECUs built in:** Dependency-free **IBM z/OS** (NETDATA/XPLINK), **IBM i TIMI** (`SAVF`), **HP-UX SOM / PA-RISC** (`302,965/302,965` Lotus Motif instructions decoded with `0` unknowns), **AIX multi-cycle BWT Eulerian reconstruction**, **6 automotive ECUs** (TriCore, RH850, C166 + CAN execution, TI C28x, M68K, SH-2A), **Xilinx Versal `33.93 MB` CDO streams**, and **Android DEX-to-JNI cross-layer taint**.

### 3. For Systems & Formal-Methods Engineers: Deterministic Math Over Heuristic Hope
- **`CellGemma` Boilerplate Subtraction & Exact CFG Min-Cut ([`cellgemma_re.py`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/zoe_stem/cellgemma_re.py)):** Subtracts 20 baseline `libc`/CRT/RTOS primitives to expose signed security residuals (`+UNAUTH_MMIO_SINK`, `-HMAC_TAG_CHECK`), paired with iterative dominator trees and exact **Edmonds-Karp max-flow / min-cut** to isolate minimal security chokepoints at `0` cloud tokens.
- **Information-Gain Probe Ranking ([`probe_ranker.py`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/probe_ranker.py)):** [`HypothesisEngine`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/hypothesis_engine.py) scores next analyzer runs by $\text{disagreement} \times \text{observability} \times \text{reliability} / \text{cost}$.
- **ISO 26262 TCL3 Qualification ([`standards-ablation.md`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/standards-ablation.md)):** Maps **29/29 MET** requirements across 8 frameworks, enforces an **`85.29%` coverage gate** (`fail_under = 85`) on labeled taint trackers, ships **16 Known-Anomaly catalogs** plus a standalone [**Safety Manual**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/safety-manual.md), and chains **CNSA 2.0 SHA-384 Merkle receipts**.

### 4. For Artists & Designers: Negative Space, Optical Caustics, and Kildall's GEM
*Ablation* is the sculptor's act of removing material until hidden form emerges. Sixteen rotated ellipses in **Mineral Teal (`#2E6E86`)**, **Mid-Cyan (`#53A4C2`)**, and **Archival Bone (`#E9E3D3`)** bend across **Obsidian Ink (`#0E1012`)** into an astroidal optical caustic ([`emblem.py`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/emblem.py)). Honoring Gary Kildall, Lee Jay Lorenzen, and Don Heiskell's 1985 Digital Research GEM, [`gem-lab/`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/GEM.md) compiles structured **Spatial IR** into Cairo, SVG, and signed little-endian **GEM VDI metafiles**, paired with `GEM HELEN` SVD Procrustes landmark alignment verified to **`1e-8` pixels** ([`sacred-geometry`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/experiments/sacred-geometry/README.md)).

### 5. For AI Agents: Armored Bicameral Memory Instead of Unguarded MCP Pipes
Raw `GhidraMCP` and `IDA-MCP` wrappers expose LLMs to binary-borne indirect prompt injection (*arXiv:2605.30677*) and context-compaction amnesia. ABL∀TION + GEM gives agents an append-only **Unified Memory Architecture** (`gem state -> gem begin -> gem emit` rejecting stale concurrent writes) and [`ZoeSafetyNet`](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/zoe_stem/safety_net.py) (`[UNTRUSTED_BINARY_CONTEXT]` fencing, NFKD homoglyph scan, `shell=False`, outbound DLP, and [`Kevlar`](https://github.com/Nicholas-Michael-Kloster/kevlar) CDR).

<table>
  <tr>
    <td width="50%"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/Ablation-In-Action-01.gif" alt="Ablation live analysis workflow"></td>
    <td width="50%"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/Learn-As-You-RE.gif" alt="Cross-target learning as you reverse engineer"></td>
  </tr>
</table>

```mermaid
flowchart LR
    A(["Binary / Flat ROM / APK / SAVF"]) --> B["BinaryContext\nParse Once · SHA-256 Cache (<200 ms)"]
    B --> C["SAXIndex + SemanticSearcher\nMicrosecond Opcode Filter + BGE Embeddings"]
    B --> D["CellGemma Residual + Min-Cut\nSubtract libc/RTOS · Edmonds-Karp Chokepoints"]
    C --> E["SinkPropagator + SinkArgClassifier\nEliminate RODATA_CONST False Positives"]
    D --> E
    E --> F["19-ISA TaintTracker\nFlow-Sensitive Interprocedural Slice"]
    F --> G["Z3 PathSolver\nBranch Feasibility Proof"]
    G --> H["BinaryLifter + Structurizer\nAnnotated if/while/for Pseudo-C"]
    H --> I(["GEM Lab / SARIF 2.1.0\nZoeSafetyNet + SHA-384 Merkle Receipt"])
```

### ABL∀TION vs. Every Major Reverse-Engineering System

| Dimension | **ABL∀TION v3.0 + GEM** | **Ghidra 11.3** (+ `GhidraMCP`) | **IDA Pro 9** (`idalib` + Hex-Rays) | **Binary Ninja 6.0** (+ Sidekick) | **radare2 / Rizin** (+ Cutter) | **angr** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **License & Cost** | **Free (`GPL-3.0-or-later`), `$0`** | Free (`Apache-2.0`), `$0` | Proprietary (`~EUR 1.1k-8.6k/yr`) | Proprietary (`$1,799-$5,499` + `$1,259` Headless) | Free (`LGPL`/`GPL`), `$0` | Free (`BSD`), `$0` |
| **Runtime Footprint** | **Pure Python + LIEF/Capstone (no JVM)** | OpenJDK 21+, 16-32 GB RAM rec. | Native C++/Qt + license server | Native C++/Qt + cloud AI credits | Native C CLI + `r2ghidra` plugin | Python + VEX IR + heavy Z3 state |
| **Pipeline Order** | **Filter -> Taint -> Z3 -> Lift only hits** | Lift & decompile first, script taint manually | Decompile to microcode; external taint plugins | Lift all functions to LLIL/MLIL/HLIL | Disassemble first; decompile via Ghidra plugin | Whole-path symbolic execution (path explosion) |
| **Binary Prompt-Injection Armor** | **Built-in `ZoeSafetyNet` + `Kevlar` CDR + DLP** | None in `GhidraMCP` (*arXiv:2605.30677*) | None in community `IDA-MCP` bridges | Cloud prompt transport; no binary CDR fence | None in `r2mcp` wrappers | N/A (library only) |
| **Mainframe, UNIX, FPGA & ECU** | **z/OS, IBM i TIMI, HP-UX SOM, AIX BWT, 6 ECUs, Versal CDO** | Broad SLEIGH list; needs Jadx for Android DEX | Paid per-arch decompilers | Ultimate tier (`$3,499+`) for Firmware Ninja | 60+ disasm arches; no native decompiler | Limited to VEX/P-code lifters |
| **Safety Qualification** | **ISO 26262 TCL3 (`85.29%` cov gate) + 16 Anomaly docs** | None | None | None | None | None |

### Production Proof: Adopted by Cisco PSIRT + CISA ICS Disclosures (`6` CVEs + `4` Hardening Credits)

Following coordinated disclosure, **Cisco PSIRT** adopted ABL∀TION for internal vulnerability triage (including Cisco ASA LINA via CERT/CC VINCE):

| Advisory / CVE | Target System | Vulnerability | Severity |
| :--- | :--- | :--- | :--- |
| [**CVE-2026-76420**](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure Firewall Management Center (FMC) | Peer Impersonation & Improper Authorization | **9.0 Critical** |
| [**CVE-2025-4364**](https://www.cisa.gov/news-events/ics-advisories/icsa-25-140-11) (`ICSA-25-140-11`) | Assured Telematics / Critical Infrastructure | Unauthenticated Remote Access (CISA ICS Advisory) | **8.7 High** |
| [**CVE-2026-76412**](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure Firewall Management Center (FMC) | Multistage Privilege Escalation to `root` | **8.5 High** |
| [**CVE-2026-76413**](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Cisco Secure Firewall Management Center (FMC) | Single Sign-On Token Forgery | **8.5 High** |
| [**CVE-2026-76447**](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-multiauth-bypass-sgD2HbL4) | Cisco Identity Services Engine (ISE) | OCSP Responder Authentication Bypass | **5.3 Medium** |
| [**CVE-2026-20241**](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-cert-mE9BD5GO) | Cisco ISE & ISE-PIC | Authorization Bypass (+ `CSCww29079`, `CSCwu43439`, `CSCww36036`, `CSCww36081`) | **5.3 Medium** |

<details>
<summary><b>Browse All 10 ABL∀TION Capability Domains (402 Audited Capabilities &amp; Source Links)</b></summary>

<br/>

<details>
<summary>ABL∀TION's Default GEM</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**a11y Optimization**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/accessibility.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/app.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/gtk_app.py) | Auto-detects OS accessibility preferences and persists WCAG AA/AAA palettes, text scaling, line spacing, focus ring, and reduced motion |
| [**Operational Metacognition**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/accessible-volume.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/accessible_volume.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/cli.py) | Measures and records next-token forecast breadth with a local model |
| [**Agent Bridge**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/environment.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/metrix/desktop.py) | Embeds your AI Agent into the GEM |
| [**Debug Diagnostics**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/app.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/gtk_app.py) | Shows dependency and terminal diagnostics before requesting troubleshooting permission |
| [**Evidence Integrity**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/events.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/cli.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/app.py) | Tracks reviews and validates evidence targets |
| [**GEM Verification**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/GEM.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/model.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/geometry.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/runner.py) | Verifies and replays spatial investigation evidence |
| [**Lab Navigation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/events.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/map_view.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/metrix/cli.py) | Searches and visualizes discoveries while restoring sessions, agents, and preferences |
| [**OS Optimization**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/app.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/gtk_app.py) | Recognizes the operating system in use and adapts GEM to that environment |
| [**OS Support**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/README.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/gem/launcher.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/packaging/forall.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/gem-lab/packaging/install_linux.sh) | Supports Linux, Windows, macOS, adaptive presentation, and safe installation |

</details>

<details>
<summary>Decompilers, Disassemblers & Analyzers</summary>

**Native CPUs**

| ISA | Variants |
|---|---|
| [**Alpha AXP**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/taint-tracker-alpha.md) | Alpha 21064 · 21164 · 21264 · ECOFF · ELF |
| [**ARC**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/binary-lifter.md) | ARC EM · ARC HS |
| [**ARM**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/binary-lifter.md) | ARM-32 · ARM-64 · Thumb |
| [**Intel MCS**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/isa-8051.md) | 8051 / MCS-51 · CC254x |
| [**LoongArch**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/loongarch.md) | LoongArch64 · [KASAN/KCOV V2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/loongarch64-v2.md) |
| [**MIPS**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/mips.md) | MIPS-32 · [nanoMIPS](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/nanomips.md) · MIPS-64 |
| [**PowerPC**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ppc32-taint-tracker.md) | PPC-32 · PPC-64 · [VLE](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ecu-vle-decoder.md) · [PPC476 Book E](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ppc476-lifter.md) · [XCOFF32 / AIX](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/xcoff32-decompiler.md) |
| [**PA-RISC**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/hpux-som.md) | PA-RISC 1.0 · 1.1 · HP-UX SOM · DLT/PLT · Unwind |
| [**RISC-V**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/risc-v.md) | RV32 · RV64 · [HiSilicon ext](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/hisi-rv32-ext.md) |
| [**S/390**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/s390.md) | Big-endian S/390 · z/Arch subset · LE/C++ PPA · XPLINK · BFP · Pseudo-C |
| [**x86**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/x86.md) | x86-32 · x86-64 |
| [**Xilinx**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/microblaze-decoder.md) | MicroBlaze · [Versal PDI/CDO](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/versal-pdi.md) · [ZynqMP BOOT.BIN](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/zynqmp-boot-image.md) |

**Automotive ECUs**

| ISA | Variants |
|---|---|
| [**Infineon**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/tricore-taint-tracker.md) | TriCore TC1.6x |
| [**Infineon C166**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/c166-c167-decoding.md) | C166 · C167 |
| [**Motorola**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ecu-m68k-decoder.md) | M68K / CPU32 · [MC88100](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/m88k-decoder.md) |
| [**Renesas SH**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/binary-lifter-sh2a.md) | SH-2A |
| [**TI DSP**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ecu-c28x-decoder.md) | TMS320C28x |
| [**V850/RH850**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/v850-rh850.md) | V850-32 · RH850 |

**VMs & Runtimes**

| ISA | Variants |
|---|---|
| [**ARK**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/harmonyos.md) | ArkTS |
| [**BEAM**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/beam.md) | Erlang BEAM bytecode |
| [**DEX**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/android-cross-layer.md) | Dalvik · ART · Java-like pseudocode · JNI |
| [**Java**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/java-class-jar-parsing.md) | .class · JAR |
| [**MicroPython**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/micropython.md) | .mpy v6 |
| [**Python**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/python-pyc-scanning.md) | .pyc (3.8-3.12) |

</details>

<details>
<summary>Core Engine</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**ABI Models**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/isa-models.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/insn_x86.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/isa_x86.py) | Normalizes x86 instructions and models register aliases, calling conventions |
| [**Analysis Caching**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/on-demand-analysis.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/binary_context.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/xref_graph.py) | Reuses analysis results and session state across runs |
| [**Architecture DSL**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/encoding-dag.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/encoding_dag.py) | Describes ISA encodings and semantics as reusable graphs |
| [**Argument Tracking**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/call-argument-annotation.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/reg_annotator.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/arm32_reg_annotator.py) | Tracks registers and sink arguments across calls |
| [**ARM Disassembly**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/streaming-and-windowed-disassembly.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/disasm_engine.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/window_analyzer.py) | Provides targeted disassembly and dataflow analysis |
| [**ARM64 Slicing**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/arm64-symbolic-slicing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/sse_slicer.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/arm64_global_tracker.py) | Traces ARM64 store addresses backward |
| [**Binary Parsing**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/binary-format-and-platform-identification.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/binary_parser.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/elf_parser.py) | Parses ELF, PE, and Mach-O metadata and inspects ELF hardening |
| [**Cryptographic Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/cryptographic-analysis.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/crypto_audit.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/xor_solver.py) | Detects cipher implementations, recovers XOR and affine keys |
| [**Data-Flow Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/control-flow-graph-construction.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dataflow_engine.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/structurizer.py) | Builds control-flow graphs, propagates dataflow facts |
| [**Entropy Mapping**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/entropy-mapper.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/entropy_mapper.py) | Locates compressed and encrypted regions using entropy |
| [**Expression Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/expr-lifter.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/expr_lifter.py) | Converts instructions into typed expressions and merges computations |
| [**Function Discovery**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/stripped-function-discovery.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/arm32_function_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/static_elf32_func_start_scanner.py) | Recovers function entries from stripped binaries and ROMs |
| [**Function Emulation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/dynamic-sandbox.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dynamic_sandbox.py) | Emulates ARM64 and x86-64 leaf functions |
| [**Function Prioritization**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/single-function-profiling.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/func_profiler.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/func_reachability.py) | Profiles calls and filters findings in functions |
| [**Intermediate Representation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/binary-lifting.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/binary_lifter.py) | Lifts machine code into shared intermediate representations |
| [**Knowledge Graph**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/knowledge-graph.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/knowledge_graph.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/sweeps/build_ablation_graph.py) | Combines knowledge graphs with agent-driven retrieval |
| [**SSA Modeling**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ssa.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ssa.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ir.py) | Models register definitions using static single assignment |
| [**Symbol Recovery**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/debug-metadata-recovery.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/i386_absolute_xref_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dwarf_loongarch64.py) | Recovers ELF function addresses and names from unwind metadata, DWARF |

</details>

<details>
<summary>ReAct (Reasoning + Acting)</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**AI-Guided Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/llm-analyst-loop.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/llm_analyst/agent_loop.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/llm_analyst/rag_retriever.py) | Pre-fetches function context for LLM analysis |
| [**Approximate Matching**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/sax-approximate-indexing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sax_index.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/subsequence_searcher.py) | Indexes opcode sequences for approximate matching |
| [**Cross-Target Learning**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/flywheel.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/pattern_library.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/finding_registry.py) | Reuses findings and vendor sink patterns |
| [**Evidence Validation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/evidence-scoring-and-probe-ranking.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/probe_ranker.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/probe_adapters.py) | Ranks probes by expected information gain and executes approved adapters |
| [**Function Identification**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/function-identity-database.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/corpus_builder.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/func_id_db.py) | Names known functions and preserves analyst names |
| [**Hypothesis Tracking**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/hypothesis-engine-2.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/hypothesis_engine.py) | Ranks and preserves vulnerability hypotheses |
| [**Pattern Mining**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/corpus-mining-cve-patterns.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/sweeps/corpus_miner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/cve_byte_patterns.py) | Mines CWE patterns and scans binaries |
| [**Semantic Search**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/semantic-code-search.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/semantic_search.py) | Ranks functions using natural-language embeddings |

</details>

<details>
<summary>Security Research</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Attack-Surface Detection**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/network-sink-finder.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/network_sink_finder.py) | Prioritizes network-reachable propagated-argument sinks |
| [**Bounds Checking**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/length-underflow.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/length_underflow.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/chunk_walker_validator.py) | Detects underflows and validates chunk bounds |
| [**Call Classification**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/sink-arg-classifier.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_arg_classifier.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_arg_classifier_arm32.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_arg_classifier_loongarch64.py) | Classifies sink arguments and filters constant-format calls |
| [**Call Wrappers**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/transitive-sink-wrapper-discovery.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_propagator.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sanitizer_detector.py) | Discovers sink wrappers and profiles sanitization coverage |
| [**Compiler Hardening**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/compiler-defects.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/loongarch64_max_not_min_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/compiler_security_gate.py) | Detects miscompilations and inconsistent binary hardening |
| [**Driver Vulnerabilities**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/kernel-drivers.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/kernel_driver_analyzer.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/byovd_detector.py) | Ranks BYOVD primitives and identifies unsafe IOCTL handlers |
| [**Engine Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/engine-pattern-library.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/engine_pattern_library.py) | Identifies game engines and RCE surfaces |
| [**Exploit Scoring**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/shellcode-templates.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/shellcode_utils.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/bare_adapter.py) | Builds shellcode and computes cyclic offsets |
| [**Extension Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/browser-extension-auditing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/browser_extension_auditor.py) | Detects insecure externally connectable browser extensions |
| [**Format-String Vulnerabilities**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/format-string-scanner.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/format_string_scanner.py) | Finds non-constant format arguments with provenance |
| [**Fortinet Surfaces**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/apache-module-analysis.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/apache_module_analyzer.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/cmdb_surface_mapper.py) | Reconstructs Apache handlers and Fortinet execution sinks |
| [**Function Checks**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/scanf-family-overflow-candidates.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sscanf_sink_classifier.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/deprecated_func_scanner.py) | Classifies risky calls and deprecated functions |
| [**Heap Vulnerabilities**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/heap-vulnerability-scanner.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/heap_vuln_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/heap_uaf_scanner.py) | Detects allocation overflows, use-after-free, double-free |
| [**Injection Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/sql-injection-scanner.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sql_sink_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/lua_injection_analyzer.py) | Classifies SQL and Lua injection provenance |
| [**KASAN Validation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/workflows/kasan-oracle.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/loongarch_decoder_v2.py) | Verifies KASAN candidates in stripped binaries |
| [**Path Validation**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/finding-validation.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/path_solver.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/finding_registry.py) | Checks path feasibility and stores reviewed findings |
| [**Source Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/source-code-auditing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/source_audit_compressor.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/source_taint_tracker.py) | Profiles sources and traces dangerous sinks |
| [**Taint Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/taint-analysis.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/taint_tracker.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/taint_tracker_arm64.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/cross_layer_taint.py) | Traces attacker-controlled data across architectures |
| [**Unauthenticated Exposure**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/preauth-exposure.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/preauth_route_auditor.py) | Maps unauthenticated routes and reachable sinks |
| [**Vulnerability Sweeps**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/multi-phase-vulnerability-sweeps.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/sweeps/base_sweep.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/sweeps/fortinet_sweep.py) | Runs resumable pre-filtering, sink classification, and taint analysis |

</details>

<details>
<summary>Firmware Analysis</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Architecture Detection**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ecu-architecture-detector.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_arch_detector.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_rom_layout_analyzer.py) | Identifies ROM architectures and classifies regions |
| [**bFLT Loader**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/bflt.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/parsers/bflt.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/bflt_arm32.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/bflt_context.py) | Loads bFLT executables and applies ARM32 relocations |
| [**C166 Toolkit**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/c166-cfg.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/c166_cfg.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/c166_execution.py) | Analyzes C166 control flow and CAN updates |
| [**CAEN Containers**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/caen-ascii-hex.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/parsers/caen_hex.py) | Decodes CAEN firmware and verifies additive checksums |
| [**ECU Calibration**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/calibration-parsers.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_xdf_parser.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_a2l_parser.py) | Parses ECU calibration and scaling metadata |
| [**ECU Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ecu-security-access-scanner.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_security_access_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/taint_tracker_tricore.py) | Detects predictable seeds and traces diagnostic writes |
| [**Embedded Decoding**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/c166-c167-decoding.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_c166_decoder.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ecu_c28x_decoder.py) | Decodes C166 and C28x instructions |
| [**Firmware Steganography**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/proto-fsm.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/lsb_stego_extractor.py) | Extracts cryptographic material from firmware images |
| [**Firmware Triage**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/firmware-signature-and-secret-triage.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/firmware_analyzer.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/firmware_container.py) | Scans firmware and extracts vendor partitions |
| [**Fortinet**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/firmware-extraction.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/fortios_firmware_extractor.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/firmware_container_key_extractor.py) | Recovers FortiOS keys and firmware containers |
| [**HP-UX SOM**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/hpux-som.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/hpux/som.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/hpux/pa_risc.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/hpux/cli.py) | Recovers SOM dynamic linkage, unwind ranges, and PA-RISC calls |
| [**JFFS2 Recovery**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/jffs2.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/parsers/jffs2.py) | Reconstructs little-endian JFFS2 files with CRC and extent validation |
| [**Juniper**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/junos.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/junos_package.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/junos_signature.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/junos_function_diff.py)&nbsp;[4](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/gencfg.py)&nbsp;[5](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/mips_ownership.py)&nbsp;[6](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/gencfg_provenance.py)&nbsp;[7](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/mips_message_provenance.py) | Verifies Junos packages and analyzes MIPS functions |
| [**Legacy Formats**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/m88k-decoder.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/coff_m88k_parser.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/elf_m88k_parser.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/guardian_pak_extractor.py) | Parses M88K COFF, DG/UX ELF, and Guardian PAK archives |
| [**Texas Instruments**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/texas-instruments-firmware.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ti_coff_loader.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ti_nnc_scanner.py) | Parses TI COFF2 symbols and embedded models |
| [**TIMI Saves**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ibm-timi.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_timi/savf.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_timi/catalogue.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_timi/program.py)&nbsp;[4](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_timi/cli.py) | Verifies QSYS SAVF records and extracts objects |
| [**WDB Reader**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/xilinx-wdb.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/xilinx_wdb.py) | Streams Xilinx waveform events with bounded memory |

</details>

<details>
<summary>Platform & Runtime Analysis</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Android Cross-Layer**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/android-cross-layer.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/android_package.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dex_decompiler.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/elf_disassembler.py)&nbsp;[4](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/apk_jni_mapper.py)&nbsp;[5](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/cross_layer_taint.py) | Analyzes Android packages, JNI bindings, and native sinks |
| [**C++ Calls**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/cpp-vtable-reconstructor.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/cpp_vtable_reconstructor.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/vtable_resolver.py) | Reconstructs C++ hierarchies and virtual call graphs |
| [**Erlang/MicroPython**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/beam.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/beam_context.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/mpy_lifter.py) | Lifts BEAM bytecode and flags dynamic operations |
| [**Go Binaries**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/workflows/go-binaries.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/go_pclntab.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/go_binary_re.py) | Recovers Go names, handlers, and message framing |
| [**HarmonyOS Apps**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/harmonyos.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/abc_parser.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/abc_disasm.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/abc_decompiler.py) | Reconstructs ArkTS pseudocode and embedded endpoints |
| [**IBM AIX**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/aix-xcoff32-64-analysis.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/xcoff_parser.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/bff_extractor.py) | Parses XCOFF sections and BFF archives |
| [**IBM z/OS**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ibm-zos.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/netdata.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/loadmodule.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/relocation.py)&nbsp;[4](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/callgraph.py)&nbsp;[5](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/decompiler.py)&nbsp;[6](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/sid.py)&nbsp;[7](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/ibm_zos/compare.py) | Decode z/OS binaries and compare builds |
| [**Java/Spring**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/java-class-jar-parsing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/java_re.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/java_decompiler.py) | Parses Java artifacts and detects deserialization gadgets |
| [**LoongArch/nanoMIPS**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/loongarch64-2.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/loongarch_decoder.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/nanomips_decoder.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/sink_arg_classifier_loongarch64.py) | Decodes and analyzes LoongArch and nanoMIPS |
| [**PowerPC Calls**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ppc32-got2-resolver.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/ppc32_got2_resolver.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ppc32_plt_tracer.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/ppc64_vmx_density.py) | Resolves PowerPC indirect calls and trampolines |
| [**Runtime Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/python-pyc-scanning.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/pyc_bytecode_scanner.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/perl_taint_scanner.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/electron_security_scanner.py) | Audits Python, Perl, and Electron code |
| [**VPI Bridge**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/mixed-hdl-vpi-bridge.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/mixed-hdl-vpi-bridge.md)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-anomalies/mixed-hdl-vpi-bridge.md) | Links VHDL and Verilog simulators |
| [**Windows Binaries**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/windows-pe.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/sweeps/pe_sweep.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/cfg_bypass_detector.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/seh_chain_analyzer.py)&nbsp;[4](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/com_attack_surface_mapper.py)&nbsp;[5](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/etw_provider_extractor.py)&nbsp;[6](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/rpc_server_analyzer.py) | Detects Windows CFG bypasses and COM hijacks |

</details>

<details>
<summary>Protocol Analysis</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Agent Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/inference-endpoint-enumeration.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/llm_enum.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/mcp_tool_taint_scanner.py) | Audits AI endpoints and trust chains |
| [**API Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/unknown-http-api-mapping.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/api_re.py) | Discovers APIs and tests transport weaknesses |
| [**CAN Decoding**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/calibration-parsers.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/can_dbc_parser.py) | Maps CAN frames using DBC metadata |
| [**Nginx Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/nginx-fingerprinting-and-exposure.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/nginx_enum.py) | Fingerprints Nginx and probes exposed endpoints |
| [**SPECS Verifier**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/specs-protocol.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/specs_protocol.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/tests/test_specs_protocol.py) | Verifies all 256 SPECS read counts |
| [**State Machines**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/proto-fsm.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/proto_fsm.py) | Reconstructs ARM64 protocol state machines |
| [**TLS Analysis**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/tls-certificate-and-protocol-probing.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/tls_analyzer.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/tls_enum.py) | Audits TLS certificates and downgrade paths |

</details>

<details>
<summary>Live Ecosystems</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Cisco Assessment**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/ios-ios-xe-appliance-enumeration.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/ios_enum.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/nxos_enum.py) | Audits Cisco configurations and trust paths |
| [**Industrial Protocols**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/local-network-inventory.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/network_analyze.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/net_sniffer.py) | Discovers protocols, credentials, and lateral movement |
| [**Kubernetes Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/docker-inventory-and-posture.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/docker_enum.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/k8s_enum.py) | Assesses container privilege and metadata risks |
| [**Malware Forensics**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/windows-artifact-discovery.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/forensics_enum.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/physmem_elf_vfs.py) | Collects forensic artifacts and recovers memory binaries |
| [**Privilege Assessment**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/host-platform-inventory.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/process_enum.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/privesc_enum.py) | Inventories hosts and privilege-escalation misconfigurations |
| [**VoIP Security**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/sip-service-and-extension-discovery.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/sip_enum.py) | Enumerates VoIP services and security weaknesses |

</details>

<details>
<summary>DocIN (Documentation + Integrity)</summary>

| Capability | Code | Description |
|:---|:---|:---|
| [**Finding Export**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/yara-json-sarif-export.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/yara_generator.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/export/json_export.py)&nbsp;[3](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/export/sarif.py) | Exports findings as YARA, SARIF, and JSON |
| [**FORGE Gate**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/forge.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/forge.py) | Blocks commits with high-risk audit findings |
| [**Patch Tracking**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/workflows/cross-version.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/version_delta.py) | Matches functions and reports patch changes |
| [**Sequence Matching**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/dtw-matrix-profile-similarity.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/dtw_matcher.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/analyzers/matrix_profile_diff.py) | Matches functions and localizes patched windows |
| [**Structural Matching**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/structural.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/structural_sim.py) | Matches functions using control-flow topology |
| [**Supply Chain**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/dependency-and-supply-chain-tooling.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/sbom_extractor.py)&nbsp;[2](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/modules/third_party_library_identifier.py) | Extracts library provenance into SBOM records |
| [**Threat Classification**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/reference-modules/attandck-labeling.md) | [1](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/ablation/core/attck_tagger.py) | Labels findings with MITRE ATT&CK IDs |

</details>

<details>
<summary>Rubric Library</summary>

| Capability | Description |
|:---|:---|
| [**Index**](https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/docs/prompts/analysis-rubric.md) | Applies versioned LLM behavior specifications to analysis tasks |

</details>

</details>

# II. [Operational Metacognition & `zoe-metacog-gate`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate) (`GPL-3.0` · Zero Dependencies)

**Closed-loop epistemic brakes for local and frontier language models.**  
Originated March 6, 2026 and formalized in the December 2026 Trilogy ([**Paper #19 PDF**](papers/beyond-the-open-loop-scaling-frontier.pdf), [**Paper #20 PDF**](https://github.com/Nicholas-Michael-Kloster/research-papers/blob/main/papers/20-kloster-spectral-filtration-shannon.pdf), [**Paper #21 PDF**](https://github.com/Nicholas-Michael-Kloster/research-papers/blob/main/papers/21-closed-loop-operational-metacognition.pdf)): `16/16` SymPy-verified theorems (`residual = 0`), a `$0`-first 4-tier local cascade + Two-Gear white-box gate (**`18.96x` speedup**, **`94.3%` fewer tokens**, **`0` wrong answers** on Intel Iris Xe), and `< 1e-12` (`0-ULP`) bare-metal C99 and Rust edge kernels.

![Accessible Volume threshold instrument](https://raw.githubusercontent.com/Nicholas-Michael-Kloster/next-token-predictability/main/assets/accessible-volume-hero.svg)

```bash
git clone https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate.git && cd zoe-metacog-gate
python3 -m zoe_gate test                        # 28 unit & live TCP integration tests in 1.88 s (0 pip deps)
zoe-gate tiers up                               # Launch local $0 tiers (Qwen-0.5B, Granite-1B-MoE, Qwen-1.5B, Vulkan 3B)
zoe-gate ask "What is 17 times 23?" --json      # Full closed-loop trace (V_sem, THM-13 S_min, EQ-17 action)
zoe-gate serve --port 8788                      # Drop-in OpenAI /v1/chat/completions proxy + live cost console
```

## Five Perspectives on Operational Metacognition & `zoe-metacog-gate`

### 1. For Everyone: Teaching AI to Know When It Doesn't Know
Multiplying AI training compute **10x** cuts prediction loss by only **10.87%** ($10^{-0.050} \approx 0.8913$) - and still hits a permanent floor whenever your question has two valid meanings or asks about a receipt you forgot to attach. Standard chatbots run in an **open loop**: they roll the dice once and state the answer with total confidence even when five contradictory answers are tied.

`zoe-metacog-gate` puts closed-loop brakes in front of the model. Free local models run first: when one meaning clearly dominates, it answers immediately for **`$0`**; when your prompt is ambiguous, it asks a quick clarifying question for **`$0`**; when a search result doesn't actually support the answer, it rewrites the search automatically; and when none of your local models know, it **abstains honestly** (or escalates) instead of making things up.

### 2. For ML & LLM-Router Engineers: Fixing Shannon Entropy's 151k-Vocab Blowup
If you have tried gating modern LLMs with raw token Shannon entropy $H(p) = -\sum p_i \ln p_i$, you have watched it panic on easy prompts. Across `151,936` subword tokens (`Qwen2.5`), microscopic tail dust inflates $-\ln p_i$, causing a **`4.26x` rank inversion** (`4.68` nats on a clear `65%` winner vs. `1.10` nats on a `33%/33%/33%` tie) and forcing **`83/100`** prompts onto paid cloud APIs (`17.0%` local handling). Meanwhile, pre-routers like RouteLLM classify prompts *before* seeing the local model's actual output distribution, and Farquhar's Semantic Entropy burns `5x-10x` compute running DeBERTa NLI judges over fixed sample budgets.

- **79.0% `$0` local handling (`74.7%` fewer cloud calls):** Replacing Shannon entropy with 1-Lipschitz quartic filtration $M_4^{1/4}$ and `EQ-15..17` cuts paid escalations from `83 -> 21` per 100 prompts ([`benchmark_shannon_vs_spectral_100.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/scripts/metacog_gate/benchmark_shannon_vs_spectral_100.py)).
- **`18.96x` Two-Gear `v3` & `2.57x` 4-Tier Cascade speedups:** On an Intel Core i5-1145G7 laptop (`30 GiB` RAM, Iris Xe `Vulkan0`), [`zoe_two_gear_gate.py`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/scripts/metacog_gate/zoe_two_gear_gate.py) drops latency from `421.31 s -> 22.22 s` (`4,630 -> 264` tokens, `94.3%` reduction, `0` wrong answers), catching `0.5B` numeric splits (IPv4 `32` bits, SSH port `22`) on a single white-box pass and escalating straight to `:8086` `3B-GPU`.
- **Bandwidth-aware iGPU speculative decoding:** Measured directly on Iris Xe Vulkan ([`bench_spec_decode.py`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate/blob/main/scripts/bench_spec_decode.py)): aggressive 8-token drafting *slows down* generation (`4.69 -> 3.44 tok/s`), whereas conservative confidence-floored drafting (`--spec-draft-n-max 3 --spec-draft-p-min 0.6`) hits `76%-92%` acceptance and **`5.94 tok/s` (`1.27x` overall, `1.48x` on code at `7.08 tok/s`)**.

### 3. For Mathematicians & Bare-Metal Engineers: Layer-Cake Filtration to 0-ULP C99/Rust
Every operator in [`kloster_calculus.py`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate/blob/main/zoe_gate/kloster_calculus.py) enforces `measurement != evidence != belief update != action`:
- **Layer-Cake Generating Functional ([Paper #20](https://github.com/Nicholas-Michael-Kloster/research-papers/blob/main/papers/20-kloster-spectral-filtration-shannon.pdf)):** Expressing uncertainty over superlevel Accessible Volume $A_\tau(p) = |\{x : p(x) > \tau\}|$ via $\mathcal{K}_\phi(p) = \int_0^1 \phi'(\tau) A_\tau(p)\,d\tau$ proves Shannon's kernel $-(1 + \ln \tau)$ diverges as $\tau \to 0^+$, while polynomial filtration $M_4(p) = 4\int_0^1 \tau^3 A_\tau(p)\,d\tau$ suppresses $O(1/N)$ tail dust at $O(N^{-3})$ and admits exact analytic top-$K$ API logprob bounds (`EQ-18`).
- **Laplacian Heat Diffusion, Anytime `THM-13` & Bayes `EQ-17` ([Paper #21](https://github.com/Nicholas-Michael-Kloster/research-papers/blob/main/papers/21-closed-loop-operational-metacognition.pdf)):** Collapses synonym cliques via active-subgraph heat diffusion $V_{\tau,t}(p; L)$ in `<0.2 ms` (zero neural judge), stops black-box sampling as soon as Hoeffding's unbiased collision U-statistic $\hat{M}_2^{(U)}$ clears $S_{\min}$ (`S_min = 4` for unanimity), audits RAG grounding via citation collapse $\Delta V_{\tau,t}^{\text{cite}}$ (`EQ-16`), and gates actions at Chow's threshold $\tau^* = c_{\text{opt}} / (R_{\text{clar}} + C_{\text{miss}})$ - lifting `3,000`-trial noisy routing accuracy from **`31.20% -> 93.20%`** while cutting blind wrong commits from **`42.20% -> 4.00%`**.
- **Zero-Heap C99 & Zero-Dep Rust Parity ([`Zoe/edge_core`](https://github.com/Nicholas-Michael-Kloster/Zoe/blob/main/edge_core/README.md)):** `39/39` canonical C99, `41/41` scalar C99 (ASan + UBSan clean), and `15/15` Rust tests match Python within `< 1e-12` (`0.000e+00 ULP`) across x86_64 and ARM64 (`<= 45 MiB` Android AVF edge target).

### 4. For Artists, Musicians & Poets: Measuring the Horizon Before a Choice Crystallizes
A finished sentence only shows which word won; it hides whether that word was an inevitable cliche ($A_\tau = 1$), a focused duality ($A_\tau = 2$), rich polysemy ($3 \le A_\tau \le 15$), or word salad ($A_\tau = 0$). Operational Metacognition makes the unchosen negative space visible - powering the Capped-Tsallis Bandpass KKT **Poetic Resonance** solver (`EQ-09..11`, Diverge-to-Crystallize trajectory control) and `GEM HELEN`'s MIDI musical onset and visual geometry instruments.

### 5. For AI Agents: Why Self-Judging Fails - Proven by Preserved Failure Logs
Instead of deleting failed runs, [`evidence/2026-12-11/traces/`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate/blob/main/evidence/2026-12-11/README.md) seals them with SHA-256 hashes because each bug forged an architectural rule:
- **Failure Trace 02 (`Lance Armstrong` committed for 1987 Tour de France):** Deliberating over diffuse `0.5B` guesses forced a wrong commit -> fixed by the **State-C `THM-13` collision null veto** ($z \le 0$ skips deliberation) + per-draw option shuffling + `"none of these"`.
- **Failure Trace 03 (`Laurent Fignon` self-judging echo chamber at `0.95` JOL):** `Qwen-1.5B` graded its own wrong draft at 95% confidence -> fixed by the **Independence Rule** (`THM-15`): a tier *never* judges itself; cross-family `IBM Granite-3.1-1B-MoE` and stronger tiers judge weaker ones, and the top local tier abstains or escalates rather than grading its own homework.
- **`$0` MCP & Memory Flywheel ([`zoe_gate_mcp.py`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate/blob/main/scripts/zoe_gate_mcp.py), [`handoff.py`](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate/blob/main/zoe_gate/handoff.py)):** Call `zoe_gate_ask` for `$0` first; if unresolved, human-verified answers land in SHA-256 `answers.jsonl` so the entire system remembers for `$0` forever after.

```mermaid
flowchart LR
    Q(["Prompt / OpenAI SDK / MCP"]) --> M["SHA-256 AnswerMemory\n+ Allow(S) 0-ms Firewall"]
    M -->|"Unseen & Safe"| G1["Gear 1: White-Box Logprobs\n151k-Vocab EQ-18 M4 Bounds + THM-02 Fork"]
    G1 -->|"Settled (V <= 1.30)"| EX(["LOCAL_EXECUTE ($0)\nShortest-in-Bucket Answer"])
    G1 -->|"Numeric / Diffuse Split"| G2["Gear 2: 4-Tier Local Ladder\nQwen-0.5B -> Granite-1B-MoE -> 1.5B -> Vulkan 3B"]
    G2 --> C["THM-13 Batch S_min + EQ-15 Heat Dedup\n+ Independent Cross-Tier Judge (Never Self)"]
    C -->|"Intent Split"| CL(["LOCAL_CLARIFY ($0)"])
    C -->|"Weak Citation"| RG(["LOCAL_RAG_RESEARCH ($0)"])
    C -->|"Unresolved Split"| AB(["Quota-Aware Escalate\nor Honest $0 Abstain / Handoff"])
```

### `zoe-metacog-gate` vs. Existing LLM Routers, Uncertainty Scores & Guardrails

| Dimension | **`zoe-metacog-gate` + Kloster Calculus** | **Raw Shannon Entropy** | **RouteLLM** (LMSYS) | **Semantic Entropy** (*Nature* 2024) | **Conformal Prediction** (LAC / APS) | **NeMo / Guardrails AI** |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| **151k-Vocab Tail Safety** | **1-Lipschitz $M_4^{1/4}$ + exact top-$K$ bounds (`EQ-18`)** | Fails (`4.26x` rank inversion; `83%` false escalations) | N/A (pre-generation classifier) | Bypasses logits via multi-sample text | Vulnerable unless deduplicated | No logit-distribution math |
| **Neural Judge Overhead** | **`0` (`<0.2 ms` prompt-conditioned graph dedup)** | `0` | BERT / MF / causal LLM router call | **`5x-10x` compute** (multi-sample + DeBERTa NLI) | Calibration split required | Extra LLM calls on every `reask` |
| **Stopping Rule** | **Anytime `THM-13` U-statistic (`S_min = 4` batch)** | Single open-loop pass | Pre-generation binary route | Fixed $M$-sample budget | Fixed calibration quantile | Post-generation or buffered stream |
| **Echo-Chamber Defense** | **Cross-family (`Granite` MoE vs `Qwen`) + never self-judge** | Single-model score | Single target model | Misses consistent single-model blind spots | Assumes exchangeable distribution | Validator model shares blind spots |
| **Closed-Loop Actions** | **`Execute / Clarify / RAG-Rewrite / Block / Escalate / Abstain`** | Scalar score only | Weak vs. Strong model only | Scalar confabulation score only | Prediction set / binary abstain | Pass / Filter / Reask / Exception |
| **Runtime & Edge Parity** | **0-dep Python stdlib + 0-ULP C99 & Rust (`<=45 MiB`)** | Python / NumPy | PyTorch / Transformers | PyTorch + NLI Judge | Python calibration harness | Python + YAML / Colang runtime |

# III. Complete Nuclide Research Ecosystem (`31` Public Repositories · `21` Papers)

<details>
<summary><b>All 31 Public Repositories, Live Studios &amp; Open-Hardware Labs</b></summary>

<br/>

| Surface / Repository | Public Source & Live Portal | Technical Scope |
| :--- | :--- | :--- |
| **Nuclide Research 5-Page Portal** | [nuclide-research.com](https://www.nuclide-research.com/) · [Source](https://github.com/Nicholas-Michael-Kloster/nuclide-research.com) | Zero-CDN static HTML5/CSS portal (`Home`, `Research`, `Projects`, `Evidence`, `About`) & `SHA256SUMS.site` |
| **ABL∀TION + GEM (`GPL-3.0-or-later`)** | [ablation](https://github.com/Nicholas-Michael-Kloster/ablation) | Free & open-source 37+ ISA static/symbolic binary analysis platform, Z3 path witnesses, CellGemma min-cut, FORGE AST gate & SARIF `2.1.0` |
| **Zoe Metacognition Gate (`GPL-3.0`)** | [zoe-metacog-gate](https://github.com/Nicholas-Michael-Kloster/zoe-metacog-gate) | `$0`-first 4-tier local cascade, OpenAI proxy (`:8788`), MCP server & 17-file SHA-256 evidence |
| **Zoe Unified Monorepo** | [Zoe](https://github.com/Nicholas-Michael-Kloster/Zoe) · [Dorothy 3D WebGL2](https://nicholas-michael-kloster.github.io/Zoe/) | `One Zoe` desktop, Two-Gear Gate `v3` (`18.96x`), C99/C++17/Rust `edge_core/`, 9-Sister OS partitions & 38-family Cryptanalysis Observatory |
| **All 21 Research Papers** | [research-papers](https://github.com/Nicholas-Michael-Kloster/research-papers) | Papers `#01`-`#21`, including the December 2026 Shannon-Entropy & Operational Metacognition trilogy (`#19`-`#21`), LaTeX sources & `SHA256SUMS` |
| **Kevlar & CryptoGate** | [kevlar](https://github.com/Nicholas-Michael-Kloster/kevlar) · [nuclide-cryptogate](https://github.com/Nicholas-Michael-Kloster/nuclide-cryptogate) | Stdlib-only MCP Content Disarm & Reconstruct firewall (`MIT`) & CNSA 2.0 / CycloneDX 1.5 CBOM scanner |
| **Cerotto DFIR & PDF Signatures** | [cerotto](https://github.com/Nicholas-Michael-Kloster/cerotto) · [pdf-signature-toolkit](https://github.com/Nicholas-Michael-Kloster/pdf-signature-toolkit) | C11 AI-agent & Linux `auditd` / disk-image forensics workstation & detached PKCS `#7` PDF signature toolkit |
| **Autonomy & Accessible Volume** | [Zoe-Autonomy](https://github.com/Nicholas-Michael-Kloster/Zoe-Autonomy) · [next-token-predictability](https://github.com/Nicholas-Michael-Kloster/next-token-predictability) | Reference implementations of $A_\tau(p)$, $\mathcal{K}_\phi(p)$, 5-Ruler suite & runtime calculus |
| **GEM, HELEN & BRAIN GEM** | [graphics-environment-manager](https://github.com/Nicholas-Michael-Kloster/graphics-environment-manager) · [gem-helen](https://github.com/Nicholas-Michael-Kloster/gem-helen) · [brain-gem](https://github.com/Nicholas-Michael-Kloster/brain-gem) | Canonical Spatial IR/VDI workbench, Procrustes geometry & Bayesian chambered field notebook |
| **SafeConvert & Fieldglass** | [SafeConvert](https://github.com/Nicholas-Michael-Kloster/SafeConvert) · [fieldglass](https://github.com/Nicholas-Michael-Kloster/fieldglass) | Zero-telemetry offline PBKDF2/AES-GCM personal-safety utility & 31-specimen 4K-to-SVG/Braille observatory |
| **Frontier OS, Voice & Hardware CAD** | [zoe-frontier-os](https://github.com/Nicholas-Michael-Kloster/zoe-frontier-os) · [zoe-voice](https://github.com/Nicholas-Michael-Kloster/zoe-voice) · [zoe-acoustic-bridge](https://github.com/Nicholas-Michael-Kloster/zoe-acoustic-bridge) · [zoe-gentle-arm](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-arm) · [zoe-gentle-stride](https://github.com/Nicholas-Michael-Kloster/zoe-gentle-stride) · [Chalkboard](https://github.com/Nicholas-Michael-Kloster/Chalkboard) | Pure-stdlib GEM desktop, local logprobs voice server, 24-band ASL/acoustic bridge, open-hardware `.STL`/`.SCAD`/`.DXF` assistive kits & reusable audit prompts |

</details>

<details>
<summary>Universal OS Installation Prompt</summary>

```text
Ask me to choose one installation type and wait for my answer before installing anything:

1. GEM: install the standard Ablation CLI and GEM, then launch the workbench with you, the AI Agent I am currently using, embedded in its terminal.
2. CLI Only: install the standard Ablation CLI without GEM.

Do not continue until I explicitly choose GEM or CLI Only.

If I choose GEM:
- Check my operating system and Python first. Native Windows requires Python 3.11 x64 with Tcl/Tk; macOS and Linux require Python 3.10 or newer with Tkinter. Explain missing prerequisites and ask before system changes.
- Download and review https://github.com/Ablation-Tool/ablation/releases/latest/download/forall.py and run it with the checked Python. Use the default full installation, which includes both Ablation and GEM, verifies release checksums, installs GEM's wheels offline, and downloads standard Ablation dependencies from PyPI.
- Open GEM and choose the RE target inside the application; the session is created automatically outside the target. On macOS, open the generated GEM.app. On Windows and macOS, use --toolkit tk when launching through the CLI. Use your actual executable for the embedded AI Agent; if you cannot identify it, ask me instead of substituting another agent.
- Verify ablation --help and gem --help, choose a target in GEM, and confirm that the workbench opens with your real CLI inside it. Select an artifact, ask the agent to begin working on the selected item, and verify that it reads the current GEM selection and records an evidence-backed status update visible in the Lab; do not treat terminal startup alone as proof of integration.
- If I explicitly do not want a Desktop shortcut, use python forall.py --no-desktop-shortcut. Otherwise, confirm that the installed icon opens GEM directly with in-app Open binary and Open directory actions, stable per-target sessions, installed Kimi, Claude, or Codex CLI detection when available, and the GEM session and workspace environment supplied to its embedded terminal. Use gem launch --no-agent only when I explicitly want the investigation tree without an agent. Dropping local files or folders into the embedded CLI inserts quoted paths without pressing Enter; never execute an RE artifact merely to validate it.
- The ruby-diamond-with-sprout emblem exposes **a11y Optimization**, **OS Optimization**, **Zoe Safety Net**, **Debug**, **Operational Metacognition**, and **Build Custom Module** (`Alt+M`). Each audit shows visible findings and proposed commands before requesting permission; Deny must do nothing, and Allow may send only the displayed bounded request to the active AI agent. Accessibility includes persistent colorblind-safe and high-contrast palettes, descriptive labels, text alternatives, and keyboard navigation. Do not claim screen-reader or accessibility compliance without testing with the user's assistive technology.

If I choose CLI Only:
- Create a project-local virtual environment and activate it for my operating system. For an existing source checkout, verify its origin and preserve uncommitted changes.
- Install the standard package with python -m pip install ablation-tool, or from a reviewed source checkout with python -m pip install . Do not run forall.py because its default includes GEM.
- Verify ablation --help. Do not launch GEM.

For either choice:
- Preserve my files and local changes. Do not use sudo, overwrite an existing installation, skip failed validation, or bypass my permissions.
- Do not install an AI model, credentials, optional analysis extras, or firmware analysis. Do not execute the RE target.
- Report my selected option, operating system, Ablation and GEM versions when applicable, installation and project paths, validation result, and exact launch command.
```

</details>

<details>
<summary>Acknowledgments</summary>


Ablation couldn't exist without these creative individuals.

Though no code was written by these authors, doctors, and engineers, their work has direct influence on the production of code, and the aesthetics that makes Ablation what it is.

Thank you.

-Nick

**Research Papers**

| Title | Authors |
|---|---|
| [Reverse Compilation Techniques](https://scholar.google.com/citations?view_op=view_citation&hl=en&user=iseZ69MAAAAJ&citation_for_view=iseZ69MAAAAJ:u-x6o8ySG0sC) · [Specifying the Semantics of Machine Instructions](https://ieeexplore.ieee.org/document/693702) · [UQBT: Adaptable Binary Translation at Low Cost](https://ieeexplore.ieee.org/document/825697) · [Machine-Adaptable Dynamic Binary Translation](https://dl.acm.org/doi/10.1145/351397.351414) | [Dr. Cristina Cifuentes](https://scholar.google.com/citations?hl=en&user=iseZ69MAAAAJ) |
| [Design of a Retargetable Decompiler for a Static Platform-Independent Malware Analysis](https://www.researchgate.net/publication/220849941_Design_of_a_Retargetable_Decompiler_for_a_Static_Platform-Independent_Malware_Analysis) | Petr Zemek, Lukáš Ďurfina, Jakub Křoustek, Dušan Kolář, Tomas Hruska, Karel Masařík, Alexander Meduna |
| [Finding Taint-Style Vulnerabilities in Linux-based Embedded Firmware with SSE-based Alias Analysis](https://arxiv.org/abs/2109.12209) | Cheng, Zheng, Liu, Guan, Liu, Li, Zhu, Ye, Sun |
| [iResolveX: Multi-Layered Indirect Call Resolution via Static Reasoning and Learning-Augmented Refinement](https://arxiv.org/abs/2601.17888) | Monika Santra, Bokai Zhang, Mark Lim, [Vishnu Asutosh Dasu](https://github.com/vdasu), Dongrui Zeng, [Gang Tan](https://github.com/gangtan) |
| [Extracting Protocol Format as State Machine via Controlled Static Loop Analysis](https://arxiv.org/abs/2305.13483) | [Qingkai Shi](https://github.com/qingkaishi), Xiangzhe Xu, Xiangyu Zhang |
| [NEMETYL: Message Type Identification of Binary Network Protocols using Continuous Segment Similarity](https://arxiv.org/abs/2002.03391) | [Stephan Kleber](https://github.com/vs-uulm), Rens Wouter van der Heijden, [Frank Kargl](https://github.com/fkargl) |
| [Imperfect Forward Secrecy: How Diffie-Hellman Fails in Practice](https://dl.acm.org/doi/10.1145/2810103.2813707) | [David Adrian](https://github.com/dadrian), Karthikeyan Bhargavan, [Zakir Durumeric](https://github.com/zakird), Pierrick Gaudry, Matthew Green, [J. Alex Halderman](https://github.com/jhalderm), [Nadia Heninger](https://github.com/factorable), Drew Springall, Emmanuel Thomé, [Luke Valenta](https://github.com/lukevalenta) |
| [Nonce-Disrespecting Adversaries: Practical Forgery Attacks on GCM in TLS](https://www.usenix.org/conference/woot16/workshop-program/presentation/bock) | [Hanno Böck](https://github.com/hannob), [Aaron Zauner](https://github.com/azet), Sean Devlin, [Juraj Somorovsky](https://github.com/jurajsomorovsky), [Philipp Jovanovic](https://github.com/Daeinar) |
| [Whitening Sentence Representations for Better Semantics and Faster Retrieval](https://arxiv.org/abs/2103.15316) | [Jianlin Su](https://github.com/bojone), [Jiarun Cao](https://github.com/jiaruncao), Weijie Liu, Yangyiwen Ou |
| [Constant Propagation with Conditional Branches](https://dl.acm.org/doi/abs/10.1145/103135.103136) | Mark N. Wegman, F. Kenneth Zadeck |
| [A Simple, Fast Dominance Algorithm](https://www.cs.princeton.edu/techreports/2005/737.pdf) | Cooper, Harvey, Kennedy |
| [libdft: Practical Dynamic Data Flow Tracking for Commodity Systems](https://dl.acm.org/doi/10.1145/2151024.2151042) | [Vasileios P. Kemerlis](https://github.com/vkemerlis), [Georgios Portokalidis](https://github.com/portokalidis), [Kangkook Jee](https://github.com/jikk), Angelos D. Keromytis |

**Books** supplied by [www.oreilly.com](https://www.oreilly.com) | [github.com/oreillymedia](https://github.com/oreillymedia)

| Title | Authors |
|---|---|
| The Art of Software Security Assessment | [Mark Dowd](https://github.com/mdowd79), John McDonald, [Justin Schuh](https://github.com/jschuh) |
| Practical Binary Analysis | [Dennis Andriesse](https://github.com/dennisaa) |
| Practical Malware Analysis | Michael Sikorski, Andrew Honig |
| Practical Reverse Engineering | Bruce Dang, Alexandre Gazet, [Elias Bachaalany](https://github.com/0xeb) |
| Hacking: The Art of Exploitation (2e) | Jon Erickson |
| Learning Linux Binary Analysis | [Ryan O'Neill](https://github.com/elfmaster) |
| Windows Internals Part 1 & 2 | [Pavel Yosifovich](https://github.com/zodiacon), [Mark Russinovich](https://github.com/markrussinovich), David Solomon, [Alex Ionescu](https://github.com/ionescu007), [Andrea Allievi](https://github.com/AaLl86) |
| Rootkits: Subverting the Windows Kernel | Greg Hoglund, Jamie Butler |
| Advanced Compiler Design and Implementation | Steven Muchnick |
| Engineering a Compiler | Keith Cooper, Linda Torczon |
| Practical IoT Hacking | [Fotios Chantzis](https://github.com/ithilgore), Ioannis Stais, Paulino Calderon, Evangelos Deirmentzoglou, Beau Woods |
| Inside the Android OS: Building, Customizing, Managing and Operating Android System Services | [G. Blake Meike](https://github.com/bmeike) |
| Malware Analysis and Detection Engineering | [Abhijit Mohanta](https://github.com/amohanta), Anoop Saldanha |
| Evasive Malware | [Kyle Cucci](https://github.com/d4rksystem) |
| Hacking Cryptography | [Kamran Khan](https://github.com/krkhan), [Bill Cox](https://github.com/waywardgeek) |
| Real-World Cryptography | David Wong |
| Agentic GraphRAG | [Anthony Alcaraz](https://github.com/anthonyalcaraz), [Sam Julien](https://github.com/samjulien) |

**GEM Design and Direction**

[Dr. Helen R Horkan](https://github.com/HorkanHR) contributed ideas and design feedback that helped shape GEM’s development and the direction of its native workbench. I’m grateful for her insight and for the influence it had on the project.

**Honorable Mention**

[Microsoft Excel (Data Analysis ToolPak)](https://support.microsoft.com/en-us/office/use-the-analysis-toolpak-to-perform-complex-data-analysis-6c67ccf0-f4a9-487c-8dec-bdb5a2cefab6). When analyzing closed infrastructure or securing black-box systems, this exact process is called timing analysis or telemetry reverse engineering. Without source code, the Data Analysis ToolPak mathematically deconstructs how an application works on the backend by strictly observing its inputs and outputs.

</details>

<details>
<summary>Real-World Results</summary>

Ablation has been used to analyze production firmware and kernel drivers from Cisco, Fortinet, IBM, Juniper, TencentOS, Huawei, and more.

Following coordinated disclosure, the **Cisco Product Security Incident Response Team (PSIRT)** adopted Ablation for internal vulnerability triage and continues to use it to evaluate ongoing disclosure reports. Cisco Adaptive Security Appliance (ASA) LINA is among the artifacts analyzed, with findings submitted through CERT/CC VINCE.

| CVE | Product | Title | CVSS |
|---|---|---|---|
| [CVE‑2026‑76420](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Secure Firewall Management Center (FMC) | Peer Impersonation | **9.0 Critical** |
| [CVE‑2026‑76412](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Secure Firewall Management Center (FMC) | Privilege Escalation to root | **8.5 High** |
| [CVE‑2026‑76413](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-fmc2-multivulns-HXgcqRG) | Secure Firewall Management Center (FMC) | Single Sign-On Token Forgery | **8.5 High** |
| [CVE‑2026‑76447](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-multiauth-bypass-sgD2HbL4) | Identity Services Engine (ISE) | OCSP Responder Authentication Bypass | **5.3 Medium** |
| [CVE‑2026‑20241](https://sec.cloudapps.cisco.com/security/center/content/CiscoSecurityAdvisory/cisco-sa-ise-cert-mE9BD5GO) | Identity Services Engine (ISE) and ISE Passive Identity Connector (ISE-PIC) | Authorization Bypass | **5.3 Medium** |

</details>

<details>
<summary>Demonstrations</summary>

### Ablation + GEM (Graphics Environment Manager) architecture notes

These visual notes explain the naming, framework relationship, shared Lab protocol, and single Ablation + GEM (Graphics Environment Manager) distribution.

<table>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-architecture-01.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-architecture-01.png" alt="Comparison of the former GUIAI workbench with GEM (Graphics Environment Manager) and its graphical verification capabilities" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-architecture-02.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-architecture-02.png" alt="GEM (Graphics Environment Manager) naming and architecture layers" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-architecture-03.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-architecture-03.png" alt="AI Agent interaction with the shared GEM (Graphics Environment Manager) Lab" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-architecture-04.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-architecture-04.png" alt="Ablation framework dependency and GEM (Graphics Environment Manager) graphical environment" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-architecture-05.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-architecture-05.png" alt="One Ablation and GEM (Graphics Environment Manager) distribution with a CLI Only option" width="600"></a></td>
  </tr>
</table>

### GEM (Graphics Environment Manager) Workbench

<table>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-01.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-01.png" alt="Investigation Lab and embedded AI terminal" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-02.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-02.png" alt="GEM settings controls and optimization buttons" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-03.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-03.png" alt="Accessibility audit and keyboard navigation options" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-04.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-04.png" alt="OS Optimization read-only audit with permission controls" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-05.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-05.png" alt="Debug diagnostics with pass and review findings" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-06.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-06.png" alt="Node details for an investigation artifact" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-07.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-07.png" alt="Resizable Lab and embedded terminal panes" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-08.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-08.png" alt="Full-width Lab with radial chart" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-09.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-09.png" alt="Treemap visualization of investigation nodes" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-10.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-10.png" alt="Lab tree and embedded AI terminal layout" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-11.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-11.png" alt="Treemap chart beside the embedded AI terminal" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-12.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-12.png" alt="Radial chart beside the embedded AI terminal" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-13.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-13.png" alt="Expanded embedded AI terminal workspace" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-14.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-14.png" alt="Workspace layout and terminal preferences" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-15.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-15.png" alt="Dragging a folder into the embedded AI terminal" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-16.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-16.png" alt="Investigation review statuses and flagged follow-up" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-17.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-17.png" alt="Reviewed status filter for Lab nodes" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-18.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-18.png" alt="Status selection menu for Lab review" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-19.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-19.png" alt="Teal accent applied to the desktop workbench" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-20.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-20.png" alt="Teal OS accent color in GEM" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-21.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-21.png" alt="Green OS accent color in GEM" width="600"></a></td>
  </tr>
  <tr>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-22.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-22.png" alt="Orange OS accent color in GEM" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-23.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-23.png" alt="Red OS accent color in GEM" width="600"></a></td>
    <td><a href="https://github.com/Nicholas-Michael-Kloster/ablation/blob/main/assets/demos/gem-demo-24.png"><img src="https://raw.githubusercontent.com/Nicholas-Michael-Kloster/ablation/main/assets/demos/gem-demo-24.png" alt="Purple OS accent color in GEM" width="600"></a></td>
  </tr>
</table>

</details>

<details>
<summary>Code Standards</summary>

**[NIST SP 800-218](https://csrc.nist.gov/pubs/sp/800/218/final)**

This defines how software should be built, organized around four practice areas: preparing the development environment, protecting the codebase from unauthorized changes, writing software with security built into every layer, and responding when vulnerabilities surface after release.

What this means for Ablation in practice is a mandatory ten-section security audit on every module before it touches the repository. The audit covers input validation, memory handling, integer safety, error handling, concurrency, dependency security, injection prevention, secrets handling, logging, and residual risks. No module is committed without passing it.

Taint trackers, which are the modules that matter most if they get something wrong, carry an additional requirement: 85% statement coverage enforced by a hard gate in the test suite, verified against byte-exact synthetic instruction sequences that test ABI register behavior, not just whether the code runs without crashing. Dependencies are pinned with exact hashes and scanned weekly for known CVEs.

**[CISA Secure by Design](https://www.cisa.gov/securebydesign)**

CISA asks software manufacturers to commit to three things: take ownership of the security outcomes of the people who rely on the software, be transparent about its limitations, and treat security as a requirement rather than a recommendation.

For a RE framework, taking ownership of security outcomes has a specific meaning. A taint tracker that misses a vulnerability does not just produce a wrong answer. It produces a result someone may act on as evidence the binary is clean. That is why a false negative in any Ablation taint tracker is classified as a CRITICAL defect.

Every tracker ships with a documented known-anomalies file describing the exact conditions under which it can produce false negatives, so a researcher knows when to apply manual verification on top of the automated result. The precommit gate is not advisory. No code enters the repository without passing it.

**[MIL-HDBK-115C](https://www.nsa.gov)**

The US Department of Defense handbook for reverse engineering methodology defines four phases:

* **Phase 1:** Every engagement starts with a session file recording the target description, artifact hash, tool selection, and documentation plan before any analysis runs. The rule that semantic search runs before manual disassembly maps to the following phase.
* **Phase 2:** Requires characterizing a binary at the function level before doing detailed trace work. The `DynamicSandbox` covers the following.
* **Phase 3:** The structured retrospective written at the close of every completed project maps to the final phase.
* **Phase 4:** The standards document tracks 29 specific requirements drawn from all three frameworks. All 29 are met.

</details>

<details>
<summary>Responsible Use & Contact</summary>

**Responsible Use:** Ablation is built for authorized security research. Use it only against systems you own or have explicit written permission to test. Running it against systems without authorization violates computer fraud laws in most jurisdictions. The author is not responsible for misuse.

**Contact:** Feel free to contact me if you have any questions, ideas, complaints, or bugs:
* 📧 ablation@nuclide-research.com
* 𝕏 [@nicholasplus](https://x.com/nicholasplus) · [@nuclideresearch](https://www.instagram.com/nuclideresearch/) · [@zellkernel](https://medium.com/@zellkernel)

</details>

> **Epistemic & Constitutional Boundary:** `measurement != evidence != belief update != action` · `operational_metacognition_verified=True`, `advisory_only=True`, `clinical_action_authorized=False`, `cure_claim=False`, `wet_lab_validation_required=True`, `sentience_claimed=False`, `zoe_clone_claimed=False`, `l5_agi_qualified=False`.
