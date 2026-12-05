# Verification-aware programming languages and contract/annotation specification languages as candidates for an AI-generatable, machine-checkable specification language

Research date: 2026-12-05. Scope: Dafny, Why3/WhyML, SPARK (Ada), Eiffel, JML (OpenJML, KeY), ACSL (Frama-C), Verus, Prusti, Creusot, Kani, Liquid Haskell, Stainless, Viper/Gobra/Nagini, Boogie, VeriFast, plus "contracts as a library" (Python icontract/deal/CrossHair, .NET Code Contracts, TypeScript).

**How this was researched, and limits (read first).** This session's network allowed only the web-search tool, `www.microsoft.com` and `pypi.org`. Direct fetches of arxiv.org, aclanthology.org, dafny.org, adacore.com, frama-c.com, github.com/api.github.com, verus-lang.github.io and similar hosts were refused by the egress proxy. The shared web-search budget (200 calls per turn across all agents) also ran out after about 45 queries from this agent. As a result:
- Most findings below come from search-engine summaries of the cited pages, not from reading the full text. Exact numbers should be checked against the PDFs before they go into a final report. Items marked "(fetched)" were read directly.
- GitHub statistics (stars, last commit, repo counts by language) could not be collected because api.github.com was blocked for this session.
- Facts I believe from background knowledge but could not re-verify are listed under **Gaps** as "unverified", not under Cited Findings.

Rating legend used in the summary table: ◎ strong / ○ adequate / △ weak or partial / × not suitable / ? no evidence found in this session.

---

## Objective: How does each candidate rate on C1–C7 (expressiveness, spec features, LLM presence/performance, tooling/maintenance, testing of implementations, industrial record, readability)?

### Takeaway
Within this family, **Dafny** has the most consistent evidence on the three criteria that separate candidates most: LLM performance (top score in every multi-language benchmark found), testing implementations (compiles to mainstream languages, built-in test generation, and AWS's differential testing at production scale), and industrial record (AWS authorization engine). Its weaknesses are a single-vendor ecosystem, temporal/concurrent behaviour that must be hand-encoded, and AWS's Cedar team moving its models from Dafny to Lean. **SPARK** and **ACSL/Frama-C** have the deepest safety-critical industrial records but are tied to Ada and C. The Rust tools (Verus, Prusti, Creusot, Kani) and Liquid Haskell, Stainless, Gobra, Nagini and VeriFast are annotations for one implementation language, each with its own tool-specific vocabulary. Boogie and Viper are intermediate languages for tool builders, not for writing spec documents.

### Cited Findings

#### Dafny
- **C1/C2.** Dafny is an imperative language with built-in specification constructs: `requires`/`ensures`, frame clauses (`modifies`, `reads`), termination metrics (`decreases`), loop invariants, ghost variables/fields/methods and lemmas (left out of compiled output), recursive functions, sets and sequences with set algebra, and `forall`/`exists` quantifiers. The verifier is built on Boogie and Z3. This Microsoft Research page is outdated (it mentions Visual Studio 2010 and CodePlex, and lists only .NET as a compile target) — [MSR Dafny project page (fetched; undated, outdated)](https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/)
- **C1.** IronFleet (SOSP, Oct 2015), which I believe was written in Dafny (not confirmed by the page; see Gaps), combined "TLA-style state-machine refinement and Hoare-logic verification" and proved safety and liveness for a Paxos-based replicated state machine library and a sharded key-value store. The MSR page itself does not name Dafny as the language (see Gaps) — [MSR IronFleet publication page (fetched)](https://www.microsoft.com/en-us/research/publication/ironfleet-proving-practical-distributed-systems-correct/)
- **C4.** Release 4.11.0 (release date unclear, probably around Aug 2025) added automatic trigger computation for `:|` (such-that) proof obligations, a parser-combinator standard library (`Std.Parsers`), LSP compliance so other editors can use the language server, and Rust-backend fixes — [newreleases.io mirror of the GitHub release notes for v4.11.0](https://newreleases.io/project/github/dafny-lang/dafny/release/v4.11.0); [GitHub releases](https://www.github.com/dafny-lang/dafny/releases)
- **C4/C5.** In 4.8.1 (2024), Dafny `{:test}` methods began generating Rust `#[test]` wrappers that `cargo test` can run — [newreleases.io mirror of the v4.8.1 release notes](https://newreleases.io/project/github/dafny-lang/dafny/release/v4.8.1). A POPL 2025 Dafny-workshop paper covers "Performant, Readable and Interoperable Rust from Dafny" — [POPL 2025 Dafny workshop listing](https://popl25.sigplan.org/details/dafny-2025-papers/14/Performant-Readable-and-Interoperable-Rust-from-Dafny)
- **C5.** `dafny generate-tests` is a documented CLI command in the reference manual — [Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef). Test generation can target path coverage of the whole program or call-graph-sensitive block ("branch") coverage — [Dafny changelog (Softpedia mirror)](https://www.softpedia.com/progChangelog/Dafny-Changelog-240566.html). The Amazon-authored DTest toolkit (NFM 2023) uses the verifier to produce tests guaranteeing statement or path coverage by turning counterexamples into Dafny tests — [A Toolkit for Automated Testing of Dafny (Amazon Science PDF, 2023)](https://assets.amazon.science/b9/d4/eeb4fe1a47609f75956dd6fbc0c6/a-toolkit-for-automated-testing-of-dafny.pdf); [Springer NFM 2023](https://link.springer.com/10.1007/978-3-031-33170-1_24); [Dafny blog: automated test generation (Dec 2023)](https://dafny.org/blog/2023/12/06/automated-test-generation-chess-puzzles-with-dafny)
- **C6/C5. AWS authorization engine (ICSE 2025).** The engine is invoked about 1 billion times per second. Over four years AWS built a replacement in Dafny that behaves the same as the old engine, compiled it to Java, and wrote its own compiler to produce *readable* Java for operators to review. They ran "extensive differential and shadow testing", comparing against 10^15 production samples (the exponent is garbled as "10 15" in the abstract text) before deploying in 2024 "without incident". The abstract reports a threefold performance improvement — [ICSE 2025 paper (Amazon Science PDF)](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf); [ICSE 2025 research-track listing](https://conf.researchr.org/details/icse-2025/icse-2025-research-track/119/Formally-Verified-Cloud-Scale-Authorization). **Conflict:** an AWS re:Inforce talk description gives a 65% performance improvement instead — [AWS video page](https://aws.amazon.com/jp/video/watch/565ed3f7c77/)
- **C6. AWS Encryption SDK.** The SDK is implemented in Dafny and transpiled to target runtimes (for example a `make transpile_net` target for .NET). Verification runs through the Dafny toolchain, Duvet links the specification text to the implementation, and interfaces are generated from Smithy models via Polymorph — [aws-encryption-sdk-dafny README (seen via a GitHub mirror in search results)](https://github.com/aws/aws-encryption-sdk-dafny). A Rust crate `aws-esdk` with Dafny-generated sources is on docs.rs — [docs.rs aws-esdk 1.2.4](https://docs.rs/crate/aws-esdk/1.2.4/source/src/dafny_libraries.rs). I could not confirm the full list of shipped target languages.
- **C6 (counter-evidence). Cedar (AWS).** Cedar's authorizer and validator were first modelled in Dafny, and differential random testing checked the Rust production code against the Dafny model. Dafny proofs were usually shorter because the SMT solver discharges simple obligations automatically — [POPL 2024 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf). The team later moved its models to Lean "because of its fast runtime, extensive libraries, and small trusted computing base (TCB)". Lean evaluates a differential-testing input in about 5 µs, against 7 µs for Rust — [AWS Open Source Blog, "Lean into verified software development" (date not captured)](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development); [How We Built Cedar, arXiv 2407.01688 (Jul 2024)](https://arxiv.org/pdf/2407.01688)
- **C3.** See Key Question 2: Dafny is the top language in vericoding (82.2%), AlgoVeri (40.3%), DafnyBench (68% hint generation) and Misu et al. (58%).

#### Why3 / WhyML
- **C1/C2.** WhyML mixes executable code and specifications. Ghost code exists only to aid verification, can be removed without changing the result, and cannot leak into non-ghost computation. The logic is first-order with polymorphic types, pattern matching and inductive predicates. Verification conditions go to several external automatic and interactive provers — [Filliâtre & Paskevich, "Why3 — Where Programs Meet Provers", ESOP 2013 (Springer)](https://link.springer.com/chapter/10.1007/978-3-642-37036-6_8)
- **C4/C5.** `why3 extract` produces OCaml, and the manual's "exec" chapter is shipped with the Debian package of version 1.8.2 — [Debian sources why3 1.8.2 doc/exec.rst](https://sources.debian.org/src/why3/1.8.2-1/doc/exec.rst); [Univ. Minho MFES 2024/25 course notes on Why3 refinement & extraction](https://haslab.github.io/MFES/2425/Why3_RefinementExtraction)
- **C4.** Creusot (Rust) translates into Why3's languages (WhyML, later Coma), so Why3 is an active back end for other tools — [Creusot ARCHITECTURE.md](https://github.com/creusot-rs/creusot/blob/master/ARCHITECTURE.md); [lib.rs Creusot page](https://lib.rs/gh/xldenis/creusot/creusot)
- **C3.** I found no LLM benchmark that reports Why3 results. VerifyThisBench covers seven tools, but the search summary did not show per-tool numbers for Why3 — [VerifyThisBench arXiv 2505.19271](https://arxiv.org/html/2505.19271v2)

#### SPARK (Ada)
- **C2/C5.** SPARK aspects and pragmas have *executable* semantics, so the same contracts are proved by GNATprove and can be checked at run time. Run-time checking can be switched off with `pragma Assertion_Policy`, but the proof tools still use the contracts. A proof obligation is generated for every run-time check — [SPARK Reference Manual, Introduction (AdaCore docs)](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html); [GNAT RM: pragma Assertion_Policy](https://gcc.gnu.org/onlinedocs/gnat_rm/Pragma-Assertion_005fPolicy.html)
- **C2.** Ghost code is supported. It is enabled at run time with `-gnata` or `pragma Assertion_Policy (Ghost => Check)`, ignored by default at compile time, and always analysed by GNATprove — [AdaCore Advanced SPARK course: Ghost Code](https://learn-latest.adacore.com/courses/advanced-spark/chapters/ghost_code.html); [SPARK User's Guide: Specification Features](https://docs.adacore.com/spark2014-docs/html/ug/en/source/specification_features.html)
- **C6. NVIDIA.** NVIDIA uses Ada/SPARK for selected security- and safety-critical firmware. A 2018 proof of concept converted two low-level security-sensitive C applications to SPARK in three months. This is vendor (AdaCore) material — [AdaCore NVIDIA page](https://www.adacore.com/nvidia); [AdaCore blog: "What if we just stopped using C"](https://www.adacore.com/blog/nvidia-security-team-what-if-we-just-stopped-using-c); [DevClass, 8 Nov 2022](https://www.devclass.com/development/2022/11/08/spark-as-good-as-rust-for-safer-coding-adacore-cites-nvidia-case-study/1628634). In June 2025 AdaCore announced Ada/SPARK's entry into the ISO 26262 automotive market together with NVIDIA — [Elektor, June 2025](https://www.elektormagazine.com/news/ada-and-spark-enter-automotive-market-with-nvidia?view=print)
- **C6 (Japan).** Toyota ITC Japan selected SPARK Pro for a high-reliability research project. Article date and details were not captured — [Electronic Specifier](https://www.electronicspecifier.com/news/analysis/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliability-research-project). An IPA (Japan) formal-methods document puts SPARK in a timeline of European industrial formal-methods use, with no Japanese case — [IPA PDF](https://www.ipa.go.jp/archive/files/000049374.pdf)
- **C3.** Marmaragan (ICSOFT 2025): GPT-4o produced correct SPARK annotations for 50.7% of benchmark programs whose annotations had been removed (a proof-annotation task) — [arXiv 2502.07728 (Feb 2025)](https://arxiv.org/abs/2502.07728); [SciTePress ICSOFT 2025](https://www.scitepress.org/PublishedPapers/2025/134619). A 2026 preprint reports AI coding agents writing and proving bare-metal Ada/SPARK security software (crypto, TLS components), and notes that much of the effort goes into writing contracts, invariants and ghost models — [arXiv 2607.14340, "The Prover Is the Judge" (Jul 2026; peer-review status unknown)](https://arxiv.org/pdf/2607.14340)

#### Eiffel (Design by Contract)
- **C5.** AutoTest generates tests from Eiffel contracts, which act as oracles. Its inputs combine random values with limit testing:
  - run on 39 unmodified EiffelBase library classes, it found 165 faults — [ETH report (Research Collection)](https://research-collection.ethz.ch/bitstream/handle/20.500.11850/69581/eth-4849-01.pdf?sequence=1);
  - a stateful-testing study generated 149,293 tests, exposed 95 faults and inferred hundreds of new contracts — [arXiv 1108.1068 (2011)](https://arxiv.org/pdf/1108.1068);
  - in a 1,215-hour experiment on 27 classes, the first failure was likely to appear within 30 s — [Ciupa et al., "Experimental assessment of random testing for object-oriented software"](https://www.academia.edu/85834993/Experimental_assessment_of_random_testing_for_object_oriented_software);
  - random tests, manual tests and user reports find significantly different kinds of faults — [Ciupa et al., "Finding Faults: Manual Testing vs Random Testing vs User Reports"](https://www.academia.edu/9486768/Finding_Faults_Manual_Testing_vs_Random_Testing_vs_User_Reports).

  These figures come from different experiments (2007–2011) and should not be added together.
- **C3, C4, C6.** No sources found in this session (see Gaps).

#### JML (OpenJML, KeY)
- **C5.** OpenJML provides both runtime assertion checking (RAC: specifications compiled into Java bytecode assertions, `-rac`) and extended static checking (ESC: VCs sent to SMT solvers, `-esc`). RAC can check most of JML, while ESC gives stronger guarantees earlier — [OpenJML checks documentation](https://www.openjml.org/documentation/checks.shtml); [Cok, "OpenJML: Software verification for Java 7 using JML, OpenJDK, and Eclipse" (2014)](https://arxiv.org/pdf/1404.6608.pdf); [Chalmers course page (2011; flags may be outdated)](https://www.cse.chalmers.se/edu/year/2011/course/TDA566/OpenJML.html)
- **C6.** While trying to verify OpenJDK's TimSort with KeY and JML, de Gouw et al. found a crash (uncaught exception). An earlier "fix" in Java 8 still crashed on some inputs, and the authors derived a corrected version with no performance cost — [CAV 2015 (Springer)](https://rd.springer.com/chapter/10.1007/978-3-319-21690-4_16); [J. Automated Reasoning, DOI 10.1007/s10817-017-9426-4](https://link.springer.com/10.1007/s10817-017-9426-4). The same group later verified OpenJDK's LinkedList with KeY and notes that 877 bugs had been reported in the Collections Framework — [arXiv 1911.04195 (2019)](https://arxiv.org/pdf/1911.04195)
- **C3.** SpecGen generated verifiable JML for 279 of 385 programs, beating AutoSpec (247) and Houdini (98) — [SpecGen arXiv 2401.08807 v5](https://arxiv.org/html/2401.08807v5). Later work disputes this: AutoReSpec (Apr 2026) reports that some SpecGen outputs fail OpenJML verification, with 0% on one example under OpenJML+Z3 — [arXiv 2604.03758](https://arxiv.org/pdf/2604.03758). VeriAct (Apr 2026) asks whether passing a verifier means a specification is correct and complete — [arXiv 2604.00280](https://arxiv.org/html/2604.00280v1)

#### ACSL (Frama-C)
- **C5.** E-ACSL is the *executable* subset of ACSL. The Frama-C plug-in turns annotated C into instrumented C that detects violated annotations at run time, and with the RTE plug-in it also detects undefined behaviour. The version 33.0 "Arsenic" manual still says development is ongoing and that parts of the language are unsupported — [E-ACSL manual 33.0 Arsenic](https://frama-c.com/download/e-acsl/e-acsl-manual-33.0-Arsenic.pdf); [E-ACSL plug-in page](https://frama-c.com/fc-plugins/e-acsl.html); [Kosmatov & Signoles, "A lesson on runtime assertion checking with Frama-C" (2013, HAL)](https://hal-cea.archives-ouvertes.fr/cea-01834991)
- **C6. Airbus.**
  - A CEA talk at Frama-C & SPARK Day 2017 describes migrating Airbus from its Caveat tool to Frama-C/WP, aiming to raise proof automation from about 80% to 99% — [Correnson, FCSD17 talk](https://frama-c.com/download/framaCDay/FCSD17/talk/04_Correnson.pdf).
  - A Collège de France seminar (11 Mar 2021) cites about 30% productivity gain over traditional methods from Airbus's decade of formal-methods use — [Correnson, Collège de France 2021](https://www.college-de-france.fr/media/xavier-leroy/UPL6118525123293252035_leroy_sem_correnson_20210311.pdf).
  - Airbus also built Frama-C plug-ins for coding-standard checking (Taster, ERTS 2010) and data-flow verification (Fan-C, ERTS 2012) — [ERTS 2010](https://www.di.ens.fr/~delmas/papers/erts10.pdf); [ERTS 2012](https://www.di.ens.fr/~delmas/papers/erts12.pdf).
  - A German SME (ESG) formalised DO-178C low-level requirements in ACSL and partly verified them with WP/Alt-Ergo. It reported difficulties with integer/address casts, low-level pointers and floating point — [arXiv 1508.03894 (2015)](https://arxiv.org/pdf/1508.03894)
- **C6 (EDF, Japan).** No EDF source and no Japanese Frama-C case was found (see Gaps).
- **C3.** AutoSpec (CAV 2024) synthesises ACSL for existing C code using Frama-C/WP in the loop. It verified 79% of 251 programs, 1.592× better than earlier tools, and also worked on a real X.509 parser — [Springer CAV 2024](https://link.springer.com/chapter/10.1007/978-3-031-65630-9_16); [arXiv 2404.00762](https://arxiv.org/pdf/2404.00762). AutoACSL (Jun 2026) reports 98% specification generation and 96% full proof with Gemini-3 on 604 programs — [arXiv 2606.20969](https://arxiv.org/pdf/2606.20969). Beg et al. (2026) compared five ACSL generators on 506 C programs, focusing on annotation quality and solver sensitivity — [arXiv 2602.13851](https://arxiv.org/html/2602.13851)

#### Verus (Rust)
- **C1/C2.** Verus is "an SMT-based tool for formally verifying Rust programs". Proofs and specifications are written in Rust ("no need to learn a new language"), and Rust's linear types and borrow checking express ownership and separation in proofs — [MSR project page (fetched)](https://www.microsoft.com/en-us/research/project/practical-system-verification/)
- **C4/C6.**
  - SOSP 2024 (Distinguished Artifact Award) claims Verus verifies code 3–61× faster than the state of the art. Case studies (distributed systems, an OS page table, NUMA-aware replication, crash-safe storage, a concurrent allocator) total 6.1K lines of implementation and 31K lines of proof. The paper says Verus is "positioned for wider use in production" and does *not* claim current production deployment — [MSR publication page (fetched, Nov 2024)](https://www.microsoft.com/en-us/research/publication/verus-a-practical-foundation-for-systems-verification/).
  - Atmosphere, a verified microkernel, proved refinement of a high-level spec and is listed as an SOSP 2025 Best Paper — [Atmosphere SOSP 2025 PDF](https://mars-research.github.io/doc/2025-sosp-atmo.pdf); [Verus publications page](https://verus-lang.github.io/verus/publications-and-projects).
  - Asterinas is verifying its OS framework (OSTD) with Verus — [Asterinas blog, 13 Feb 2025](https://asterinas.github.io/2025/02/13/towards-practical-formal-verification-for-a-general-purpose-os-in-rust.html); [asterinas/vostd](https://github.com/asterinas/vostd).
  - Claims of industrial use at Microsoft and Amazon, including porting SymCrypt to Verus-verified Rust, come only from a secondary personal wiki and are unconfirmed — [secondary wiki](https://tamnd.github.io/brain/research/memory-management/verification/02_verus/)
- **C3.** See Key Question 2: 44.2% in vericoding, 24.7% in AlgoVeri, >90% for AutoVerus (proof annotation), >80% for VeruSAGE (system proof tasks).

#### Prusti (Rust)
- **C1/C4.** Prusti is a static verifier for Rust built on Viper, hosted by ETH Zurich's viperproject organisation. The NFM 2022 overview is the main reference — [Prusti project paper, NFM 2022 (Springer)](https://link.springer.com/10.1007/978-3-031-06773-0_5). A repository listing shows pushes up to 24 Apr 2025, and another shows an update in Mar 2026. Neither is a primary source, and I found no official maintenance or roadmap statement — [ecosyste.ms listing](https://awesome.ecosyste.ms/projects/github.com%2Fviperproject%2Fprusti-dev). The VS Code extension downloads Prusti and its Rust toolchain automatically — [prusti-assistant](https://github.com/viperproject/prusti-assistant)
- **C3, C6.** No LLM benchmark and no industrial case found.

#### Creusot (Rust)
- **C2/C4.** Pearlite is Creusot's specification language: "a pure, immutable fragment of Rust" plus logical operations and connectives. Creusot translates Rust to Why3 (WhyML, later the Coma IR) — [lib.rs Creusot](https://lib.rs/gh/xldenis/creusot/creusot); [creusot-contracts on lib.rs (0.4.0, 3 Mar 2025)](https://lib.rs/crates/creusot-contracts). Creusot 0.9.0 was released in January 2026, and the contracts library was renamed `creusot_contracts` → `creusot_std` — [Creusot devlog, 19 Jan 2026](https://creusot-rs.github.io/devlog/2026-01-19)
- **C3, C6.** No LLM benchmark and no industrial case found.

#### Kani (Rust)
- **C1/C2.** Kani compiles *proof harnesses* from Rust MIR into the CBMC bit-precise engine. It automatically checks a broad set of safety properties without annotations, but assumptions must be reviewed carefully because a vacuous assumption makes a proof trivially true — [Kani paper, arXiv 2607.01504 (Jul 2026)](https://arxiv.org/pdf/2607.01504). It checks safe and unsafe code but cannot guarantee unbounded proofs — [HarnessLLM, arXiv 2607.22161](https://arxiv.org/pdf/2607.22161)
- **C6.**
  - Firecracker engineers used Kani to verify safety-critical properties of core components — [AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/how-open-source-projects-are-using-kani-to-write-better-software-in-rust); [Kani blog, 13 Jul 2022](https://model-checking.github.io/kani-verifier-blog/2022/07/13/using-the-kani-rust-verifier-on-a-firecracker-example.html).
  - s2n-quic uses Kani throughout its codebase — [s2n-quic dev guide](https://aws.github.io/s2n-quic/dev-guide/kani.html).
  - Kani found bugs missed by testing and fuzzing. **Conflict:** the 2026 paper says eleven bugs, while an arXiv listing abstract says six previously unknown bugs — [arXiv 2607.01504](https://arxiv.org/pdf/2607.01504).
  - Kani takes part in the community effort to verify the Rust standard library — [arXiv 2510.01072 (Oct 2025)](https://arxiv.org/pdf/2510.01072)
- **C5.** s2n-quic writes its harnesses with `bolero`, so the same harness runs as a concrete/property-based test or as a Kani proof — [s2n-quic dev guide](https://aws.github.io/s2n-quic/dev-guide/kani.html); [VERT, arXiv 2404.18852](https://arxiv.org/pdf/2404.18852)
- **C3.** HarnessLLM (Jul 2026) says no earlier work had applied LLMs to generating verification harnesses. Evaluation numbers were not captured — [arXiv 2607.22161](https://arxiv.org/pdf/2607.22161)

#### Liquid Haskell
- **C4.** Liquid Haskell is implemented as a GHC plug-in and has to keep up with GHC releases. A funding call stated it "only supports GHC 9.2"; that post is undated and may be outdated — [Haskell Discourse: call for sponsors](https://discourse.haskell.org/t/call-for-sponsors-first-class-liquid-haskell/6973)
- **C6/C7.**
  - An early study verified properties of more than 10,000 lines of popular Haskell libraries (2014) — [LiquidHaskell: Experience with Refinement Types in the Real World](https://goto.ucsd.edu/~rjhala/papers/real_world_liquid.html).
  - A PLDI 2025 study identifies nine usability barriers and says liquid types "have yet to achieve widespread adoption" — [Usability Barriers for Liquid Types (preprint)](https://catarinagamboa.github.io/papers/pre_print_barriers_liquid_types.pdf).
  - Tweag engineers (Sep 2025) say the technology "is not ready yet" for mundane programming — [arXiv 2509.15005](https://arxiv.org/abs/2509.15005).
  - No confirmed industrial deployment was found.
- **C3.** LHC (ICSE 2025): a fine-tuned 3B StarCoder generated refinement types that Liquid Haskell accepted for up to 94% of functions in three packages (a spec-inference task with the checker as oracle) — [ICSE 2025 listing](https://conf.researchr.org/details/icse-2025/icse-2025-research-track/115/Neurosymbolic-Modular-Refinement-Type-Inference)

#### Stainless (Scala)
- **C6/C5.** In the Solar Orbiter STIX instrument file system (NFM 2022), about 1,000 lines of C were rewritten in a Scala subset and verified with Stainless: absence of run-time errors, pre/postconditions and data-structure invariants. A source-to-source translator emitted C that fitted the existing code base with similar size, memory and performance. Verification found several bugs in well-tested code, and these were fixed in orbit — [Hamza et al., NFM 2022 (PDF)](https://lara.epfl.ch/~kuncak/papers/HamzaETAL22NFM.pdf); [EPFL Infoscience record](https://infoscience.epfl.ch/record/299027)
- **C3, C4.** No LLM benchmark or maintenance data found.

#### Viper / Gobra / Nagini
- **C6.** Gobra (Go) was used with Isabelle/HOL protocol models to verify the SCION border router, about 4,700 lines of optimised concurrent Go. The authors describe it as the first formally verified Internet router, and the work appeared in 2025 ACM proceedings — [arXiv 2405.06074](https://arxiv.org/pdf/2405.06074); [ETH Research Collection](https://www.research-collection.ethz.ch/entities/publication/9f8d5ba5-ca8f-4aab-b218-ca4b6b418489)
- **C2/C4.** Nagini is a sound verifier for statically typed (PEP 484/Mypy) concurrent Python built on Viper. It proves memory safety, race freedom and user assertions, and its specification language is a library of spec functions "similar to .NET Code Contracts" — [Nagini GitHub](https://github.com/marcoeilers/nagini); [CAV 2018](https://link.springer.com/10.1007/978-3-319-96145-3_33). The latest PyPI release is 1.3.1, uploaded 6 Jul 2026, under MPL-2.0 — [PyPI nagini (JSON metadata fetched)](https://pypi.org/project/nagini/)
- **C1.** Viper has been used to build more than a dozen program verifiers, including Prusti, Gobra and Nagini (as stated in a 2025 Springer chapter seen in search results) — [Springer 2025 chapter](https://link.springer.com/chapter/10.1007/978-3-031-98668-0_5)

#### Boogie
- **C1/C4.** Boogie is "an intermediate verification language" for *building verifiers*. VCC and HAVOC (C), Dafny, Chalice and Spec# were built on it. The MSR page points to CodePlex and is outdated — [MSR Boogie project page (fetched)](https://www.microsoft.com/en-us/research/project/boogie-an-intermediate-verification-language/)
- **C6.** Corral, a Boogie-based tool, replaced SLAM as the engine of Microsoft's Static Driver Verifier. SMACK compiles C to Boogie — [MSR Q program verifier page (search summary)](https://www.microsoft.com/en-us/research/project/q-program-verifier/)

#### VeriFast
- **C4/C6.** The largest VeriFast-for-Rust verification so far covered certain properties of certain functions of the standard library's `LinkedList` (Dec 2024), with partial proofs of `RawVec` and simplified `Cell`, `Mutex`, `Rc`, `Arc` and `RefCell` — [VeriFast for Rust reference](https://verifast.github.io/verifast/rust-reference/intro.html); [VeriFast GitHub](https://github.com/verifast/verifast).
- **C4/C6.** VeriFast does not yet fully check Rust aliasing rules (Tree Borrows) — [arXiv 2606.17374 (Jun 2026)](https://arxiv.org/pdf/2606.17374). An early extension emits Rocq proof scripts to certify results — [arXiv 2601.13727 (Jan 2026)](https://arxiv.org/abs/2601.13727). No industrial deployment was found.

#### Contracts as a library in a mainstream language
- **Python.**
  - CrossHair uses symbolic execution with Z3 to find counterexamples to contracts. It does *not* guarantee absence of counterexamples. It accepts several contract styles (plain `assert`, PEP 316 docstrings and others), and Hypothesis can use it as an optional backend — [CrossHair GitHub](https://github.com/pschanely/crosshair).
  - Latest PyPI releases (metadata fetched 2026-12-05): crosshair-tool 0.0.116 (3 Dec 2026, MIT), icontract 2.7.3 (29 Jan 2026, MIT), deal 4.24.6 (30 Nov 2025). The bridge package icontract-hypothesis was last released as 1.1.7 on 23 Jul 2021, so it is stale — [PyPI crosshair-tool](https://pypi.org/project/crosshair-tool/); [PyPI icontract](https://pypi.org/project/icontract/); [PyPI deal](https://pypi.org/project/deal/); [PyPI icontract-hypothesis](https://pypi.org/project/icontract-hypothesis/)
- **.NET Code Contracts.**
  - Contracts were written as static method calls, with tools for runtime checking (ccrewrite), static checking (cccheck), documentation (ccdoc) and Pex test generation. The MSR page is "kept for historical interest" and its latest news item is from Nov 2011 — [MSR Code Contracts page (fetched)](https://www.microsoft.com/en-us/research/project/code-contracts/).
  - Microsoft Learn says Code Contracts "aren't supported in .NET 5+ (including .NET Core versions)" — [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/framework/debug-trace-profile/code-contracts); [GitHub issue #409](https://github.com/microsoft/CodeContracts/issues/409)
- **TypeScript.** No source was found in this session (see Gaps).

### Inferences
- **Summary table** (my ratings, based on the evidence above; opinion, not measurement. "?" = no evidence found in this session):

| Language | C1 generality / stand-alone | C2 spec features | C3 LLM presence & performance | C4 tools / maintenance | C5 test real implementations | C6 industrial record | C7 readability / learning |
|---|---|---|---|---|---|---|---|
| Dafny | ○ Stand-alone language with ghost/abstract math types; concurrency and temporal properties must be encoded by hand (IronFleet style) | ◎ pre/post, frames, ghost, sets/seqs, quantifiers, `:|` choice | ◎ Top in vericoding, AlgoVeri, DafnyBench, Misu | ◎ Active 4.x releases, AWS-backed | ◎ Compiles to Java/C#/Rust etc.; `generate-tests`; AWS differential testing at 10^15 samples | ◎ AWS authz engine (1B req/s), ESDK | ○ Familiar imperative syntax |
| Why3 / WhyML | ○ Stand-alone; theories and ghost code | ◎ First-order + polymorphism, ghost, multiple provers | ? No LLM data found | ○ 1.8.2 packaged; back end for Creusot | △ Extraction to OCaml only (C unclear) | △ Mostly indirect, as a back end | △ ML-family syntax |
| SPARK | △ Ada-bound | ○ Executable contracts, ghost | △ One study (50.7% annotations) | ◎ AdaCore commercial support | ○ Same contracts proved and run-time checked (Ada only) | ◎ NVIDIA; Toyota ITC research | ○ Readable but niche |
| Eiffel | △ Eiffel-bound | △ pre/post/invariants (no ghost evidence found) | ? | ? | ○ AutoTest: contracts as oracles (Eiffel only) | ? Not verified | ○ |
| JML (OpenJML/KeY) | △ Java-bound | ○ (model fields etc. unverified here) | ○/△ SpecGen 279/385, disputed under OpenJML | △ Not verified | ○ RAC for Java | △ OpenJDK TimSort bug (research-led) | ○ Java-like comments |
| ACSL (Frama-C) | △ C-bound | ○ | ○ AutoSpec 79%, AutoACSL 96–98% (spec-for-existing-code) | ◎ Frama-C 33 manuals, CEA | ○ E-ACSL run-time checking (C only, partial subset) | ◎ Airbus | △ Memory predicates add cost |
| Verus | △ Rust-bound | ○ (spec/ghost modes per docs; details not re-verified) | ○ 44.2% vericoding; >80–90% proof annotation | ○ Active research, SOSP awards | △ No spec-to-test path found | ○ Research systems; production claims unconfirmed | △ Rust + ghost/spec modes; in AlgoVeri, LLMs often failed to produce code that parses |
| Prusti | △ Rust-bound | ○ | ? | △ Activity unclear | ? | ? | ○ |
| Creusot | △ Rust-bound | ○ Pearlite (pure Rust fragment) | ? | ○ 0.9.0, Jan 2026 | ? | ? | △ |
| Kani | × Harnesses check code; they are not specs | △ assert/assume/nondeterministic inputs | △ First LLM harness study only (2026) | ○ AWS-backed | ○ bolero: same harness as PBT or proof (Rust only) | ○ Firecracker, s2n-quic | ○ Plain Rust |
| Liquid Haskell | △ Haskell-bound | ○ Refinement types | △ LHC up to 94% (one study) | △ GHC-version lag | △ | × None confirmed | △ Nine usability barriers (PLDI 2025) |
| Stainless | △ Scala-bound | ○ | ? | ? | △ Scala→C translation | △ STIX (Solar Orbiter) | ○ |
| Viper / Gobra / Nagini | × (Viper is an IVL) / △ | ○ Permission-based | ? | ○ Nagini 1.3.1 (Jul 2026) | × | △ VerifiedSCION | △ Permission reasoning |
| Boogie | × IVL for tool builders | ○ | ? | ○ Underpins Dafny | × | ○ Indirect (SDV via Corral) | × |
| VeriFast | △ C/Java/Rust-bound | ○ Separation logic | ? | ○ Active Rust work 2024–26 | × | △ Std-lib research only | × |
| Python libs (icontract/deal/CrossHair) | × Python-bound, library vocabulary | △ Executable predicates only | △ Indirect (nl2postcond style) | ○ Active releases (bridge stale) | ○ CrossHair/Hypothesis (Python only) | ? | ◎ Plain Python |
| .NET Code Contracts | × | △ | ? | × Unsupported on .NET 5+ | × | × | ○ |

- **Applying the "internal DSL" critique.**
  - Specification vocabulary is part of the *language definition* for Dafny, Why3, Boogie, Viper, SPARK (Ada aspects) and Eiffel (keywords). JML and ACSL have published reference manuals that several tools share.
  - The Rust verifiers each define their own vocabulary (macros, attributes, crates) that does not carry over between tools. Verus describes its specs as "written in Rust", and Creusot calls Pearlite "a pure fragment of Rust plus logical operations", yet the logical operators are tool-specific.
  - Python libraries (icontract, deal), Nagini's spec-function library and .NET Code Contracts are exactly the "mainstream language plus library convention" the user criticised. The vocabulary differs by library, and CrossHair has to accept several competing syntaxes.
- **Industrial evidence:** the strongest is for Dafny (AWS), SPARK (NVIDIA, vendor-reported) and ACSL (Airbus). Kani has AWS open-source use. For the remaining tools the evidence is mostly academic.

### Gaps
- **Unverified background knowledge (needs a source before use).**
  - Licences: Dafny MIT; Why3 LGPL; Frama-C LGPL; SPARK GPL/commercial; Verus MIT; Kani MIT/Apache-2.0; Prusti MPL-2.0; Creusot LGPL; Liquid Haskell BSD; Stainless Apache-2.0; Viper MPL-2.0; Boogie MIT; VeriFast MIT; OpenJML GPL; KeY GPL; EiffelStudio GPL + commercial.
  - IronFleet was written in Dafny.
  - SPARK's GNATprove uses Why3 as a back end.
  - Why3 can extract C. A search result suggested C extraction needed custom work in one paper; this conflicts with my understanding that Why3 1.x supports C extraction for a subset, and it was not resolved.
  - Eiffel contracts are standardised (ECMA-367/ISO).
  - Scala's `Predef` provides `require`/`ensuring`, which Stainless uses.
  - Rust has an experimental `contracts` feature on nightly.
  - Python PEP 316 (contracts) has status "Deferred".
- **Eiffel:** no 2025–2026 data on industrial users, EiffelStudio release cadence, licence or LLM performance; the searches were not run because the budget ran out.
- **Maintenance:** no 2026 maintenance data for OpenJML, KeY, Stainless, Liquid Haskell (current GHC support), Boogie or Prusti (no official statement). GitHub API access was blocked.
- **Missing industrial cases:** EDF use of Frama-C; Thales use of SPARK; Verus production use at Microsoft or Amazon (only secondary claims). Japanese cases beyond Toyota ITC + SPARK (date unknown) were not found for any language in this scope.
- **TypeScript:** no standard contract mechanism or contract library was researched (searches ran out).

---

## Key Question 1: Which can serve as a stand-alone, implementation-independent specification document, versus code annotations bound to one language?

### Takeaway
Only **Dafny** and **Why3/WhyML** (and, for tool builders, Boogie and Viper) are separate languages in which you can write an abstract model with mathematical types, ghost state and contracts without committing to an implementation language. Dafny also has documented cases where such a model was the reference for an implementation in another language (AWS authorization → Java; Cedar → Rust). The other candidates (SPARK, Eiffel, JML, ACSL, Verus, Prusti, Creusot, Kani, Liquid Haskell, Stainless, Gobra, Nagini, VeriFast, Python libraries) are annotations on one host language. Their specs cannot be separated from that language's types and memory model, though a model *program* written in, say, SPARK or Stainless could in principle act as a reference model.

### Cited Findings
- Dafny is a stand-alone language with specification constructs (pre/post, frames, ghost, lemmas, sets/sequences, quantifiers), and ghost code is left out of compiled output — [MSR Dafny page (fetched; outdated)](https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/)
- Dafny models have served as specifications for implementations in other languages:
  - AWS authorization: the Dafny engine was compiled to readable Java and checked differentially against the legacy engine — [ICSE 2025 PDF](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf).
  - Cedar: the Rust production code was differentially tested against a Dafny model (later a Lean model) — [POPL 2024 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf); [AWS blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development).
- Dafny is also proposed as a verification-aware *intermediate* language for LLM code generation: the LLM generates Dafny, which is verified and then compiled to the target language — [arXiv 2501.06283 (Jan 2025)](https://arxiv.org/pdf/2501.06283)
- Distributed-system specifications have been written as TLA-style state machines refined by Hoare-logic-verified code (IronFleet, SOSP 2015), so temporal/liveness properties *can* be stated, but through an encoding — [MSR IronFleet page (fetched)](https://www.microsoft.com/en-us/research/publication/ironfleet-proving-practical-distributed-systems-correct/)
- WhyML is a stand-alone language (first-order logic with polymorphism, inductive predicates, ghost code) that can prove with multiple provers and extract to OCaml — [ESOP 2013](https://link.springer.com/chapter/10.1007/978-3-642-37036-6_8); [Debian why3 1.8.2 exec.rst](https://sources.debian.org/src/why3/1.8.2-1/doc/exec.rst)
- Boogie is designed as an intermediate layer for building verifiers, not as an end-user language — [MSR Boogie page (fetched)](https://www.microsoft.com/en-us/research/project/boogie-an-intermediate-verification-language/). Viper serves the same role for Prusti, Gobra and Nagini — [Springer 2025 chapter](https://link.springer.com/chapter/10.1007/978-3-031-98668-0_5)
- Host-bound annotation languages and their hosts:
  - ACSL describes C functions (pre/post, invariants, memory-access constraints) — [arXiv 1508.03894](https://arxiv.org/pdf/1508.03894).
  - JML annotates Java and is checked by OpenJML/KeY — [OpenJML checks](https://www.openjml.org/documentation/checks.shtml).
  - SPARK contracts are Ada aspects/pragmas — [SPARK RM intro](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html).
  - Verus specs are written in Rust — [MSR Verus page](https://www.microsoft.com/en-us/research/project/practical-system-verification/).
  - Pearlite is a Rust fragment — [lib.rs Creusot](https://lib.rs/gh/xldenis/creusot/creusot).
  - Nagini requires PEP 484-typed Python — [Nagini GitHub](https://github.com/marcoeilers/nagini).
  - Gobra specifies Go functions — [arXiv 2405.06074](https://arxiv.org/pdf/2405.06074).
- Even within one host language, contract vocabulary is not standardised. CrossHair has to accept several syntaxes (PEP 316 docstrings, asserts, and others) — [CrossHair GitHub](https://github.com/pschanely/crosshair). Nagini's spec library imitates .NET Code Contracts — [Nagini GitHub](https://github.com/marcoeilers/nagini). Code Contracts was a library of static method calls and is now unsupported — [MSR Code Contracts](https://www.microsoft.com/en-us/research/project/code-contracts/); [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/framework/debug-trace-profile/code-contracts)
- Verified-code benchmarks expose a known risk: a specification can be wrong or weaker than intended. VerifyThisBench notes that verification only guarantees correctness relative to the generated spec — [NeurIPS 2026 poster page](https://neurips.cc/virtual/2026/poster/139424). Vero's audit found 38 hidden defects in specs or reference implementations during curation — [Hugging Face papers page for arXiv 2608.13522](https://huggingface.co/papers/2608.13522)

### Inferences
- For a *specification document* that must not restrict the target system (requirement c), Dafny and WhyML are the only candidates here that are not tied to a host language's memory model.
- Both are still program-verification languages, oriented to sequential programs and functions:
  - System-level behaviour (concurrency, temporal/liveness, distributed protocols) needs a modelling discipline such as IronFleet-style state machines. That discipline is a *convention*, not a language feature, which partly brings back the "internal DSL" problem the user raised.
  - Lean was chosen over Dafny by the Cedar team for model speed and TCB. Lean is outside this agent's scope but is a relevant competitor for "executable spec + proofs".
- The annotation languages (ACSL, JML, SPARK, Verus etc.) are better seen as *implementation-level conformance contracts* that a system-level spec is refined into, not as the top-level spec document.

### Gaps
- I did not obtain primary documentation on Dafny's support for abstract modules/refinement, `:|` nondeterminism semantics, or `{:extern}` interop. These are relevant to "abstract spec in Dafny, implementation elsewhere".
- I found no study comparing how *readable* Dafny or WhyML spec documents are for non-expert stakeholders.

---

## Key Question 2: What does the quantitative evidence say about LLM performance across these languages, and on which task types?

### Takeaway
Wherever languages are compared under the same tasks, **Dafny > Verus > Lean**: vericoding 82.2% / 44.2% / 26.8%; AlgoVeri 40.3% / 24.7% / 7.8%. Single-language studies show high success for *proof/annotation completion given code and spec* (Verus AutoVerus >90%, VeruSAGE >80%; ACSL AutoSpec 79%, AutoACSL 96–98%; DafnyBench 68%). Success is much lower for *end-to-end* generation of code + spec + proof (VerifyThisBench 3.6–9.4%; VeriContest ≤6.8%). The task most relevant here — *writing a correct, complete specification from natural-language intent* — is the least measured. The studies that do measure it (nl2postcond, Lahiri FMCAD 2024, NL2Contract, VeriAct) show verifier-passing specs are often incomplete or not faithful to intent. No LLM data was found for Why3, Eiffel, Prusti, Creusot, Stainless, Viper/Gobra/Nagini, Boogie or VeriFast.

### Cited Findings
**Cross-language benchmarks (same task, several languages)**
- **Vericoding** (Bursuc, Tegmark et al., arXiv 2509.22908, Sep 2025; also listed at the POPL 2026 Dafny workshop). Task: *code + proof synthesis from a given formal spec*. Data: 12,504 specs (3,029 Dafny, 2,334 Verus, 7,141 Lean; 6,174 new). Results: Dafny 82.2%, Verus 44.2%, Lean 26.8%. Claude Opus 4.1 was best on Dafny and GPT-5 was best on Verus and Lean. The authors attribute Verus's lower score partly to type-system complexity, and Lean's to LLM training focused on mathematical theorem proving — [arXiv 2509.22908](https://arxiv.org/pdf/2509.22908); [POPL 2026 Dafny workshop listing](https://popl26.sigplan.org/details/dafny-2026-papers/13/A-benchmark-for-vericoding-formally-verified-program-synthesis). A third-party AlphaXiv page gives Dafny as 67–82%, which differs from the paper's single figure — [AlphaXiv benchmark page](https://alphaxiv.org/benchmarks/mit/vericoding-benchmark)
- **AlgoVeri** (Zhao, Arora et al., arXiv 2602.09464, Feb 2026; ICML 2026). Task: *vericoding of 77 classical algorithms under identical contracts in Dafny, Verus and Lean*. Results: Gemini-3 Flash 40.3% in Dafny; Verus 24.7%; Lean 7.8%. In Verus, models often fail just to produce code that parses; in Lean they fail at proof search — [PMLR v306](https://proceedings.mlr.press/v306/zhao26bm.html); [arXiv 2602.09464](https://arxiv.org/html/2602.09464v2); [ICML 2026 poster](https://icml.cc/virtual/2026/poster/61803)
- **FM-bench / fm-alpaca** (Cao et al., ACL 2025, Jul 2025). Data: 18k instruction pairs over Coq, Lean4, Dafny, ACSL and TLA+ in six tasks (14k fine-tuning, 4k benchmark), evaluated on ten open LLMs including DeepSeek-R1. Findings: LLMs do well at proof segments when given code or detailed proof steps, fine-tuning gave up to about 3× improvement, and formal-data fine-tuning also improved maths, reasoning and coding — [ACL Anthology 2025.acl-long.1310](https://aclanthology.org/2025.acl-long.1310); [arXiv 2501.16207 v4](https://arxiv.org/html/2501.16207v4). Per-language numbers were not obtained (Gap).
- **VerifyThisBench** (arXiv 2505.19271, May 2025; NeurIPS 2026). Task: *end-to-end code + spec + proof* from VerifyThis challenges, across seven tools including Dafny, Frama-C and Verus. o3-mini reached 3.62% zero-shot and 9.37% after verifier-feedback rounds — [arXiv 2505.19271](https://arxiv.org/html/2505.19271v1); [NeurIPS 2026 poster](https://neurips.cc/virtual/2026/poster/139424). VeriContest (May 2026) reports 6.76% for GPT-5.5 and 3.58% for Claude Opus 4.7 end-to-end — [arXiv 2605.08553](https://arxiv.org/pdf/2605.08553)

**Dafny**
- **DafnyBench** (arXiv 2406.08467, Jun 2024; NeurIPS 2024 listing). Task: *proof-hint/annotation generation* for 782 existing Dafny programs (about 53k LOC) that already have specs. Best model/prompt: 68% — [arXiv 2406.08467](https://arxiv.org/html/2406.08467v1); [DafnyBench README](https://github.com/sun-wendy/DafnyBench/blob/main/README.md)
- **Misu et al., FSE 2024.** Task: *synthesise verified Dafny methods (code + spec + proof) from MBPP natural language*, 178 problems. GPT-4 reached 58% with chain-of-thought + retrieved examples, 19% contextless and 10% with signature only. Output: MBPP-DFY-153 (153 verified solutions) — [arXiv 2402.00247](https://arxiv.org/abs/2402.00247v2); [FSE 2024 listing](https://2024.esec-fse.org/details/fse-2024-research-papers/75/Towards-AI-Assisted-Synthesis-of-Verified-Dafny-Methods)
- **Lahiri, FMCAD 2024.** Task: *user-intent formalisation*, i.e. generating Dafny postconditions from informal intent. Generated specs are labelled inconsistent, weakly consistent or strongly consistent against tests, using the 153 MBPP-DFY specs — [arXiv 2406.09757](https://arxiv.org/html/2406.09757v2); [TU Wien repository PDF](https://repositum.tuwien.at/bitstream/20.500.12708/200786/1/Lahiri-2024-Evaluating%20LLM-driven%20User-Intent%20Formalization%20for%20Verificat...-vor.pdf)
- **Annotation generation for Dafny with comments** (arXiv 2601.12845, Jan 2026): Claude Opus 4.5 + GPT-5.2 produced correct pre/post/invariants on 110 programs, using test assertions as oracles to expose incomplete postconditions. The denominator was not captured — [arXiv 2601.12845](https://arxiv.org/html/2601.12845)

**Verus**
- **AutoVerus** (arXiv 2409.13082; v3 Aug 2025). Task: *proof annotation for given Rust code + spec*. Result: >90% of 150 tasks with GPT-4o agents — [arXiv 2409.13082](https://arxiv.org/abs/2409.13082v3). A third-party reproduction gives 91% on VerusBench — [arXiv 2509.25197](https://arxiv.org/pdf/2509.25197)
- **SAFE** (ICLR 2025): 70.50% versus GPT-4o's 24.46% on an expert benchmark. The authors name "the severe lack of data" and say "there is much less proof than code for LLMs to train upon" — [MSR publication page (fetched)](https://www.microsoft.com/en-us/research/publication/automated-proof-generation-for-rust-code-via-self-evolution/)
- **VeruSAGE** (MSR, Dec 2025). Task: *proof annotation* for 849 tasks from eight Verus-verified systems. The best agent/model (from o4-mini, GPT-5, Sonnet 4, Sonnet 4.5) solved >80% — [MSR publication page (fetched)](https://www.microsoft.com/en-us/research/publication/verusage-a-study-of-agent-based-verification-for-rust-systems/)

**ACSL**
- **AutoSpec** (CAV 2024). Task: *specification synthesis sufficient to verify existing C code*. Result: 79% of 251 programs — [Springer](https://link.springer.com/chapter/10.1007/978-3-031-65630-9_16).
- **AutoACSL** (Jun 2026): 98% / 96% with Gemini-3 on 604 programs — [arXiv 2606.20969](https://arxiv.org/pdf/2606.20969).
- **AutoSpec+**: ACL 2026 demo using Frama-C/WP — [ACL 2026 demo PDF](https://aclanthology.org/2026.acl-demo.66.pdf).

**JML**
- **SpecGen.** Task: *spec generation for existing Java*. Result: 279/385 — [arXiv 2401.08807](https://arxiv.org/html/2401.08807v5). Disputed under OpenJML by AutoReSpec, which reports 58.2% SP and 69.2% C on 72 programs — [arXiv 2604.03758](https://arxiv.org/pdf/2604.03758)
- **nl2postcond** (FSE 2024). Task: *NL comment → postcondition assertions*. Generated postconditions were generally correct and discriminating, and caught 64 historical Defects4J bugs according to the MSR page — [MSR publication page (fetched, Jul 2024)](https://www.microsoft.com/en-us/research/publication/formalizing-natural-language-intent-into-program-specifications-via-large-language-models/). **Conflict:** the FSE program page says 70 bugs — [FSE 2024 listing](https://2024.esec-fse.org/details/fse-2024-research-papers/51/Can-Large-Language-Models-Transform-Natural-Language-Intent-into-Formal-Method-Postco)
- **NL2Contract** (arXiv 2510.12702, Oct 2025) checks soundness with a verifier and completeness by mutants, *without* giving the model the implementation — [arXiv 2510.12702](https://arxiv.org/pdf/2510.12702). A Mar 2026 benchmark notes that earlier Python work found about 72% sound postconditions but did not assess completeness — [arXiv 2603.17193](https://arxiv.org/pdf/2603.17193)

**SPARK, Liquid Haskell, Kani**
- SPARK (Marmaragan, GPT-4o): 50.7% annotation completion — [arXiv 2502.07728](https://arxiv.org/abs/2502.07728)
- Liquid Haskell (LHC, fine-tuned 3B model): up to 94% of functions — [ICSE 2025 listing](https://conf.researchr.org/details/icse-2025/icse-2025-research-track/115/Neurosymbolic-Modular-Refinement-Type-Inference)
- Kani: first LLM harness-generation paper in 2026 (HarnessLLM) — [arXiv 2607.22161](https://arxiv.org/pdf/2607.22161)

**Repository scale**
- Vero (arXiv 2608.13522, Aug 2026; Lean 4 only, with projects drawn from Python, Dafny, Verus and Coq repos). GPT-5.5 (xhigh) fully verified 27 of 43 repositories and proved >80% of individual specs, but struggled with shared invariants and lemma libraries — [arXiv 2608.13522](https://arxiv.org/pdf/2608.13522); [Berkeley RDI blog](https://rdi.berkeley.edu/blog/vero)

**Training-data presence**
- The Stack v2 covers 658 languages and more than 3B files, and counts only languages with at least 1,000 files per extension. Per-language counts for Dafny, Ada and Eiffel sit in a gated `language_stats` table that I could not read — [The Stack v2 dataset card](https://huggingface.co/datasets/bigcode/the-stack-v2); [Shape of Code analysis, Jun 2024](https://shape-of-code.com/2024/06/09/quantity-of-source-in-a-given-language/)

### Inferences
- The evidence ranks languages by *vericoding/proof* success, not by *specification-writing* quality. Dafny's lead is consistent across two independent multi-language benchmarks (MIT/vericoding and Princeton/AlgoVeri). It is plausibly explained by simpler syntax and SMT automation (AlgoVeri's explanation), not by corpus size, since Dafny is itself a low-resource language. Training-data share was not measured in this session.
- High numbers for annotation completion (AutoVerus, AutoACSL, LHC) answer "can an LLM make this verify?", not "is the spec what the user meant?". For a spec-document use case, the relevant metrics are intent fidelity and completeness (nl2postcond, Lahiri, NL2Contract, VeriAct), and these are measured only for Python/Java/Dafny and on small function-level problems.
- No benchmark measures LLM generation of *system-level* specifications (state machines, temporal properties) in any of these languages.

### Gaps
- Per-language FM-bench results for Dafny vs ACSL (arXiv and ACL Anthology were blocked).
- DafnyBench per-model breakdown; the exact DafnyBench venue (a NeurIPS 2024 listing exists).
- The ICSE 2025 venue of SpecGen was not confirmed by the sources I saw.
- No LLM benchmarks found for Why3/WhyML, Eiffel, Prusti, Creusot, Stainless, Gobra/Nagini/Viper, Boogie or VeriFast.
- No quantitative corpus-presence data (GitHub repo counts per language, The Stack file counts) was obtained.

---

## Key Question 3: Which offer practical paths to test an implementation written in another language against the spec?

### Takeaway
Only **Dafny** has documented, production-scale evidence of a spec/model being used to test an implementation *in another language*. AWS compiled the Dafny model to Java and ran differential/shadow testing against 10^15 production samples, and Cedar tested Rust against a Dafny (later Lean) model with millions of random inputs nightly. Dafny also has built-in `generate-tests` and compiles to several mainstream targets. **Why3** can extract executable OCaml from a model, but I found no cross-language conformance-testing case. The annotation languages offer strong *same-language* runtime checking (SPARK executable contracts, E-ACSL for C, OpenJML RAC for Java, Eiffel AutoTest, CrossHair/Hypothesis for Python, Kani/bolero for Rust). They cannot directly test a system written in another language.

### Cited Findings
- **Dafny → Java (AWS authorization):** a Dafny engine compiled by a custom readable-Java compiler; differential and shadow testing against 10^15 production samples before a 2024 deployment — [ICSE 2025 PDF](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf)
- **Model vs Rust (Cedar):** differential random testing generates millions of inputs (policies, data, requests) and checks that the model and the Rust production code agree. Property-based testing covers Rust code that has no model. Lean evaluates an input in about 5 µs versus 7 µs for Rust, so millions of tests run nightly — [AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development); [arXiv 2407.01688](https://arxiv.org/pdf/2407.01688). The earlier Dafny model was used the same way — [POPL 2024 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf)
- **Dafny test generation:** `dafny generate-tests` with path or block coverage; DTest turns verifier counterexamples into tests — [Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef); [Amazon Science DTest PDF](https://assets.amazon.science/b9/d4/eeb4fe1a47609f75956dd6fbc0c6/a-toolkit-for-automated-testing-of-dafny.pdf). Dafny `{:test}` methods become Rust `#[test]` functions runnable with `cargo test` (4.8.1) — [v4.8.1 release notes mirror](https://newreleases.io/project/github/dafny-lang/dafny/release/v4.8.1)
- **Dafny-generated libraries used from other languages:** the AWS Encryption SDK is transpiled from Dafny (a .NET target is documented, and a Rust crate exists on docs.rs) — [aws-encryption-sdk-dafny](https://github.com/aws/aws-encryption-sdk-dafny); [docs.rs aws-esdk](https://docs.rs/crate/aws-esdk/1.2.4/source/src/dafny_libraries.rs)
- **Why3:** `why3 extract` produces OCaml from WhyML — [Debian why3 1.8.2 exec.rst](https://sources.debian.org/src/why3/1.8.2-1/doc/exec.rst)
- **Stainless:** verified Scala is translated to C that integrates into an existing C code base (Solar Orbiter STIX) — [NFM 2022 PDF](https://lara.epfl.ch/~kuncak/papers/HamzaETAL22NFM.pdf)
- **SPARK:** contracts are executable and can be checked at run time (`-gnata`, `Assertion_Policy`) while also being proved — [SPARK RM intro](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html); [AdaCore ghost code course](https://learn-latest.adacore.com/courses/advanced-spark/chapters/ghost_code.html)
- **ACSL:** E-ACSL instruments C to check the executable subset of ACSL at run time — [E-ACSL manual 33.0](https://frama-c.com/download/e-acsl/e-acsl-manual-33.0-Arsenic.pdf)
- **JML:** OpenJML `-rac` compiles JML into run-time assertions in Java bytecode — [OpenJML checks](https://www.openjml.org/documentation/checks.shtml)
- **Eiffel:** AutoTest uses contracts as oracles for random and limit testing (165 faults in 39 EiffelBase classes) — [ETH report](https://research-collection.ethz.ch/bitstream/handle/20.500.11850/69581/eth-4849-01.pdf?sequence=1)
- **Kani:** bolero harnesses run both as property-based tests and as Kani proofs — [s2n-quic dev guide](https://aws.github.io/s2n-quic/dev-guide/kani.html)
- **Python:** CrossHair searches for contract counterexamples with symbolic execution and can serve as a Hypothesis backend — [CrossHair GitHub](https://github.com/pschanely/crosshair)
- **.NET:** Code Contracts used Pex to generate tests that respect preconditions, but the toolchain is unsupported on .NET 5+ — [MSR Code Contracts (fetched)](https://www.microsoft.com/en-us/research/project/code-contracts/); [Microsoft Learn](https://learn.microsoft.com/en-us/dotnet/framework/debug-trace-profile/code-contracts)

### Inferences
- The practical cross-language pattern is: **executable model in the spec language → compile/extract to a runnable oracle → differential/property-based testing against the real implementation** (through an FFI, a process boundary or serialised I/O).
  - Dafny has the most direct support (multiple compile targets plus production evidence).
  - Why3 (OCaml extraction) and Stainless (Scala/C) support the pattern with less evidence.
  - The pattern needs the spec to be *executable*. Purely declarative parts (quantifiers over infinite domains, `:|` choice, ghost state) are erased or unavailable at run time, so non-deterministic or underspecified specs need a separate test-oracle formulation (for example a checker predicate rather than a reference function). This is my inference; the Cedar and AWS cases used deterministic models.
- The test-harness glue (input generators, adapters to the system under test) is outside every language here and would be project-specific code. Whatever language is chosen, the conformance-testing layer will involve some home-made convention — the "internal DSL" concern resurfaces at this layer.

### Gaps
- I found no published case of SPARK, ACSL, JML, Verus or Eiffel specs being used to test an implementation in a *different* language.
- I could not confirm the current list of Dafny compile targets or the state of `dafny generate-tests` in 2026 (dafny.org was blocked). evm-dafny (Consensys's Dafny EVM model tested against Ethereum conformance tests) is a likely additional cross-language example but could not be checked because the search budget ran out.
- I found no measurement of how often LLM-generated executable models (in any of these languages) are faithful enough to serve as test oracles.
