# Model-based (state-based) and algebraic formal specification languages as candidates for an AI-generatable, machine-checkable specification language

> Research date: 2026-12-05. Scope: Z, classical B (Atelier B / ProB), Event-B (Rodin), VDM-SL / VDM++ / VDM-RT (Overture, VDMJ, VDMTools, ViennaTalk), Abstract State Machines (ASMETA / AsmetaL), Alloy (incl. Alloy 6), algebraic languages (OBJ / CafeOBJ, Maude, CASL / Hets). TLA+ / Quint appear only as reference points for corpus counts; another researcher is presumably covering them.
>
> **Evidence labels used on every bullet**
> - **[V]** verified in this session by reading the primary source (a GitHub-hosted repository, the GitHub-hosted source of an official website, an artifact data file, or the GitHub API).
> - **[S]** taken from a web-search result summary (title and abstract level). The full text was not read.
> - **[BK]** from the researcher's background knowledge. The URL was **not** fetched in this session and must be checked before the final report relies on it.
>
> **Source-access limits (this matters for how much to trust the notes):** this session's network allowlist blocked arxiv.org, doi.org, the Springer, ACM and IEEE sites, ipa.go.jp, conf.researchr.org, and every official tool website (overturetool.org, event-b.org, alloytools.org, asmeta.github.io, atelierb.eu, prob.hhu.de, cafeobj.org). The web-search budget shared by all agents ran out after 5 searches. As a workaround, official-site content was read from the sites' GitHub source repositories, which were cloned. Quantitative LLM results were computed from the authors' own published artifact data files on GitHub. To verify the [S] and [BK] items, the hosts above (above all arxiv.org, doi.org and ipa.go.jp) must be allowed.

## Key Question A (objective): How does each language perform on C1–C7 (expressiveness, specification features, LLM presence and performance, checking tools, implementation testing, industrial record, readability)?

### Takeaway
No single language in this family scores well on all seven criteria. Each one trades something away.
- **VDM** has the most balanced profile:
  - general-purpose, with SL, OO and RT dialects
  - explicit pre/post/invariants
  - an actively maintained open toolchain with spec execution, test generation and Java code generation
  - Japanese industrial use (FeliCa)

  Its weakness is a near-absence from LLM corpora and LLM studies.
- **Alloy 6** has the strongest LLM-corpus presence and the only multi-model quantitative LLM benchmark. It has declarative relational logic plus LTL. Its weaknesses are bounded analysis and a thin industrial record.
- **B and Event-B** have the strongest industrial and certification record (railway) and industrial-grade proof tooling. Their weaknesses are very low public-code presence and a notation that LLMs handle only inside heavy tool-feedback loops.
- **ASMETA** has the richest verified tooling for checking real implementations (test generation, C++ code and test generation, runtime contract checking). It is a single-academic-group ecosystem.
- **Z** has the best historic pedigree and an ISO standard. Its open tooling is stagnant (CZT, last push 2024-11).
- **Algebraic languages (CafeOBJ, CASL)** are weakest on LLM presence, industrial use and maintenance. Maude, the OBJ-family descendant, is actively maintained.

### Cited Findings

#### Cross-cutting C3 evidence: presence in public code and LLM training corpora
- GitHub Linguist (the classifier behind GitHub language statistics) defines **Alloy** (`.als`, language_id 13) and **TLA** (`.tla`). It also defines **"B (Formal Method)"** (`.mch`). It has **no entry** for VDM, Event-B, Z, AsmetaL, CafeOBJ, CASL or Maude [V] — [linguist languages.yml, accessed 2026-12-05](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)
- "B (Formal Method)" was added to Linguist only recently: PR #7651, opened 2025-10-29, merged 2026-01-08. The PR author wrote: *"These files are not commonly checked into public github repositories, as the projects are generally either too academic or too corporate… `.ref`… has a little over two hundred files."* GitHub repository search for `language:"B (Formal Method)"` returned 0 on 2026-12-05, so the classification is apparently not yet live [V] — [linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651); [GitHub search API, 2026-12-05](https://api.github.com/search/repositories?q=language:%22B%20(Formal%20Method)%22)
- **The Stack v2** (the StarCoder2 training corpus) assigns file languages with `go-enry`, a port of Linguist (`enry.get_language(filename, content)`). Its language label list includes Alloy (`als`), TLA (`tla`), Dafny, Isabelle, Lean, Coq and SMT. It contains **no** VDM, Event-B, Z, B or ASM label [V] — [the-stack-v2 get_file_contents.py (repo last commit 2024-04-11)](https://github.com/bigcode-project/the-stack-v2/blob/main/the_stack/2_download_files/get_file_contents.py); [language_labels.csv](https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv)
- **The Stack v1** language list (370 language→extension entries) includes `Alloy ['.als']` but not TLA, VDM, B, Event-B, Z, ASM or algebraic languages. In BigCode's manual quality inspection, 1,000 `.als` files were sampled and rated "LGTM", with the lexer-filter result marked "False positive" [V] — [bigcode-dataset language list (2024-02)](https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json); [visual_inspection.csv](https://github.com/bigcode-project/bigcode-dataset/blob/main/preprocessing/visual_inspection.csv)
- GitHub repository counts (GitHub search API, 2026-12-05) [V] — [API](https://api.github.com/search/repositories?q=language:Alloy):
  - Repositories whose primary language is a given language:
    - Alloy: 1,384
    - TLA: 1,605 (reference)
    - Dafny: 821 (reference)
    - Isabelle: 1,543 (reference)
    - Lean: 29,039 (reference)
    - Quint: 52 (reference)
  - Alloy repositories by creation year:
    - 2022: 101
    - 2023: 108
    - 2024: 117
    - 2025: 169
    - 2026 (to 5 Dec): 211
  - Activity: 435 Alloy repos pushed since 2025-01-01, against 667 for TLA.
  - Topic tags:
    - `topic:vdm`: 72
    - `topic:vdm-sl`: 18
    - `topic:event-b`: 46
    - `topic:rodin`: 50
    - `topic:b-method`: 23
    - `topic:asmeta`: 12
    - `topic:z-notation`: 6
    - `topic:cafeobj`: 5
    - `topic:maude`: 44
    - `topic:tla-plus`: 256
  - README keyword counts:
    - "overture vdm": 87
    - "rodin event-b": 171
    - "z notation": 226
    - "asmetal": 12
  - Caveat: `topic:alloy` (386) is polluted by the unrelated Grafana Alloy product. Keyword counts such as "event-b" (26,192) are dominated by noise and are not usable.

#### Z notation (ISO/IEC 13568)
- **C1/C2:** The Community Z Tools (CZT) framework parses, type-checks, transforms, animates and prints "ISO Standard Z conforming specifications in LaTeX, Unicode and XML formats". It supports Z, Object-Z and Circus. Its animator ZLive "supports only a restricted subset of Z". The CZT Eclipse IDE offers "verification condition generation, Z/EVES theorem prover integration" [V] — [CZT README (repo last push 2024-11-28)](https://github.com/community-z-users/czt)
- **C4:** CZT's last push was 2024-11-28 and it has 9 stars. Distribution is via SourceForge, and JRE 6+ is stated (old) [V] — [GitHub search API, 2026-12-05](https://api.github.com/search/repositories?q=repo:community-z-users/czt%20czt); [CZT README](https://github.com/community-z-users/czt)
- **C4:** ProB, which is actively maintained (see B below), lists Z among its supported formalisms for animation and model checking, alongside B, Event-B, CSP-M and TLA+ [V] — [ProB2-UI README](https://github.com/hhu-stups/prob2_ui)
- **C3 (LLM):**
  - A case study, "Trust the Spec, Not the Code" (arXiv 2609.07365, Sept 2026), formalises an online-banking system in Z, including an experiment where an AI proposes the Z interfaces. The authors state that proofs and runtime checks live at the specification level and "do not establish that the generated code refines the specification". It is a case study, not a controlled experiment [S] — [arXiv 2609.07365](https://arxiv.org/pdf/2609.07365)
  - "Development of an Intelligent Program Translator" (academia.edu, undated in the snippet) tests LLM translation between Z and Python on 164 HumanEval tasks, using three code models and three prompt strategies. The models are not named in the snippet [S] — [academia.edu](https://www.academia.edu/164676514/Development_of_an_Intelligent_Program_Translator)
- **C6:** Historic industrial uses of Z are documented in the 2009 ACM Computing Surveys "Formal methods: practice and experience" (Woodcock, Larsen, Bicarregui, Fitzgerald): IBM CICS re-specification (1980s–90s), Mondex electronic purse, and Tokeneer ID Station (Praxis/Altran for the NSA, Z + SPARK, 2003) [BK] — [doi:10.1145/1592434.1592436](https://doi.org/10.1145/1592434.1592436). **Outdated:** these cases are pre-2010. No 2020s industrial Z project was found in this session.
- **C7:** Z's canonical machine-readable form is LaTeX markup (`file.tex`), with Unicode and XML as alternatives [V] — [CZT README](https://github.com/community-z-users/czt)

#### Classical B (Atelier B, ProB)
- **C1/C2:** Development is stepwise: *"You start with a mathematical machine (`.mch`), refine it in refinement steps (`.ref`), and finally end with an implementation (`.imp`), which can be transpiled into an executable programming language (such as C, ADA, or Rust)."* The B Language Reference Manual is published by CLEARSY on atelierb.eu (2023-10 upload) [V] — [linguist PR #7651 (2025-10-29)](https://github.com/github-linguist/linguist/pull/7651)
- **C4/C6:** The CLEARSY Safety Platform (CSSP) is described as follows [V] — [CSSP Programming Handbook, v2 Feb 2020; repo pushed 2026-01-16](https://github.com/CLEARSY/CSSP-Programming-Handbook):
  - "The B formal method is at the core of the software development process. Mathematical proof ensures that the software complies with its specification … while avoiding unit testing and integration testing."
  - It is SIL4-ready, with redundant code generation (2oo2 hardware, 4oo4 software).
  - Atelier B is "an IDE supporting the B method … and Event-B for system-level analysis".
- **C4:** ProB is the open-source animator, constraint solver and model checker for B, Event-B, Z, TLA+ and CSP-M, under EPL-2.0 [V] — [ProB2-UI README](https://github.com/hhu-stups/prob2_ui); [ProB Java API (EPL-2.0), pushed 2026-11-13](https://github.com/hhu-stups/prob2_kernel). The release history shows active development [V] — [ProB2-UI release history](https://github.com/hhu-stups/prob2_ui/blob/master/doc/prob2ui_release_history.md):
  - **ProB2-UI 1.4.0 (2026-09-29)**, built on ProB core 1.16.1.
  - 1.3.1 (2026-01-22).
  - 1.3.0 (2025-07-30).
  - 1.4.0 adds a certified railML→B import, a sequent-prover mode for Rodin proof obligations, and SimB simulation.
  - Earlier releases added MC/DC test-case generation, trace replay, LTL/CTL model checking, and TLC model checking for B.
- **C3:** Low public-code presence, per the Linguist PR quote above [V]. The B-Method/ChatGPT student study is covered under Key Question 2.
- **C6:**
  - The Paris Métro Line 14 (Météor, 1998) driverless system was developed in B (Behm et al., FM'99) [BK] — [doi:10.1007/3-540-48119-2_22](https://doi.org/10.1007/3-540-48119-2_22)
  - "Applying a Formal Method in Industry: a 25-Year Trajectory" (arXiv 2005.07190, 2020) is an industrial experience report on B and Event-B. Its content was not read [S/V-link] — [arXiv 2005.07190](https://arxiv.org/abs/2005.07190) (linked from [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b))
- **C6 (standards):** CENELEC EN 50128:2011+A2:2020 and IEC 62279:2015 describe the B method in informative Annex D.28.9. The successor EN 50716:2023 "retains the B method" [V-secondary] — [awesome-event-b, Standards section (2026-08)](https://github.com/eventb-rossi/awesome-event-b)

#### Event-B (Rodin)
- **C1/C2:** "Event-B is a formal method for system-level modelling and analysis. It uses set theory as a notation, refinement to relate models at different levels of abstraction, and mathematical proof to verify their consistency". Extensions exist for the mathematical language (Theory plug-in), records, decomposition and flows. Liveness needs extra proof rules (Hoang & Abrial, "Reasoning about Liveness Properties in Event-B") [V] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)
- **C4:**
  - Rodin core is maintained by Systerel: `systerel/RodinCore` was pushed 2026-07-26 [V] — [GitHub search API](https://api.github.com/search/repositories?q=repo:systerel/RodinCore)
  - A 2026 community bundle ships Rodin **3.10** with SMT solvers (Z3, veriT, CVC3/4), parallel proving and ProB [V] — [eventb-rossi/Rodin-Bundle (pushed 2026-11-19)](https://github.com/eventb-rossi/Rodin-Bundle)
- **C4/C7:**
  - Rodin stores models as XML (`.buc`/`.bum`).
  - "Rossi" (2026) is a Rust toolchain that adds a plain-text `.eventb` syntax round-tripping with Rodin XML, a type checker, a proof checker, a CLI with JSON/SARIF output, an LSP and a VS Code extension.
  - It accepts both Unicode and ASCII operators [V] — [eventb-rossi/rossi README (pushed 2026-11-27)](https://github.com/eventb-rossi/rossi)
- **C5:**
  - Code generation exists: Tasking Event-B (Ada/Java/C) and EB2ALL (C/C++/Java/C#) [V-secondary] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)
  - ProB test-case generation "supports Event-B models" [V] — [ProB2-UI release history v1.2.0 (2023-06-22)](https://github.com/hhu-stups/prob2_ui/blob/master/doc/prob2ui_release_history.md)
- **C6:**
  - The EU DEPLOY project (industrial pilots; 60+ case studies archived) used Event-B [V-secondary] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)
  - ISP RAS (Russia) uses Event-B security-policy models in the AstraVer toolset for Astra Linux certification. Russian standard GOST R 59453.2-2021 recommends Event-B and names Rodin as an example tool [V-secondary] — same source.
  - Hybrid ERTMS/ETCS Level 3 (ABZ 2018 case study) and openETCS Event-B models exist [V-secondary] — same source.
- **C6 (Japan):** The awesome-event-b list cites "an IPA case-study report [that] separately documents Event-B and Rodin use in Japan" [V-secondary; report itself not readable here] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b) → [IPA report PDF](https://www.ipa.go.jp/archive/files/000004620.pdf). NII has a Rodin plug-in, "SliceAndMerge" (`trarse-nii/SliceAndMerge`, pushed 2025-04-04) [V] — [GitHub](https://github.com/trarse-nii/SliceAndMerge)

#### VDM (VDM-SL, VDM++, VDM-RT)
- **C1/C2:** Per the official method page [V] — [Overture "The Vienna Development Method" page source](https://github.com/overturetool/overturetool.github.io/blob/master/method/index.md):
  - VDM-SL describes data with abstract types (sets, sequences, mappings) constrained by **data-type invariants**.
  - Operations "can be defined implicitly by preconditions and postconditions … or explicitly".
  - There are "no predetermined maximum representable numbers", a deliberate abstraction.
  - VDM++ adds OO structuring and "permits direct modeling of concurrency".
  - VDM-SL semantics are "given mathematically in an ISO Standard". This is ISO/IEC 13817-1:1996 [BK for the number].
  - The 24th Overture Workshop CFP covers VDM-RT, real-time and cyber-physical systems, and digital twins [V] — [24th workshop page](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)
- **C4:** VDMJ (GPL-3.0) "includes a parser, a type checker, an interpreter (with arbitrary precision arithmetic), a debugger, a proof obligation generator and a combinatorial test generator with coverage recording, as well as JUnit support". It supports all three dialects, Japanese characters, and source in plain text, LaTeX or docx, and it provides LSP/DAP [V] — [nickbattle/vdmj README (pushed 2026-12-03; version 4.8.0-SNAPSHOT)](https://github.com/nickbattle/vdmj). The README carries a Fujitsu logo; the developer Nick Battle is listed under Fujitsu Services [V] — [Overture users table](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md)
- **C4:** VDM-VSCode 2.0.0 (with VDMJ 4.7.0) [V] — [vdm-vscode README & CHANGELOG (pushed 2026-11-26)](https://github.com/overturetool/vdm-vscode):
  - Syntax and type checking.
  - Proof-obligation generation with integrated QuickCheck that searches for counterexamples.
  - Combinatorial testing.
  - **Java code generation**.
  - Coverage reports.
  - Debugging.
  - Translation to LaTeX/Word.
- **C4:**
  - The older Eclipse-based Overture IDE was last pushed 2025-11-26 [V] — [overturetool/overture](https://github.com/overturetool/overture)
  - VDMTools (formerly CSK/SCSK, Japan) is now open source under GPLv3; its last push was 2022-03-30 [V] — [vdmtools/vdmtools](https://github.com/vdmtools/vdmtools); [Overture VDMTools page](https://github.com/overturetool/overturetool.github.io/blob/master/publications/books/vdmtools.md)
  - ViennaTalk (Japanese, Tomohiro Oda, SRA; MIT licence; Pharo 14) is a live VDM-SL IDE, pushed 2026-12-03 [V] — [tomooda/ViennaTalk](https://github.com/tomooda/ViennaTalk)
- **C4 research activity:**
  - 22nd Overture Workshop (2024-09-10, Milan): QuickCheck for VDM, vdm2dafny, specification slicing, Cilium policies.
  - 23rd (2025-06-11, Aarhus): operation proof-obligation generation, mutation testing for VDM-SL in ViennaTalk, a medical-device (CANDO3 optrode) model proven in Isabelle/HOL.
  - 24th (**2026-05-18, NII Tokyo**, co-located with FM 2026): trace-based execution-level observability of VDM-SL, further operation POG; keynote by Keijiro Araki.

  [V] — [Overture workshop pages](https://github.com/overturetool/overturetool.github.io/tree/master/_workshops)
- **C6:**
  - The Overture "users" table lists Komatsu Ltd, SCSK Corporation, Designers' Den Corp, Software Research Associates and NII (Japan), plus Fujitsu Services (UK), Terma and Bang & Olufsen (DK), ESA/ESTEC (NL) and Airservices Australia [V; the table is undated and may be outdated] — [Overture community page](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md)
  - **Sony FeliCa:** Taro Kurita gave Overture talks "The new generation of FeliCa chip development" (7th workshop, 2009-11-02) and "Advance in VDM Application to Development of Mobile FeliCa IC Chip Firmware — Toward Readable VDM Specification for Reliable System and Good Relationships" (13th workshop invited talk, 2015-06-23) [V] — [7th workshop page](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/7th-Overture-Workshop.md); [overtureweb.bib entry Kurita15](https://github.com/overturetool/overturetool.github.io/blob/master/publications/overtureweb.bib)
  - The original FeliCa paper is Kurita, Chiba, Nakatsugawa, "Application of a Formal Specification Language in the Development of the 'Mobile FeliCa' IC Chip Firmware for Embedding in Mobile Phone", FM 2008 (LNCS 5014) [BK] — [doi:10.1007/978-3-540-68237-0_31](https://doi.org/10.1007/978-3-540-68237-0_31)
  - Overture net-meeting minutes (c. 2008) list "Recent industrial Applications of VDM in Japan" (Larsen & Fitzgerald, BCS-FACS FMI) and an ACM Computing Surveys industrial-FM paper (Woodcock et al. 2009) [V] — [Net-Meeting-24 minutes](https://github.com/overturetool/overturetool.github.io/blob/master/_netmeetings/Net-Meeting-24.md)
  - The CSK "TradeOne" securities back-office system is a further Japanese VDM++ case described in Woodcock et al. 2009 [BK] — [doi:10.1145/1592434.1592436](https://doi.org/10.1145/1592434.1592436)
- **C3:** No LLM study specific to VDM was found. The Overture site source has no LLM, ChatGPT or GPT mentions except the 24th workshop CFP line "Papers relating more widely to AI/LLMs and application to VDM", and that workshop's programme contains no LLM paper [V] — [24th workshop page](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)

#### Abstract State Machines (ASMETA / AsmetaL)
- **C4:** The ASMETA toolset [V] — [ASMETA toolset page source](https://github.com/asmeta/asmeta.github.io/blob/master/src/toolset/index.page); [asmeta/asmeta (EPL-2.0, pushed 2026-12-04; Eclipse bundle dated 2026-03)](https://github.com/asmeta/asmeta):
  - AsmetaL editor and parser.
  - AsmetaS simulator.
  - AsmetaV scenario validator.
  - AsmetaA animator.
  - AsmetaSMV model checker (via NuSMV).
  - AsmetaMA model advisor.
  - AsmetaRefProver (refinement correctness).
  - Asm2SMT (Yices).
  - Asm2C++ code generator.
  - ATGT abstract test generator.
- **C1/C2:** ASMETA handles **nondeterministic** ASMs. Paper titles include "test generation and runtime monitoring when an ASM is nondeterministic" (2013) and "Eliminating flakiness: deterministic control for validating nondeterministic Asmeta specifications" (2025) [V] — [ASMETA papers page source (updated 2026-12-03)](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page)
- **C5:**
  - ATGT generates tests via NuSMV, for finite domains only, or randomly via the simulator.
  - Asm2C++ generates C++ (Arduino; NFM 2017) and BDD C++ tests from scenarios (2018).
  - Validation of the ASM→C++ transformation appeared at ICTSS 2018.
  - "AsmetaComp: a Tool for Runtime Contract Checking with I/O Abstract State Machines" (FORTE 2026).
  - Models@run.time is used for safety enforcement of simulated autonomous highway driving (2025).

  [V] — [ATGT page](https://github.com/asmeta/asmeta.github.io/blob/master/src/toolset/atgt.page); [Asm2C++ page](https://github.com/asmeta/asmeta.github.io/blob/master/src/toolset/asm2c++.page); [papers page](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page)
- **C6:**
  - Applications are medical software (hemodialysis machine, "Integrating formal methods into medical software development: The ASM approach", SCP 2017), smart-contract vulnerability detection (2025) and autonomous driving (2025). These are academic case studies [V] — [papers page](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page)
  - Historic industrial ASM use: Microsoft's AsmL and Spec Explorer, used for model-based testing of Windows protocol documentation (Grieskamp et al., STVR 2011) [BK] — [doi:10.1002/stvr.427](https://doi.org/10.1002/stvr.427). **Outdated / different toolchain.**
- **C3:** Three 2026 LLM papers from the Bergamo group are covered under Key Question 2 [V/S].

#### Alloy (Alloy 6)
- **C1/C2:**
  - Alloy 6 adds `var` (mutable signatures and fields), the primed next-state operator, and **linear-time temporal logic with past** (`always`, `eventually`, `after`, `until`, `releases`, `since`, …).
  - Instances are lasso traces.
  - Analysis is bounded by scopes and `steps`. **Complete (unbounded-time) model checking** is available through NuSMV or nuXmv, installed by the user.

  [V] — [Alloy 6 page source](https://github.com/AlloyTools/alloytools.github.io/blob/master/alloy6.md)
- **C4:**
  - Alloy 6 is a self-contained JAR (Java 17+) with the Kodkod/Pardinus model finder and SAT solvers (Sat4j, minisat, glucose, lingeling).
  - The latest listed release is **6.2.0**.
  - The repo was pushed 2026-06-11 and has 897 stars.
  - The code is "currently … under MIT license"; an Apache-2.0 text is marked "NOT VALID YET".

  [V] — [org.alloytools.alloy README & LICENSE](https://github.com/AlloyTools/org.alloytools.alloy); [download page source](https://github.com/AlloyTools/alloytools.github.io/blob/master/download.md)
- **C5:** The Alloy site lists testing work built on Alloy [V] — [Alloy case-studies page, "Testing and Automated Test Case Generation"](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md):
  - TestEra ("testing Java programs using alloy specifications", ASE 2011).
  - Korat (SIGSOFT Impact Award 2012).
  - Model-based conformance testing for Android (2012).
  - Test generation from bounded algebraic specifications using Alloy (2011).
  - "A 5-step hunt for faults in Java implementations of algebraic specifications" (2013).
  - Systematic testing of database engines (2010–11).

  Most entries date from 2009–2015: **older research tools**.
- **C6:** The case-study list includes "How Amazon Web Services uses formal methods" (Newcombe et al., CACM 2015; mainly about TLA+), Pamela Zave's (AT&T) Chord analyses (2009–2015) and railway station analysis (2010). Teaching dominates: the courses page lists about 14 university courses, including Brown's "Logic for Systems" 2014–2023 [V] — [case-studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md); [courses](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/courses.md)
- **C3:** This is the strongest corpus presence of the family; see the cross-cutting findings above and Key Question 2 for LLM numbers.

#### Algebraic languages: OBJ / CafeOBJ, Maude, CASL (Hets)
- **C1/C2 (CafeOBJ):** CafeOBJ is "a new generation algebraic specification and programming language… direct successor of OBJ". It has mix-fix syntax, subsorts, parameterised modules and views, "rewriting logic and hidden algebra" [V] — [CafeOBJ README](https://github.com/CafeOBJ/cafeobj)
- **C4 (CafeOBJ):** The README states **version 1.6.0, 2020-01-20**. The repo was pushed 2024-11-18 and has 43 stars. It is implemented in Common Lisp (SBCL, CLISP or Allegro) [V] — [CafeOBJ README](https://github.com/CafeOBJ/cafeobj); [GitHub search API](https://api.github.com/search/repositories?q=repo:CafeOBJ/cafeobj). Maintenance activity is low.
- **C1/C4 (Maude):** Maude is a "high-performance reflective language … supporting both equational and rewriting logic specification", "influenced in important ways by OBJ3". Rewriting logic "can naturally deal with state and with concurrent computations". Version 3.5/3.5.1 adds `LTL+`/`MODEL-CHECKER+` witnesses. Copyright SRI 1997–2026; repo pushed 2026-12-05; GPL-2.0 [V] — [maude-lang/Maude README](https://github.com/maude-lang/Maude)
- **C1/C4 (CASL):** Hets supports CASL (FOL), HasCASL (HOL), CspCASL, CoCASL and ModalCASL, with provers (SPASS, Vampire, Isabelle, Leo-II and others) and OMG DOL structuring. Hets was last pushed 2025-10-07 (GPL-2.0) [V] — [spechub/Hets README](https://github.com/spechub/Hets); [GitHub search API](https://api.github.com/search/repositories?q=repo:spechub/Hets)
- **C3:** There is no Linguist entry for CafeOBJ, CASL or Maude. GitHub has 5 repos tagged `topic:cafeobj` and 29 repos mentioning CafeOBJ in name or description [V] — [GitHub search API, 2026-12-05](https://api.github.com/search/repositories?q=topic:cafeobj). No LLM study of CafeOBJ, Maude or CASL was found.
- **C6:** No industrial use of CafeOBJ or CASL was found in this session (see Gaps).

#### Cross-cutting note on LLM spec behaviour (outside this family, low-confidence)
- An unreviewed GitHub benchmark (Lean, Dafny and TLA+ specs written by Claude Opus 4.6–4.8) reports three things. Specs "verify only ~47% of the time versus ~85% of test suites". Models "almost never use existential or disjunctive structure to encode genuine nondeterminism (~4.5%)". Supplying a verified domain library raises the correct-spec rate by up to +67 pp. This is relevant to C2 (underspecification) whatever the language [V, non-peer-reviewed] — [ashwinraghav/spec-vs-test-benchmark (2026-07-08)](https://github.com/ashwinraghav/spec-vs-test-benchmark)

### Inferences
**Summary rating table.** These ratings are the researcher's *opinion*, derived from the evidence above. ◎ = strong, ○ = adequate, △ = weak or partial, × = absent. They are relative within this family.

| Language | C1 Generality | C2 Spec features | C3 LLM presence/perf. | C4 Checking tools (2026) | C5 Testing implementations | C6 Industry | C7 Readability/learning |
|---|---|---|---|---|---|---|---|
| Z | ○ any discrete system; no native concurrency/time (needs Object-Z/Circus) | ○ schemas, pre/post, invariants, relations, refinement; no temporal | △ no Linguist label; LaTeX markup; only case-study LLM work | △ CZT dormant since 2024-11; ProB supports Z | △ no maintained test tool verified | ○ CICS/Mondex/Tokeneer, ISO std, but pre-2010 | △ dense maths, LaTeX source |
| Classical B | ○ general for software components; no liveness | ○ invariants, pre, refinement to code; no temporal | △ Linguist only since 2026-01, few public files; student study negative | ◎ Atelier B (industrial), ProB 1.4.0 (2026-09) | ○ correct-by-construction code generation; ProB MC/DC tests & trace replay | ◎ railway SIL4 (Météor, CLEARSY), EN 50128/IEC 62279 | △ maths notation, proof-heavy |
| Event-B | ○ system-level discrete events; liveness needs extra rules | ○ invariants, refinement, nondeterministic events; weak temporal | △ no Linguist label, XML storage; but GPT-5 agent with tool loop reached 97.9% PO discharge | ◎ Rodin 3.10 (Systerel), SMT, ProB, Rossi CLI/LSP 2026 | ○ ProB test generation, EB2ALL/Tasking code generation | ○ DEPLOY, Astra Linux/GOST, railway, IPA Japan report | △ Unicode maths, proof-centric |
| VDM (SL/++/RT) | ◎ SL + OO/concurrency (++) + real-time/distributed (RT) | ○ implicit pre/post, invariants, abstract types; no temporal logic | △ no Linguist label, no LLM study found | ◎ VDMJ/VS Code (Dec 2026), POG + QuickCheck, interpreter | ○ combinatorial tests, VDMJUnit, Java codegen, mutation testing | ○ FeliCa (Sony), TradeOne, Komatsu/SCSK/Fujitsu listed | ○ ASCII, programming-like syntax |
| ASM (ASMETA) | ◎ operational, any algorithm; nondeterminism supported | ○ state + nondeterminism + CTL/LTL properties; less declarative | △ no Linguist label; 2026 LLM case studies, no numbers found | ○ active (Dec 2026) but one academic group | ◎ ATGT, Asm2C++ + BDD tests, runtime contract checking (AsmetaComp 2026) | △ medical/automotive case studies; Spec Explorer historic | ○ pseudo-code-like rules |
| Alloy 6 | ○ general relational + LTL; bounded integers/scopes | ◎ declarative relations, quantifiers, nondeterminism, LTL with past | ○ Linguist/Stack v1+v2 labelled; 1,384 repos; multi-model LLM benchmark | ◎ Alloy 6.2, SAT + NuSMV/nuXmv, active | ○ TestEra/Korat lineage, but mostly 2009–2015 research | △ AWS mention, AT&T Chord; mostly academic/teaching | ○ ASCII, OO-like, widely taught |
| CafeOBJ / OBJ | ○ algebraic/rewriting logic general; state indirect | △ ADTs, behavioural specs; weak pre/post/state idioms | × tiny presence, no LLM study | △ last release 2020 | △ algebraic-spec testing of Java exists (research) | × none found | △ algebraic/proof-score style |
| Maude (OBJ family, added) | ○ rewriting logic as semantic framework, concurrency | ○ executable specs, LTL model checker | △ no Linguist label | ◎ active (3.5.x, Dec 2026) | △ no implementation-conformance tooling found | △ not established in this session | △ |
| CASL (Hets) | ○ FOL + extensions (CspCASL, HasCASL) | ○ declarative axioms; no native state | × no LLM study, no corpus label | △ Hets last push 2025-10 | × none found | × none found | △ |

- Only Alloy (and TLA+, outside this family) is a labelled language in the corpora of open code LLMs (The Stack v1/v2). VDM, Event-B, Z, ASM and algebraic specs therefore likely reach LLM training mainly as unlabelled text: papers, textbooks, LaTeX. This is an inference from the labelling mechanism; the actual token counts are unknown.
- B's own community states its files are rarely public ("too academic or too corporate"). Industrial maturity and LLM-corpus presence therefore pull in opposite directions for B.
- The plain-text, programming-like syntaxes (VDM ASCII, AsmetaL, Alloy) are probably easier for LLMs to emit than LaTeX-encoded Z or XML-stored Rodin Event-B. Rossi's `.eventb` text format (2026) partly removes the Event-B obstacle. This is an inference, not measured.

### Gaps
- Token- or file-level counts per language in The Stack v2 or other LLM corpora (e.g. bytes of `.als`, `.vdmsl`, `.vdmpp`, `.mch`) could not be retrieved: huggingface.co was blocked and GitHub code search needs authentication.
- Atelier B's current version, licence terms (community vs. commercial) and 2025–2026 release cadence were not verifiable (atelierb.eu blocked).
- Rodin 3.10's release date and Event-B wiki content were not verifiable (event-b.org, sourceforge blocked).
- The Fastest / Test Template Framework tool for Z test generation (Cristiá et al.) could not be located or verified.
- FeliCa quantitative details (spec size, number of test cases derived from VDM++, defect data) are not verified here. They are in Kurita et al. FM 2008 and Woodcock et al. 2009 [BK].
- Industrial use of CafeOBJ (Japan) or CASL was not found. This may be a true absence or a search limitation; no web search was possible.
- Expert surveys (Garavel, ter Beek et al., "The 2020 Expert Survey on Formal Methods", FMICS 2020 [BK] [doi:10.1007/978-3-030-58298-2_1](https://doi.org/10.1007/978-3-030-58298-2_1); ter Beek et al., railway formal-methods mapping study, ACM CSUR 2022 [BK]) were not read. Their per-language adoption figures are missing from these notes.

## Key Question 1: Which of these languages are actively maintained and used in industry as of 2026, and where?

### Takeaway
Actively maintained as of late 2026 (commits in the last ~3 months): VDM (VDMJ, VDM-VSCode, ViennaTalk), Event-B (RodinCore by Systerel, Rossi toolchain), B (ProB2-UI 1.4.0), ASMETA, and Maude.
- **Alloy:** active, last push June 2026.
- **Lagging:** CASL/Hets (Oct 2025), the Eclipse Overture IDE (Nov 2025), and CafeOBJ (last push Nov 2024; last release 2020).
- **Effectively dormant (open-source tooling):** Z, whose CZT was last pushed Nov 2024.

Industrial use with verified current evidence is clearest for B (CLEARSY's SIL4 railway platform) and Event-B (Systerel, ISP RAS / Astra Linux, Russian GOST standard). VDM's Japanese industrial use (Sony FeliCa, SCSK, Komatsu) is documented but mostly historical (2008–2015).

### Cited Findings
- Repository last-push dates (GitHub search API, 2026-12-05) [V] — [GitHub search API](https://api.github.com/search/repositories?q=repo:nickbattle/vdmj):

  | Repository | Last push | Notes |
  |---|---|---|
  | nickbattle/vdmj | 2026-12-03 | GPL-3.0 |
  | overturetool/vdm-vscode | 2026-11-26 | |
  | overturetool/overture | 2025-11-26 | |
  | AlloyTools/org.alloytools.alloy | 2026-06-11 | 897 stars |
  | asmeta/asmeta | 2026-12-04 | EPL-2.0 |
  | hhu-stups/prob2_kernel | 2026-11-13 | |
  | systerel/RodinCore | 2026-07-26 | |
  | spechub/Hets | 2025-10-07 | |
  | maude-lang/Maude | 2026-12-05 | |
  | CafeOBJ/cafeobj | 2024-11-18 | |
  | community-z-users/czt | 2024-11-28 | |
  | vdmtools/vdmtools | 2022-03-30 | |
  | tomooda/ViennaTalk | 2026-12-03 | |
  | eventb-rossi/rossi | 2026-11-27 (last commit) | |
- ProB2-UI release dates: 1.4.0 (2026-09-29, ProB core 1.16.1), 1.3.1 (2026-01-22), 1.3.0 (2025-07-30) [V] — [release history](https://github.com/hhu-stups/prob2_ui/blob/master/doc/prob2ui_release_history.md)
- Community events in 2026: the Overture Workshop (2026-05-18, NII Tokyo, co-located with FM 2026). ABZ 2026, the 12th International Conference on Rigorous State-Based Methods, took place in Tokyo on 18–20 May 2026 [V] — [24th Overture workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md); [ASMETA papers page](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page)
- Industry (B): the CLEARSY Safety Platform builds SIL4-ready railway and industrial controllers with B and Atelier B [V] — [CSSP handbook](https://github.com/CLEARSY/CSSP-Programming-Handbook). B is also named in the EN 50128/IEC 62279 annex [V-secondary] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)
- Industry (Event-B) [V-secondary] — [awesome-event-b, "Industrial Use" & "Standards"](https://github.com/eventb-rossi/awesome-event-b):
  - Systerel ("leading Rodin platform development and formal verification services").
  - ClearSy.
  - ISP RAS AstraVer (Astra Linux).
  - openETCS.
  - Russian GOST R 59453.2-2021, which recommends Event-B and Rodin.
  - China's GB/T 28808-2021 includes the Event B description.
  - The Japanese NITE railway accreditation scope includes IEC 62279:2015.
- Industry (VDM): the Overture users list (undated) names Japanese companies Komatsu Ltd, SCSK Corporation, Designers' Den Corp and Software Research Associates [V] — [Overture community page](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md). FeliCa talks were given in 2009 and 2015 [V] — [7th workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/7th-Overture-Workshop.md), [bib](https://github.com/overturetool/overturetool.github.io/blob/master/publications/overtureweb.bib)
- Industry (Alloy): the AWS CACM 2015 paper and AT&T (Zave) Chord work are listed on the Alloy site [V] — [case-studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)
- Industry (Z): IBM CICS, Mondex and Tokeneer [BK] — [Woodcock et al. 2009](https://doi.org/10.1145/1592434.1592436). These are outdated (pre-2010).

### Inferences
- "Active maintenance" and "industrial use" do not coincide.
  - VDM and ASMETA have the most active open tooling in late 2026, but their verified industrial cases are older (VDM) or academic (ASMETA).
  - B and Event-B have the strongest current industrial footprint. In B's case it is concentrated in railway, around a few French firms (CLEARSY, Systerel).
- Japan stands out for VDM (FeliCa, SCSK/VDMTools, ViennaTalk, NII) and for hosting the 2026 FM, ABZ and Overture events. Japanese Event-B and B industrial use is attested only indirectly (the IPA report, railway accreditation scope).

### Gaps
- The IPA report (ipa.go.jp/archive/files/000004620.pdf) could not be read, so the named Japanese companies and projects using Event-B/Rodin are unknown.
- No source was found on Japanese use of classical B (e.g. by railway signalling vendors) or of CafeOBJ in industry.
- The 2026 Atelier B release and its user base are unverified.
- Whether the Overture users list is current is unknown; it has no date.

## Key Question 2: Is there published evidence of LLMs generating these languages successfully (or failing), with numbers?

### Takeaway
Quantitative evidence exists for **Alloy** (repair of 1,9xx defective specs, several GPT models) and **Event-B** (an FSE 2026 GPT-5 agent synthesising models from requirements; 27 systems). Each source gives the following.

- **Alloy (repair, from the authors' artifact data):**
  - GPT-4-class models repaired 39–74% of 38 ARepair bugs and about 49–58% of the Alloy4Fun subset tested.
  - GPT-3.5-Turbo repaired only 8–15% of 1,935 Alloy4Fun specs.
- **Event-B (synthesis):**
  - Raw LLM synthesis discharged 79% of proof obligations but fulfilled only 40% of requirements.
  - The full tool-in-the-loop agent reached 97.9% PO discharge and 93.8% requirement fulfilment.
- **ASMETA and Z:** only qualitative 2026 case studies.
- **Classical B:** one negative student study (ChatGPT did not significantly help).
- **VDM, CafeOBJ and CASL:** no LLM study was found.

### Cited Findings
- **Alloy – repair benchmark (Alhanahnah, Hasan, Bagheri et al.):**
  - The study evaluates a dual-agent (Repair Agent + Prompt Agent) LLM pipeline.
  - It uses **1,974 defective Alloy specifications** from ARepair and Alloy4Fun.
  - It is arXiv 2404.11050 (2024), later published in *Empirical Software Engineering* 30(5), 2025.

  [S] — [arXiv 2404.11050](https://arxiv.org/abs/2404.11050). The artifact repo README links the paper as arXiv 2405.20455 [V] — [AlloySpecRepair README](https://github.com/Mohannadcse/AlloySpecRepair)
- **Alloy – numbers computed from the authors' artifact files.** The source is `Results/RepairResults/*/consolidated_ANALYSIS.csv`, with "fixed" versus "reached max iteration". Models were identified from the run logs, and each model has three settings, one per feedback level: No-, Generic- and Auto-Feedback. The order of the levels within each triple was not confirmed [V] — [AlloySpecRepair results](https://github.com/Mohannadcse/AlloySpecRepair/tree/main/Results/RepairResults):
  - **ARepair benchmark (38 specs):**
    - GPT-4: 15, 16, 22 fixed (39%, 42%, 58%).
    - GPT-4-Turbo: 17, 19, 28 (45%, 50%, 74%).
    - GPT-4o: settings 7–8, with setting 9 presumed: 24, 27, 28 (63%, 71%, 74%).
    - GPT-3.5-Turbo: 4, 6, 18 (11%, 16%, 47%).
  - **Alloy4Fun benchmark:**
    - GPT-3.5-Turbo on 1,935 specs: 156, 232, 280 fixed (8.1%, 12.0%, 14.5%).
    - GPT-4-family on a ~353–357-spec subset (logs reference both "gpt-4o" and "GPT4"): 176/357 (49.3%), 206/353 (58.4%), 201/357 (56.3%).
  - The median number of iterations per successful fix ranged from 1 to 4 across settings.
  - With GPT-4o on ARepair, 20 of 24 and 19 of 27 fixes were recorded as "zero iterations", i.e. fixed on the first response.
- **Alloy – earlier ChatGPT study** (Hasan & Bagheri, arXiv 2310.12425, 2023): "while ChatGPT falls short in comparison to existing techniques, it was able to successfully repair bugs that no other technique could". The baselines were ARepair, BeAFix, ATR and ICEBAR [S] — [arXiv 2310.12425](https://arxiv.org/pdf/2310.12425.pdf)
- **Alloy – DSN 2025** ("Towards More Dependable Specifications", Hasan, Alhanahnah et al.): "first comprehensive empirical evaluation comparing traditional systematic repair techniques with … LLM-based approaches across two established benchmarks". The numbers were not retrieved [S] — [DSN 2025 PDF](https://cse.unl.edu/~hbagheri/publications/2025DSN.pdf)
- **Event-B – Event-B Agent (FSE 2026, arXiv 2605.17475).**
  - Method: it generates an Event-B model from natural-language requirements and iteratively repairs and refines it using Rodin proof feedback. A JSON schema encodes the Event-B grammar to prevent ill-formed output. The benchmark has **27 systems averaging 182.41 proof obligations** [S] — [arXiv 2605.17475](https://arxiv.org/pdf/2605.17475)
  - Artifact [V] — [HongshuW/EventB_Agent, RQ1.xlsx & RQ1RQ2.py (pushed 2026-11-26)](https://github.com/HongshuW/EventB_Agent):
    - The datasets are 17 "JRA" sequential-program models, 4 "classic" and 6 textbook (Abrial) models.
    - Run folders are named `*_gpt5`, i.e. GPT-5.
    - The metrics are PDR = discharged/total POs, RC = covered/total requirements, RF = fulfilled/total requirements.
    - Overall results:

    | Approach | PDR | RC | RF |
    |---|---|---|---|
    | "LLM Synthesis + SMT proof fixing" | 0.7925 | 0.5303 | 0.4026 |
    | Cursor Agent | 0.9007 | 0.8928 | 0.6886 |
    | PAT Agent | 0.9556 | 0.9205 | 0.7578 |
    | **Event-B Agent** | **0.9786** | **0.9713** | **0.9379** |

    - Ablation: without refinement and without repair strategy, RF = 0.7701.
- **Event-B – repair (ASE 2025 workshop, ASYDE).** The authors mutated correct Event-B models, gave the LLM the prover feedback, and report their prompts are "effective in allowing LLMs to repair faulty Event-B models". The numbers were not retrieved [S] — [ASE 2025 ASYDE paper page](https://conf.researchr.org/details/ase-2025/asyde-2025-papers/3/On-Effectiveness-of-Formal-Model-Repair-by-Large-Language-Models); [PDF](https://tsingpig.github.io/files/ASE%202025%20papers/ASE%202025/pdfs/ASEW2025-pvb85GFXPvzwDObiRFzW6/850300a121/850300a121.pdf)
- **Classical B – student study** ("Do AI assistants help students write formal specifications? A study with ChatGPT and the B-Method", arXiv 2502.07789, 2025): "the AI did not significantly improve the students' ability to write correct formal specifications" [S] — [arXiv 2502.07789](https://arxiv.org/abs/2502.07789); [Warwick project page](https://warwick.ac.uk/fac/cross_fac/eduport/edufund/projects/yang/projects/do-ai-assistants-help-students-write-formal-specifications-a-study-with-chatgpt-and-the-b-method/)
- **ASMETA – 2026 papers (Bombarda, Bonfanti, Gargantini, Pellegrinelli)** [V titles/venues] — [ASMETA papers page](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page):
  - "Can Large Language Models Support Modeling Systems with ASMETA? A Case Study with a Planetary Rover" (ABZ 2026; arXiv 2603.15375).
  - "Can LLM Support Formal Requirements Engineers in ASMETA?" (RE×AI workshop at NFM 2026).
  - "Formalizing and validating properties in Asmeta with Large Language Models" (VERIFAI-2026).
  - Search summaries describe the work as preliminary and list the open issues as "misunderstandings of ASM semantics and incomplete behavioral coverage". LLM help "works best when the interaction is organized as a closed loop between requirements, formal artifacts, tool feedback". One paper translates EARS requirements into LTL/CTL properties [S] — [arXiv 2603.15375](https://arxiv.org/abs/2603.15375); [NFM 2026 workshop paper](https://nfm2026.github.io/workshop/Session%205_%20Paper%20Session/17_Can_LLM_Support_Formal_Requ.pdf)
- **Z:** see the case study (arXiv 2609.07365) and the Z↔Python HumanEval translation (164 tasks) under Key Question A. No success rates were retrieved [S].
- **VDM:** no LLM generation or repair study was found. The 24th Overture Workshop (May 2026) explicitly invited AI/LLM papers, but its programme has none [V] — [24th workshop page](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)
- **CafeOBJ / Maude / CASL:** no LLM study was found (GitHub repository searches for "llm" combined with each name returned nothing relevant, 2026-12-05) [V] — [GitHub search API](https://api.github.com/search/repositories?q=llm%20asmeta)
- **Miscellaneous Event-B + LLM:** an unreviewed hobby reimplementation of SAFECOMP 2024 work generates Event-B from SysML and uses an LLM only for HAZOP [V] — [anshuman-dev/formal-safety-llm-hazop](https://github.com/anshuman-dev/formal-safety-llm-hazop)

### Inferences
- In every positive result, LLMs succeed **with tool feedback in the loop**: Alloy Analyzer counterexamples, Rodin proof obligations, ASMETA simulation. Raw generation is markedly weaker. In Event-B, raw synthesis reached RF 0.40, against 0.94 with the agent. A language's value for AI generation therefore depends heavily on its fast, scriptable, headless checkers.
- On these benchmarks, newer and larger models help substantially: GPT-3.5 at 8–15% versus GPT-4-class at about 50–74% on Alloy repair. These numbers are 2023–2025 models, so current models may do better. **Flag:** the Alloy numbers are outdated relative to Dec 2026 models.
- Repair of a seeded bug (Alloy) and synthesis from requirements (Event-B) are different tasks. Neither directly measures "writing a correct full specification of a real system from scratch".

### Gaps
- No head-to-head comparison of LLM generation across Z, B, Event-B, VDM, ASM and Alloy on the same tasks was found.
- Full-text numbers for arXiv 2404.11050 (the paper's own headline figures), 2310.12425, DSN 2025, 2502.07789, 2603.15375 and the ASE 2025 Event-B repair paper could not be read (arxiv.org and researchr blocked).
- No VDM, CafeOBJ or CASL LLM evidence was found, and there are no Japanese-language LLM-with-VDM reports (e.g. SEA, JaSST, IPSJ). Web search was unavailable.

## Key Question 3: Which have tooling to check an implementation against the specification, not only to check the model itself?

### Takeaway
- **ASMETA** has the most verified, currently developed implementation-facing tooling:
  - model-checker and random test generation (ATGT);
  - C++ code generation plus BDD C++ test generation from scenarios (Asm2C++);
  - runtime contract checking of I/O ASMs (AsmetaComp, FORTE 2026);
  - models@run.time safety enforcement.
- **VDM** offers executable specs as oracles, combinatorial test generation, JUnit integration, Java code generation, coverage, and (2025) mutation testing. Industrially, the FeliCa project used VDM++ specs to drive firmware testing [BK].
- **B / Event-B** emphasise correct-by-construction code generation (B0→C/Ada/Rust; EB2ALL, Tasking Event-B) over testing third-party code. ProB adds MC/DC and constraint-based test-case generation and trace replay.
- **Alloy's** implementation-testing tools (TestEra, Korat lineage) are mostly 2010-era research.
- **Z** and the **algebraic languages** have no verified maintained conformance tooling.

### Cited Findings
- **ASMETA** [V] — [ATGT page](https://github.com/asmeta/asmeta.github.io/blob/master/src/toolset/atgt.page); [Asm2C++ page](https://github.com/asmeta/asmeta.github.io/blob/master/src/toolset/asm2c++.page); [papers page (2026-12-03)](https://github.com/asmeta/asmeta.github.io/blob/master/src/papers/index.page):
  - ATGT generates test cases from AsmetaL via NuSMV (finite domains only) or random simulation, exporting them as Avalla scenarios.
  - Asm2C++ generates C++ code (NFM 2017).
  - The ASM→C++ transformation is validated by tests (ICTSS 2018).
  - BDD C++ tests are generated from scenarios (IWCFS 2018).
  - "Combining Model-Based Testing and Runtime Monitoring for Program Testing" (2013).
  - AsmetaComp runtime contract checking (FORTE 2026).
  - Asmeta models@run.time for autonomous-driving safety enforcement (2025).
- **VDM** [V] — [VDMJ README](https://github.com/nickbattle/vdmj); [VDM-VSCode README/CHANGELOG](https://github.com/overturetool/vdm-vscode); [23rd workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/23rd-overture-workshop.md); [24th workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md):
  - VDMJ provides an interpreter usable as an executable oracle, a combinatorial test generator with coverage, JUnit support ("VDMJUnit"), "external libraries and remote control (tool integration)", and annotations.
  - VDM-VSCode adds Java code generation and QuickCheck counterexamples for proof obligations.
  - "Implementing Mutation Testing for VDM-SL in ViennaTalk" (23rd Overture Workshop, 2025-06).
  - "Trace-Based Execution-Level Observability of VDM-SL Specifications" (24th, 2026-05).
- **VDM / FeliCa:** the Mobile FeliCa firmware project used the executable VDM++ specification to validate the spec and generate test cases for the C firmware [BK] — [Kurita et al. FM 2008](https://doi.org/10.1007/978-3-540-68237-0_31)
- **B / ProB** [V] — [ProB2-UI release history](https://github.com/hhu-stups/prob2_ui/blob/master/doc/prob2ui_release_history.md); [linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651); [CSSP handbook](https://github.com/CLEARSY/CSSP-Programming-Handbook):
  - MC/DC test-case generation.
  - Test-case generation for Event-B (v1.2.0, 2023).
  - Trace files with "postcondition tests" per step (v1.2.0).
  - JSON trace replay and interactive trace replay (1.3.x, 2025–26).
  - B implementations "can be transpiled into … C, ADA, or Rust".
  - CLEARSY CSSP claims proof replaces unit and integration testing, using redundant code generation.
- **Event-B:** EB2ALL (C, C++, Java, C#) and Tasking Event-B (Ada, Java, C) code generation [V-secondary] — [awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)
- **Alloy:** TestEra (Java programs tested against Alloy specs), Korat, model-based conformance testing for Android (2012), and the Java-implementation fault hunt against algebraic specs (2013) [V] — [Alloy case-studies, Testing section](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)
- **Z:** CZT provides an animator for "a restricted subset of Z" only; no conformance or test-generation tool was verified [V] — [CZT README](https://github.com/community-z-users/czt)
- **Algebraic:** test generation from bounded algebraic specifications via Alloy (2011) and the Java fault hunt (2013) appear only as research papers [V] — [Alloy case-studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md). No CafeOBJ or CASL conformance tool was found.
- **Historic ASM:** Microsoft Spec Explorer, an AsmL-derived model-based testing tool, was used for conformance testing of protocol implementations against documentation [BK] — [Grieskamp et al., STVR 2011](https://doi.org/10.1002/stvr.427)

### Inferences
- The project wants "scripts that test implementations against the specification". The languages whose specs are **directly executable** fit that use best, because their interpreters can serve as test oracles or reference models: VDM through the VDMJ interpreter, ASMETA through the simulator, and B/Event-B through ProB animation. Alloy specs are not executable in that sense; instances are found by SAT. An Alloy-based oracle needs a constraint-solving harness, as in TestEra.
- Correct-by-construction code generation (B, Event-B) is a different assurance route. It does not by itself test an independently written or AI-written implementation.
- A conformance-testing harness for VDM would most likely be built on VDMJ's "remote control"/external-library interface and JUnit support. For ASMETA it would build on the Avalla scenarios and ATGT. This is an architectural inference; no turnkey "spec vs. arbitrary implementation" tool was verified for any language in this family.

### Gaps
- No evidence was found of any of these toolchains being used to conformance-test LLM-generated implementations.
- The Fastest (Z) and Event-B MBT plug-ins (e.g. from DEPLOY/SAP) could not be verified.
- Whether VDMJ's remote-control interface supports driving an external system under test (as opposed to an embedded Java library) was not checked; the VDMJ User Guide PDF was not read.
- ProB's test-generation capabilities (CBC/MC/DC) are documented on prob.hhu.de, which was blocked. Only release-note mentions were verified.
