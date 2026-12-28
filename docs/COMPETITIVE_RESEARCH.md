# Competitive Research: strategos

**Document Type:** Strategic Modeling, Game Theory & Socio-Technical Architecture Analysis  
**Target System:** `strategos` — zero-dependency Python (`>=3.11`) engine combining Sun Tzu bottleneck force-concentration, Lencioni 5-dysfunctions health scoring, Conway's-Law isomorphism audits, and minimax payoff solving.

---

## 1. Executive Summary

Quantitative engineering strategy spans three adjacent tool ecosystems: **game-theory equilibrium solvers** (**Gambit / `pygambit`**, **Nashpy**), **socio-technical team design kits** (**Team Topologies Community Materials**), and **qualitative value-chain mapping** (**Wardley Mapping / OnlineWardleyMaps**).

Each serves a specialized audience—multi-player Nash/QRE solving (Gambit), 2-player educational game theory (Nashpy), human organizational templates (Team Topologies), and visual evolution maps (Wardley). `strategos` fills the **zero-dependency, CI/MCP-native engineering strategy audit** wedge: unifying bottleneck budget allocation, 5-dysfunction health scoring, Conway's-Law edge isomorphism, and minimax payoff matrices in pure Python stdlib.

---

## 2. Key Research Findings

1. **Gambit (`gambitproject/gambit`, ~611 GitHub stars) is the heavyweight game-theory standard.** Originating at Caltech with a C++ core, GUI, CLI, and `pygambit` Python API, it computes pure/mixed Nash equilibria and Quantal Response Equilibria (QRE) across multi-player strategic and extensive-form games.
   - Source: https://github.com/gambitproject/gambit
2. **Nashpy (`drvinceknight/nashpy`, ~382 GitHub stars) excels at readable 2-player game theory.** Built on NumPy/SciPy, it supports support enumeration, vertex enumeration, Lemke-Howson, fictitious play, and replicator dynamics for evolutionary modeling.
   - Source: https://github.com/drvinceknight/nashpy
3. **Team Topologies codifies socio-technical alignment around fast flow.** Its community materials (`TeamTopologies/Team-Topologies-Community-Materials`) provide qualitative assessments for stream-aligned, enabling, complicated-subsystem, and platform teams—complementing `audit_conway_isomorphism()`.
   - Source: https://github.com/TeamTopologies/Team-Topologies-Community-Materials
4. **Conway's Law (1967) predicts that software architecture mirrors team communication.** Auditing `comm_edges` against `arch_edges` programmatically catches drift before brittle cross-team couplings harden.
   - Source: https://en.wikipedia.org/wiki/Conway%27s_law
5. **Wardley Mapping visualizes component evolution qualitatively but lacks quantitative payoff solving.** Teams often pair visual evolution maps with minimax or Nash payoff matrices to evaluate competitive moves.
   - Source: https://en.wikipedia.org/wiki/Wardley_map
6. **Minimax decision rules optimize worst-case robustness under uncertainty.** Unlike expected-value maximization that requires accurate prior probabilities, `solve_looking_glass()` protects against adversarial or unknown environmental states deterministically.
   - Source: https://en.wikipedia.org/wiki/Minimax

---

## 3. Competitor Profiles

### 3.1 Gambit / `pygambit` (`gambitproject/gambit`)

- **Architecture:** C++ core engine with CLI, GUI, and `pygambit` Python bindings for non-cooperative games.
- **Strengths:** Computes pure/mixed Nash equilibria, QRE, and multi-player extensive-form games (~611 stars).
- **Gaps vs `strategos`:** Heavy C++ dependency; no Conway's-Law isomorphism audit, Lencioni health score, or bottleneck budget allocator.
- **Source:** https://github.com/gambitproject/gambit

### 3.2 Nashpy (`drvinceknight/nashpy`)

- **Architecture:** Pure Python + NumPy/SciPy library for 2-player normal-form games.
- **Strengths:** Excellent documentation, Lemke-Howson, fictitious play, and evolutionary replicator dynamics (~382 stars).
- **Gaps vs `strategos`:** Focused strictly on 2-player matrix games; no team-architecture audits or Stdio MCP server.
- **Source:** https://github.com/drvinceknight/nashpy

### 3.3 Team Topologies Community Materials

- **Architecture:** Open templates, assessments, and mapping guides for designing software-delivery teams.
- **Strengths:** Widely adopted socio-technical vocabulary (4 team types, 3 interaction modes).
- **Gaps vs `strategos`:** Qualitative templates rather than an automated Python CLI or MCP isomorphism checker.
- **Source:** https://github.com/TeamTopologies/Team-Topologies-Community-Materials

### 3.4 Wardley Mapping (`OnlineWardleyMaps`)

- **Architecture:** Web-based value-chain and evolution-axis mapping tool.
- **Strengths:** Rapid visual alignment around build-vs-buy and component evolution.
- **Gaps vs `strategos`:** Qualitative canvas with no built-in minimax solver, force-concentration allocator, or Conway audit.
- **Source:** https://en.wikipedia.org/wiki/Wardley_map

---

## 4. Multi-Dimensional Comparison Matrix

| Dimension | `strategos` | `Gambit` (`pygambit`) | `Nashpy` | `Team Topologies` | `Wardley Maps` |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Bottleneck force-concentration** | Built-in | No | No | Manual | Visual only |
| **Lencioni 5-dysfunctions score** | Built-in | No | No | Manual | No |
| **Conway's-Law isomorphism** | Built-in | No | No | Qualitative | No |
| **Minimax payoff solver** | Built-in | Full Nash/QRE | 2-player Nash | No | No |
| **Multi-player Nash/QRE** | No | Built-in | 2-player only | No | No |
| **Visual evolution canvas** | No | Game tree GUI | No | Templates | Built-in |
| **Stdio MCP server** | Built-in | No | No | No | No |
| **Runtime dependencies** | `0` (stdlib) | C++ core | NumPy/SciPy | Markdown | Web app |
| **Offline deterministic CLI** | Yes | Yes | Python API | N/A | No |

---

## 5. When Competitors Are Strictly Superior

- Choose **Gambit (`pygambit`)** when solving multi-player non-cooperative games for mixed-strategy Nash equilibria or QRE.
- Choose **Nashpy** when teaching or simulating 2-player evolutionary game theory (replicator dynamics, Lemke-Howson).
- Choose **Team Topologies Community Materials** when facilitating human organizational-design workshops.
- Choose **Wardley Mapping** when visualizing ecosystem value chains and component evolution across genesis-to-commodity stages.

---

## 6. Hybrid Strategic-Planning Workflow

1. Map the competitive terrain qualitatively with **Wardley Mapping** and team archetypes with **Team Topologies**.
2. Audit budget concentration, Lencioni health, Conway isomorphism, and worst-case minimax moves deterministically with **`strategos`** (CLI or `strategos-mcp`).
3. Escalate complex multi-player strategic interactions to **Gambit** or **Nashpy**.

---

## 7. Verification & Benchmark Posture

`strategos` publishes no fabricated competitor benchmarks. Local checks verify budget bounds (`allocated_budget <= budget`), Lencioni scoring, Conway edge isomorphism, and minimax optimality.

---

## 8. Verified Primary Sources

- https://github.com/gambitproject/gambit
- https://github.com/drvinceknight/nashpy
- https://github.com/TeamTopologies/Team-Topologies-Community-Materials
- https://en.wikipedia.org/wiki/Conway%27s_law
- https://en.wikipedia.org/wiki/Wardley_map
- https://en.wikipedia.org/wiki/Minimax

---

## 9. Maintenance & Re-Evaluation Triggers

- Re-evaluate `audit_conway_isomorphism()` if orgs adopt weighted communication graphs from Slack/GitHub exports.
- Keep explicit boundary notes that `strategos` is not an HR performance-evaluation or ticket-tracking tool.

---

## 10. Quick Subcommand Reference

| Subcommand | Module | Key Output |
| :--- | :--- | :--- |
| `strategos allocate-force` | `engine.py` | Bottleneck-weighted budget allocation |
| `strategos lencioni-score` | `engine.py` | 5-dysfunctions health score |
| `strategos lumen-audit` | `engine.py` | Conway's-Law isomorphism verdict |
| `strategos looking-glass` | `engine.py` | Minimax `best_strategy` |
- Re-verify `examples/quickstart.py` and `strategos check-license` on each release.
