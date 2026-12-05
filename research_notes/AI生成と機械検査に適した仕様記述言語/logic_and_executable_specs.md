# Logic-based, constraint, declarative and executable-specification languages as candidates for an AI-generatable, machine-checkable specification language

Research date: 2026-12-05. Method note: all findings below come from web-search abstracts, snippets and index pages. Full-text fetches of arxiv.org, huggingface.co and research.chalmers.se were blocked by this session's network policy. The shared web-search budget ran out before every planned query had run (see "Gaps"). Numbers taken from abstracts or snippets are marked "(abstract/snippet)" where precision matters. Ratings and judgements are labelled as opinion/inference and are kept separate from cited facts.

Criteria key: C1 expressiveness/generality · C2 specification-suited features · C3 LLM training presence and generation performance · C4 checking tools, maturity, licence and maintenance (2026) · C5 ability to test real implementations against the spec · C6 industrial track record · C7 readability and learning cost.

---

## Per-candidate evaluation against C1–C7 (objective)

### Takeaway
None of the candidates scores well on every criterion. The logic formats (SMT-LIB, TPTP/FOL) are mature checkers with industrial weight (AWS Zelkova), but they are poor at modelling state and conformance testing. The constraint and query languages (MiniZinc, ASP, Datalog, OCL) are strong in their own niches and are domain-specific. Executable functional specifications plus QuickCheck (seL4, Quviq/Volvo/Klarna/Dropbox, AWS Cedar with Lean) have the strongest conformance-testing track record. A mainstream-language reference model with Hypothesis, fast-check or jqwik has the strongest LLM evidence (C3/C5). It has weak native specification semantics (C2). Plain mathematical notation is only machine-checkable after translation into a formal dialect such as Z or Isabelle/Lean.

### Cited Findings

#### 1. SMT-LIB (Z3, cvc5)
- C1/C2: SMT-LIB 2.7, by Barrett, Fontaine and Tinelli, is the latest official version. Earlier 2.7 releases are dated 2025-02-05 and 2025-04-09. The reference document revision is dated 2026-03-27. — [smt-lib.org language page, accessed Dec 2026](https://smt-lib.org/language.shtml); [SMT-LIB 2.7 reference r2026-03-27](https://smt-lib.org/papers/smt-lib-reference-v2.7-r2026-03-27.pdf)
- C1/C2: Version 2.7 adds prenex polymorphism in user-defined sorts and functions, and a theory of maps that models higher-order functions (announcement, Feb 2025). — [Announcing Version 2.7 of SMT-LIB, Google Group, Feb 2025](https://groups.google.com/g/smt-lib/c/H_2pGqvgRas)
- C4: cvc5 is distributed under BSD 3-clause. Its finite-field solver is only in a GPL build, which is not built by default. — [cvc5 SMT-COMP 2024 system description](https://homepage.divms.uiowa.edu/~hschrr/smtcomp2024/cvc5.pdf)
- C3: An LLM-driven SMT-fuzzing study found that generators built from summarized grammars "often produced many formulas that neither Z3 nor cvc5 could parse". A correction step raised syntactic validity to near 100% for most theories; real arithmetic was already >90% valid before correction (abstract/snippet). — [Once4All, arXiv 2508.20340, Aug 2025](https://arxiv.org/pdf/2508.20340)
- C3: A 4B Qwen base model produced malformed SMT-LIB on its first attempt and could not localize the fix. After post-training it repaired declarations from Z3 error messages (snippet). — [Sequent-Prover, arXiv 2610.15258, Oct 2026](https://arxiv.org/pdf/2610.15258)
- C3: Feeding Z3 parse errors back to the LLM is used as a standard repair loop in recent pipelines. — [Loop invariant generation with LLM+SMT, arXiv 2508.00419, Aug 2025](https://arxiv.org/pdf/2508.00419); [MANTRA, arXiv 2605.06334, May 2026](https://arxiv.org/pdf/2605.06334)
- C3: Logic-LM used Z3 for satisfiability problems, Prover9 for FOL and Pyke for logic programming. — [Logic-LM, arXiv 2305.12295, May 2023 (EMNLP Findings 2023)](https://arxiv.org/pdf/2305.12295)
- C3: A follow-up found "near 50% performance variation" in tool-executable rates across LLMs. LLMs found Prover9 easiest to target, then Z3, then Pyke (abstract/snippet). — [ALTA 2024 / arXiv 2406.00284, Jun 2024](https://aclanthology.org/2024.alta-1.4.pdf)
- C6: AWS Zelkova encodes IAM/S3 policy semantics into SMT. It "solves a PSPACE-complete problem and is invoked many millions of times daily", and 99% of policy questions are answered in <160 ms. — [Backes et al., FMCAD 2018](https://cs.utexas.edu/~hunt/FMCAD/FMCAD18/papers/paper3.pdf)
- C6: Zelkova scaled from about a thousand SMT invocations a day to about a billion SMT calls a day in five years. — [Rungta, "A Billion SMT Queries a Day", CAV 2022](https://link.springer.com/chapter/10.1007/978-3-031-13185-1_1)
- C6: Zelkova is integrated into Amazon S3, AWS Config, Amazon Macie, AWS Trusted Advisor and Amazon GuardDuty. — [ICST 2020 summary](https://conf.researchr.org/getImage/icst-2020/orig/liana-summary.pdf)

#### 2. First-order logic / TPTP
- C1/C4: TPTP v9.1.0 contains over 26,000 problems from over 50 domains. — [TPTP v9.1.0 announcement, tptp-world group](https://groups.google.com/g/tptp-world/c/PNjDWZctAwE)
- C1/C4: v9.0.0 was the first release with non-classical logic problems (NXF/NHF). — [TPTP v9.0.0 announcement](https://groups.google.com/g/tptp-world/c/bllz1Zqj0qM)
- C4: v9.3.0 was released 20 June 2026, so the library is actively maintained. — [DL mailing list, TPTP v9.3.0, Jun 2026](https://mailman.zih.tu-dresden.de/groups/public/dl/2026/007098.html)
- C4: Vampire has repeatedly won the CASC FOF and LTB divisions. This source dates from 2015 and is outdated for current CASC results. — [The Vampire and the FOOL, arXiv 1510.04821, Oct 2015](https://arxiv.org/pdf/1510.04821)
- C3: In FOLIO, GPT-3.5-Turbo and GPT-4 reach about 93% syntactic validity on NL→FOL translation. Both "are not yet good at translating an NL story to a logically or semantically similar FOL counterpart" (snippet). — [FOLIO, arXiv 2209.00840v3 (2022; EMNLP 2024 version)](https://arxiv.org/html/2209.00840v3)
- C3: FOLIO-based estimates put GPT-4 at about 52% (zero-shot) and 62% (few-shot) NL→FOL accuracy. MALLS-based results claim much higher accuracy. — [Do LLMs Really Struggle at NL-FOL Translation?, arXiv 2511.11816, Nov 2025](https://arxiv.org/html/2511.11816v1)
- C3: The FOLIO and MALLS ground truths are flawed. Re-scoring against corrected labels raises accuracy by 11 to 23 percentage points. — [Fixing FOLIO and MALLS, EMNLP 2026](https://aclanthology.org/2026.emnlp-main.576.pdf)
- C3: A fine-tuned Flan-T5-XXL reached 70% NL→FOL accuracy with predicate lists and outperformed GPT-4o. — [Osnabrück, arXiv 2509.22338, Sep 2025](https://arxiv.org/html/2509.22338v1)
- C3: LogicLLaMA (a fine-tuned LLaMA-7B) matched GPT-4 on NL→FOL at much lower cost. — [LogicLLaMA, arXiv 2305.15541, May 2023](https://web3.arxiv.org/pdf/2305.15541)
- C3: Prover9 FOL was the easiest solver target in the Logic-LM follow-up, and had the smallest gap between execution rate and accuracy. — [ALTA 2024 / arXiv 2406.00284](https://aclanthology.org/2024.alta-1.4.pdf)

#### 3. Prolog
- C3: Prolog and OCaml fall in the "Low" resource tier of The Stack v2. The paper puts the Stack v2 at about 900B tokens across 619 languages (snippet). — [A Taxonomy of Programming Languages for Code Generation, arXiv 2604.00239, Apr 2026](https://arxiv.org/html/2604.00239)
- C3: A separate count finds 658 language labels in the Stack v2 and notes that labelling is coarse. — [shape-of-code, Jun 2024](https://shape-of-code.com/2024/06/09/quantity-of-source-in-a-given-language/)
- C3: RL (GRPO) with a Prolog interpreter as reward set a new state of the art for Prolog generation on GSM8K with a 7B model. Zero-shot accuracy on held-out Rosetta Code / GSM-Symbolic tasks rose from 0.298 to 0.673 (snippet). — [From Reasoning to Code: GRPO for Underrepresented Languages, arXiv 2506.11027, Jun 2025](https://arxiv.org/html/2506.11027v2); [CEUR Vol-4244 paper33](https://ceur-ws.org/Vol-4244/paper33.pdf)
- C3: LLaMA-7B fine-tuned to emit Prolog for GSM8K beat a chain-of-thought baseline. — [arXiv 2309.03667, Sep 2023](https://arxiv.org/pdf/2309.03667); [arXiv 2405.17893, May 2024](https://arxiv.org/pdf/2405.17893)
- C3: Frontier models struggle on the hard subsets of DeonticBench, which has Prolog reference programs. — [DeonticBench, arXiv 2604.04443, Apr 2026](https://arxiv.org/pdf/2604.04443)
- C3: There is no widely adopted Prolog code-generation leaderboard. Studies adapt math datasets or build custom task sets (synthesis of search results). — [PROLONG, arXiv 2610.11592, Oct 2026](https://arxiv.org/pdf/2610.11592); [Prolog as a tool, arXiv 2512.07407, Dec 2025](https://arxiv.org/pdf/2512.07407)
- C5: QuickCheck-style tools exist for Prolog, but the user "has to program possibly fairly sophisticated test generators" (snippet). — [αCheck, arXiv 1704.00617, 2017](https://arxiv.org/pdf/1704.00617)
- C4/C6: Not verified this session (SWI-Prolog licence and maintenance, ISO Prolog status, industrial cases). See Gaps.

#### 4. Datalog (Soufflé; Semmle QL / CodeQL)
- C1/C6: Soufflé targets static program analysis (points-to, taint and security analyses) on codebases with millions of lines. Oracle's security analysis (DOOP) is a large Soufflé program. — [oracle/souffle wiki](https://github.com/oracle/souffle/wiki)
- C6: Soufflé is reportedly used in production by AWS for virtual network security analysis. This is a single academic source and not confirmed by AWS. — [Subotić, UCL PhD thesis](https://discovery.ucl.ac.uk/10067190/1/Subotic_10067190_thesis.pdf)
- C4: Soufflé is described as an "industrial-strength Datalog solver". Its compile-to-C++ design underlies newer static-analysis engines. — [Making Formulog Fast, arXiv 2408.14017, Aug 2024](https://arxiv.org/html/2408.14017v3)
- C1/C6: Semmle's QL compiles to Datalog and runs on a relational database. Classes are logical properties over sets of values, and subclassing is implication. QL static analyses "scale to millions of lines of code". — [Avgustinov et al., ECOOP 2016](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2016.2)
- C3: LLMs "often lack enough DSL knowledge, resulting in uncompilable queries" when generating CodeQL. — [MoCQ, arXiv 2504.16057, Apr 2025](https://arxiv.org/html/2504.16057v3)
- C3: QLCoder, an agentic system on Claude Code, ran on 176 CVEs in 111 Java projects. It reached 100% query compilation and 53.4% success, against 19% and 0% for the best agentic baseline (Gemini CLI). Its F1 was 0.7, against 0.048 for IRIS and 0.073 for stock CodeQL. — [QLCoder, arXiv 2511.08462, Nov 2025](https://arxiv.org/html/2511.08462v1)
- C3: The QRS multi-agent framework reports 90.6% detection accuracy on 20 historical PyPI CVEs. — [QRS, arXiv 2602.09774, Feb 2026](https://www.arxiv.org/pdf/2602.09774)

#### 5. Answer Set Programming (clingo / Potassco)
- C4: clingo is written in C++ and released under MIT. The licence changed to MIT in 5.2.0. — [Potassco guide](https://potassco.org/guide/); [clingo releases](https://github.com/potassco/clingo/releases)
- C4: PyPI lists clingo 5.8.3. A guide "for clingo version 6" is marked work in progress. — [PyPI clingo](https://pypi.org/project/clingo); [Potassco guide](https://potassco.org/guide/)
- C3: Few-shot prompting turned natural-language logic puzzles into "reasonably complex" ASP programs. Most errors were simple enough for humans to fix. The evaluation covered logic-grid puzzles only. — [Ishay, Yang, Lee, KR 2023](https://proceedings.kr.org/2023/37/); [arXiv 2307.07699](https://arxiv.org/abs/2307.07699v1)
- C3: LLASP, a Gemma-2B model fine-tuned on fundamental ASP patterns, reportedly beats "significantly larger and more powerful LLMs" on syntactic and semantic accuracy (authors' claim). — [LLASP, arXiv 2407.18723, Jul 2024 (KR 2024)](https://arxiv.org/abs/2407.18723); [JIIS extension, 2025](https://link.springer.com/article/10.1007/s10844-025-01017-4)
- C3: Earlier LLM+ASP methods are "one-shot translators requiring task-specific engineering, without mechanisms to recover from generation errors". This 2026 work adds a self-correction loop. — [LLM+ASP, arXiv 2604.27960, Apr 2026](https://arxiv.org/html/2604.27960)
- C3: BLAST is a 2026 benchmark for LLM-generated ASP using Clingo/DLV (title and abstract only). — [BLAST, arXiv 2604.22306, Apr 2026](https://www.alphaxiv.org/abs/2604.22306)
- C6: Industrial ASP applications cover configuration, diagnosis and repair, planning, and classification. ASP configured parts of a Siemens railway safety system where specialised configurators had failed on hard real-world instances. — [KI journal article on industrial ASP, 2018, DOI 10.1007/s13218-018-0548-6](https://link.springer.com/10.1007/s13218-018-0548-6)

#### 6. MiniZinc
- C4: The MiniZinc compiler and IDE are licensed under Mozilla Public License 2.0. — [minizinc.org/license](https://minizinc.org/license)
- C4: MiniZinc is developed at Monash University with support from OPTIMA. 2.9.0 was released 11 Feb 2025, 2.9.5 on 23 Jan 2026, and 2.10.1 (latest) on 31 Aug 2026. — [minizinc.org](https://minizinc.org/); [changelog 2.9.0](https://docs.minizinc.dev/en/2.9.0/changelog.html); [Zenodo 2.9.5](https://zenodo.org/records/8012425/latest)
- C3: On Text2Zinc, basic prompting reached about 19% execution accuracy and about 6% solution accuracy. The best compositional multi-call method reached about 60% execution and 22% solution accuracy (search summary of the paper). — [Text2Zinc, arXiv 2503.10642, Mar 2025](https://arxiv.org/html/2503.10642v1)
- C3: On the same 101 problems, Python-based frameworks (CPMpy and others) reached up to 65% accuracy, against a maximum of 50% for MiniZinc. Inference-time methods raised accuracy to about 70%. The expanded v3 (DCP-Bench-Open) reports up to 91%. — [CP-Bench, arXiv 2506.06052v1, Jun 2025](https://arxiv.org/html/2506.06052v1); [v3](https://arxiv.org/html/2506.06052v3)
- C3: After the benchmark's ambiguities and ground-truth errors were fixed, the agentic CP-Agent (CPMpy) solved all 101 problems. — [CP-Agent, arXiv 2508.07468, Aug 2025](https://arxiv.org/html/2508.07468v2)
- C3: Agent-per-global-constraint MiniZinc generation has been evaluated on Text2Zinc (scores not retrieved). — [arXiv 2509.08970, Sep 2025](https://arxiv.org/html/2509.08970v1)
- C6: No industrial case evidence was found in this session. See Gaps.

#### 7. OCL (Object Constraint Language)
- C3: GPT-4 produces more valid and correct OCL when the prompt contains only the UML classes on relevant paths than when it contains the full model. — [PathOCL, arXiv 2405.12450, May 2024](https://arxiv.org/html/2405.12450v1)
- C3: Six LLMs were evaluated on the PathOCL dataset with outputs checked by the USE tool. The models included GPT-5 and Claude Sonnet 4.5. "LLMs still frequently produce erroneous OCL", and advanced prompting helps only partially (abstract/snippet). — [Why Do LLMs Fail at OCL Generation? A Graph Reasoning Perspective, ESEM 2026 (LIPIcs vol. 394)](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf); [arXiv 2609.26122](https://arxiv.org/pdf/2609.26122)
- C3: OCL and Alloy generation has been evaluated with GPT-4o, GPT-4o-mini, DeepSeek-coder and Llama 3.1. — [arXiv 2603.05278, Mar 2026](https://arxiv.org/html/2603.05278v1)
- C3/C6: A model fine-tuned for OCL generation in automotive resource allocation showed higher semantic similarity than GPT-4 Turbo and Gemini 1.5 Pro (academic thesis). — [TUM mediaTUM thesis](https://mediatum.ub.tum.de/doc/1760400/1760400.pdf)
- C5: In an agile MDE pipeline, OCL invariants and pre/postconditions on a UML class diagram drive GPT-4 generation of Java/Python code. — [Sadik et al., "Coding by Design", arXiv 2310.04304, Oct 2023](https://arxiv.org/pdf/2310.04304v1.pdf)
- C3: Open LLMs (Mistral, DeepSeek) have been used to extract OCL from Java and Python code. — [Siala & Lano, CEUR Vol-4122](https://ceur-ws.org/Vol-4122/paper2.pdf)
- C4 (context): OMG adopted SysML v2.0 and KerML 1.0 in July 2025. Their textual syntax "includes a standard expression language". No source checked in this session confirms whether OCL is replaced. — [OMG press release, 21 Jul 2025](https://www.omg.org/news/releases/pr2025/07-21-25.htm); [OMG SysML v2 page](https://www.omg.org/sysml/sysmlv2/)

#### 8. K framework
- C1/C6: K semantics exist for C, Java, EVM, JavaScript and x86-64. The K Framework and these semantics were open-sourced under the UIUC licence (2019 source; the current licence is unverified). — [ConsenSys/RV, "User Experience with Language-Independent Formal Verification", arXiv 1912.02951, Dec 2019](https://arxiv.org/pdf/1912.02951)
- C1/C5: One language-independent verifier serves C, Java and JavaScript with no language-specific code beyond each language's formal semantics. KJS (ECMAScript 5.1) is described as the most complete and thoroughly tested formal JavaScript semantics. — [Chen, Park, Roşu, ISoLA 2018](https://fsl.cs.illinois.edu/publications/chen-park-rosu-2018-isola.pdf)
- C5/C6: RV-Match is a commercial dynamic-analysis tool generated automatically from the K semantics of C. It detects more undefined behaviours than C-specific tools (vendor/academic claim). This came from a search snippet; which of these two K papers it comes from was not confirmed. — [Roşu, Marktoberdorf 2017 lecture notes](https://fsl.cs.illinois.edu/publications/rosu-2017-marktoberdorf.pdf); [Chen, Park, Roşu, ISoLA 2018](https://fsl.cs.illinois.edu/publications/chen-park-rosu-2018-isola.pdf)
- C6: Runtime Verification uses KEVM commercially to verify Ethereum smart contracts. — [Runtime Verification, "K Framework – An Overview"](https://runtimeverification.com/blog/k-framework-an-overview)
- C6: KEVM has verified MakerDAO contracts and underpins the Firefly tool. — [2022 talk slides](https://persons.iis.nsk.su/files/persons/pages/rustep23jun22vasildyadov.pdf)
- C4: K 7.0 was released in April 2024. The GitHub release list shows v7.0.117. The current repository page shows "Copyright (c) Runtime Verification, Inc." — [RV blog, K 7.0](https://runtimeverification.com/blog/k-7-0-improving-k-for-ecosystem-tool-developers); [runtimeverification/k releases](https://www.github.com/runtimeverification/k/releases); [repo](https://www.github.com/runtimeverification/k)
- C3: No study of LLMs generating K definitions was found. See Gaps.

#### 9. Functional / rewriting executable specifications (seL4 Haskell, Erlang QuickCheck by Quviq, Cedar's Lean model)
- C6/C5: In seL4, a Haskell prototype was "the central reference model throughout the duration of the project". It was used as an executable specification and connected by refinement proofs in Isabelle/HOL to the abstract spec and to the C code. — [Klein, Derrin, Elphinstone, ICFP 2009 experience report](https://www.trustworthy.systems/publications/nictaabstracts/Klein_DE_09_2.abstract); [Klein et al., SOSP 2009](https://trustworthy.systems/publications/papers/Klein_EHACDEEKNSTW_09.pdf); [Cock, Klein, Sewell, 2008](https://cgi.cse.unsw.edu.au/~kleing/papers/Cock_KS_08.pdf)
- C5/C6: For Volvo Cars, Quviq turned over 3,000 pages of AUTOSAR text specifications into QuickCheck models. The models were tested against implementations from several vendors and exposed over 200 issues. The authors call the approach "more efficient, more effective, and more correct" than the earlier manual approach. — [Arts, Hughes et al., "Testing AUTOSAR software with QuickCheck", ICSTW 2015](https://research.chalmers.se/en/publication/219899)
- C5 (effort data): Building the CAN model took about 12 weeks. The models were roughly 1,500–2,000 lines against about 15,000 lines of C. Tests run against three vendors' already-tested implementations found deviations in each. — [Arts, Erlang Factory London 2011 slides](https://www.erlang-factory.com/upload/presentations/406/ThomasArts_ErlangFactoryLondon2011.pdf)
- C6: Hughes describes the Volvo AUTOSAR work as "the largest QuickCheck project to date". — [Hughes, "Experiences with QuickCheck: testing the hard stuff and staying sane", 2016](https://research.chalmers.se/en/publication/232550); [Mostowski, Arts, Hughes, arXiv 1703.06574, 2017](https://arxiv.org/abs/1703.06574)
- C5/C6 (Klarna): QuickCheck parallel-state-machine testing found five race conditions in dets (part of mnesia) "with relatively little effort". Two may explain production failures that Klarna had seen about every other month. — [Hughes & Bolinder, "Testing a database for race conditions with QuickCheck", Erlang Workshop 2011](https://research.chalmers.se/en/publication/150540); [Hughes, "How I found 5 race conditions", slides](https://www.erlang-factory.com/upload/presentations/427/HowIfound5raceconditions--JohnHughes.pdf)
- C5/C6 (Dropbox): A QuickCheck model of file synchronization used a technique for testing nondeterministic systems without exposing internal choices. It found surprising behaviour, for example "Dropbox can (briefly) delete a newly created file", and Dropbox's team reproduced the behaviours. — [Hughes, Pierce, Arts, Norell, "Mysteries of Dropbox", ICST 2016](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf)
- C5/C6 (AWS Cedar, same pattern with Lean): Cedar's Lean models are executable specifications with proved properties. Millions of random inputs are sent nightly to both the Lean model and the Rust production code (differential random testing, DRT). Lean takes about 5 µs per input against 7 µs for Rust. A release is blocked unless model, proofs and DRT are up to date. — [How We Built Cedar, arXiv 2407.01688, Jul 2024](https://arxiv.org/pdf/2407.01688); [AWS Open Source Blog, "Lean into verified software development", 2024](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)
- C5: With an earlier Dafny model, Cedar found 25 bugs through DRT and 4 through failed proof attempts. — [POPL'24 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf)
- C3: The Stack (v1) has 64 GB of Python, about 1 GB of OCaml and 0.5 GB of Scheme/Racket. LLMs "generate poor quality programs in low-resource languages". MultiPL-T fine-tuning doubled MultiPL-E performance for Racket and OCaml. — [Cassano et al., MultiPL-T, arXiv 2308.09895 (OOPSLA 2024)](https://arxiv.org/html/2308.09895v6)
- C3: FPBench (721 tasks in Scala, Haskell and OCaml) evaluated GPT-3.5, GPT-4o and GPT-5. Purely functional languages (Haskell, OCaml) still show higher error rates than hybrid or imperative ones. LLMs often write non-idiomatic, imperative-style functional code. GPT-5 scores about 3× GPT-3.5. — ["Perish or Flourish?", arXiv 2601.02060, Jan 2026](https://arxiv.org/pdf/2601.02060v1)
- C3: Knowledge of imperative languages from pre-training "may not transfer well" to Haskell code completion. — [van Dam et al., arXiv 2403.15185, Mar 2024](https://arxiv.org/html/2403.15185v1)
- C6/C7: Developers at Jane Street (an OCaml shop) use PBT mainly on components of complex systems. A common difficulty is producing effective input distributions. — [Goldstein et al., "Property-Based Testing in Practice", ICSE 2024](https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice); [ICSE 2024 page](https://conf.researchr.org/details/icse-2024/icse-2024-research-track/90/Property-Based-Testing-in-Practice)

#### 10. Executable reference model in a mainstream language plus property-based testing (Python/Hypothesis, TypeScript/fast-check, Java/jqwik)
- C3/C5: An agent read type annotations, docstrings, names and comments, inferred properties and wrote Hypothesis tests across 100 popular Python packages. It reported "hundreds of potential bugs" (e.g., NumPy, SciPy, Pandas); manual review confirmed genuine bugs "with few false alarms". The confirmed count was not in the snippets. The authors include Anthropic staff. — [Maaz, DeVoe, Hatfield-Dodds, Carlini, "Agentic Property-Based Testing", arXiv 2510.09907, Oct 2025](https://arxiv.org/abs/2510.09907v1); [Anthropic red-team write-up, 2026](https://red.anthropic.com/2026/property-based-testing)
- C3/C5: LLM-driven PBT found 45 previously unknown bugs, with 32 fixes merged, in widely used Python libraries. — [ACL 2026 Findings](https://aclanthology.org/2026.findings-acl.683.pdf)
- C3: PBT-Bench contains 100 curated PBT problems across 40 Python libraries. — [arXiv 2605.15229, May 2026](https://arxiv.org/html/2605.15229v3)
- C3: Spec-Driven PBT derives semantic invariants from code specifications (title/abstract only). — [arXiv 2611.15920, Nov 2026](https://arxiv.org/pdf/2611.15920)
- C3 (older models): On 40 Python API methods, the best model and prompt needed about 2.4 samples per valid and sound PBT. GPT-4 synthesized correct PBTs for 21% of the properties extractable from API documentation. — [Vikram, Lemieux, Sunshine, Padhye, arXiv 2307.04346 (v1 Jul 2023, v2 Jul 2024)](https://arxiv.org/abs/2307.04346v2)
- C3/C5: nl2postcond had LLMs turn natural-language comments into postconditions written as assertions in the target language (Python/Java). The postconditions discriminated 70 buggy methods covering 64 historical Defects4J bugs. — [Endres et al., FSE 2024, arXiv 2310.01831](https://arxiv.org/abs/2310.01831v2); [Microsoft Research page](https://www.microsoft.com/en-us/research/publication/formalizing-natural-language-intent-into-program-specifications-via-large-language-models/)
- C4/C6: In the ICSE 2024 study, maintainers estimated about half a million Hypothesis users, which is about 4% of Python users. — [Goldstein et al., ICSE 2024](https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice)
- C4: Hypothesis is the leading Python PBT framework. One study analysed 367 PBTs in 244 Python projects. — [UFMG empirical study (listed 2026/2027)](https://homepages.dcc.ufmg.br/~mtov/pub/2027-esem-pbt-python.pdf)
- C5: A corpus study covered 426 Python programs that use Hypothesis. Across 40 projects with mutation testing, each PBT killed about 50× as many mutants as the average unit test (snippet; attribution to this exact paper not fully confirmed). — [OOPSLA 2025, SPLASH page](https://2025.splashcon.org/details/OOPSLA/102)
- C5: A study of 87 Hypothesis PBTs in 7 projects found 39.1% used custom generators and none used custom shrinking. — [TU Delft thesis, 2025](https://repository.tudelft.nl/record/uuid:aa9cc98d-032f-4544-9447-d6e24bb8ebd2)
- C4: Debian packages Hypothesis 6.140.2, so the project is actively released (date not captured). — [Debian sources, python-hypothesis 6.140.2](https://sources.debian.org/src/python-hypothesis/6.140.2-1/hypothesis-python/docs/usage.rst)
- C2 (limitation evidence): Nondeterministic systems needed a special modelling technique in the Dropbox study, so that the system's internal choices did not have to be exposed. — [Mysteries of Dropbox, ICST 2016](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf)

#### 11. Plain mathematical notation (FOL plus set theory) and how to machine-check it
- C3: Few-shot LLMs (2022) translated 25.3% of competition maths problems perfectly into Isabelle/HOL. Using the autoformalized statements raised MiniF2F proof rate from 29.6% to 35.2%. — [Wu et al., "Autoformalization with LLMs", NeurIPS 2022](https://proceedings.neurips.cc/paper_files/paper/2022/hash/d0c6bc641a56bebee9d985b937307367-Abstract.html); [Cambridge repository](https://www.repository.cam.ac.uk/handle/1810/347541) — outdated: 2022 models.
- C3: NL→FOL is syntactically easy for LLMs (about 93% valid) but semantically hard (about 52–68%, with disputed benchmarks). See the FOLIO findings above. — [FOLIO](https://arxiv.org/html/2209.00840v3); [arXiv 2511.11816](https://arxiv.org/html/2511.11816v1)
- C4: Z notation (ISO standard, 2002) is the closest standardized "maths in LaTeX" specification notation. Its formal semantics are written in Z itself. — [comp.specification.z FAQ (last modified 2006)](https://ftp.cs.utoronto.ca/pub/usenet/comp.answers/z-faq)
- C4: Spivey's fuzz type-checks Z written in LaTeX markup and has an MIT-licensed GitHub release. — [Spivoxity/fuzz](https://github.com/Spivoxity/fuzz)
- C4: Community Z Tools (CZT) is an open-source Java framework for Z tools with a unified LaTeX markup. — [CZT LaTeX page](https://czt.sourceforge.net/latex/index.html)
- C4/C5: ProZ extends the ProB animator and model checker to Z specifications, using fuzz to extract the formal spec from a LaTeX file. — [ProZ, ProB wiki](https://prob.hhu.de/w/index.php?title=ProZ)

#### Japanese industrial cases (C6, cross-cutting)
- IPA has published formal-methods reports: a 2013 survey of successful upstream specification cases, a 2013 case report (space-system specification validation, railway functional-safety certification, security verification with formal methods), and a 2012 experiment applying Event-B to an operational information system. The mapping of each URL to each report was not verified. — [IPA formal methods report (keishikisyuho)](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf); [IPA archive 000039241](https://www.ipa.go.jp/archive/files/000039241.pdf); [IPA archive 000045270](https://www.ipa.go.jp/archive/files/000045270.pdf)
- No Japanese industrial case was found for any in-scope language (SMT-LIB, TPTP, Prolog, Datalog, ASP, MiniZinc, OCL, K, Haskell/Erlang QuickCheck, Hypothesis). An IPSJ SES 2015 paper on partial, incremental use of formal specification and test generation exists (snippet-level only). — [IPSJ SES2015046](https://ipsj.ixsq.nii.ac.jp/record/144928/files/IPSJ-SES2015046.pdf)

### Inferences
(Opinion and synthesis based on the cited findings above. Ratings: ◎ strong, ○ adequate, △ weak or partial, × unsuitable, ? insufficient evidence.)

**Summary rating table (opinion)**

| Candidate | C1 Generality | C2 Spec features | C3 LLM presence/perf | C4 Tools/maturity 2026 | C5 Test impl. vs spec | C6 Industry | C7 Readability/learning |
|---|---|---|---|---|---|---|---|
| SMT-LIB | ○ Many-sorted FOL with theories, polymorphism and maps in 2.7; no native state or time | △ Quantifiers, functions and datatypes; no modules or temporal notions | △ Small models emit malformed SMT-LIB; parse-error repair loops are standard; corpus size unknown | ◎ Z3/cvc5, standard revised Mar 2026, cvc5 BSD-3 | △ Not a test vehicle by itself; used as a solver back-end for harnesses | ◎ Zelkova handles about a billion queries a day at AWS | × S-expression solver interchange format, not meant for humans |
| FOL / TPTP | ◎ FOL through HOL and non-classical logics | ○ Quantifiers and predicates; sets and state must be axiomatized | ○/△ NL→FOL about 93% syntactic and about 52–68% semantic; Prover9 easiest solver target | ◎ 26k+ problems, v9.3.0 Jun 2026, strong ATPs | × No route from axioms to running code | △ Industrial use mostly indirect (prover back-ends); no direct cases found | ○ Maths-like for logicians; TPTP ASCII syntax is awkward |
| Prolog | ○ Turing-complete and executable | △ Relations and nondeterminism via backtracking; closed world, cut and operational "how" leak in; no types or temporal notions | △ Stack v2 "Low" tier; RL needed to lift accuracy (0.298→0.673); no standard benchmark | ? Not verified this session | △ Usable as an executable oracle; PBT generators must be hand-written | ? Not verified this session | △ Declarative reading is clean, procedural reading is subtle |
| Datalog (Soufflé / CodeQL) | △ Recursive queries over finite relations (domain-specific) | △ Relations and recursion; no state, time or general functions | △ Raw LLMs produce uncompilable queries; agentic tooling reaches 100% compile and 53% success | ○ Soufflé is "industrial-strength"; maintenance and licence not verified | △ Analyses code and data; does not drive behavioural tests | ◎ Semmle/CodeQL, Oracle DOOP, AWS (single source) | ○ Small syntax |
| ASP (clingo) | △/○ Combinatorial search and configuration; grounding limits domains | ○ Choice rules give nondeterminism; constraints and aggregates are declarative | △ Simple errors in few-shot output; a fine-tuned 2B model beats large LLMs | ◎ MIT, 5.8.x, clingo 6 in progress | △ Can serve as a validity oracle for configurations | ○ Siemens railway configuration | △ Semantics (stable models) are non-obvious |
| MiniZinc | △ Finite-domain CSP/COP (domain-specific) | ○ Sets, arrays, bounded quantifiers, global constraints; no state or time | △ About 19%→60% execution accuracy; trails Python CPMpy (50% vs 65%) | ◎ MPL-2.0, 2.10.1 Aug 2026 | △ Can check whether outputs satisfy constraints (inference) | ? None found this session | ○ Maths-like |
| OCL | △ Tied to UML/MOF models | ○/◎ Invariants, pre/post, collections and quantifiers; no temporal notions | △/× Frontier models (GPT-5, Sonnet 4.5) still often wrong (ESEM 2026) | △ USE tool alive; ecosystem trend (SysML v2 own expression language) unclear | △ Constraints feed code generation; runtime checking not evidenced here | △ Academic and automotive thesis only in this session | ○ For UML users |
| K framework | ○ Defines any language or system semantics (C, Java, JS, EVM, x86-64) | ○ Configurations and rewrite rules capture nondeterminism; operational rather than abstract | × No LLM evidence; tiny corpus (inference) | ○ K 7.x maintained by Runtime Verification; licence currently unclear | ○ Semantics are executable, e.g., RV-Match from C semantics | ○ Niche: blockchain (KEVM), RV-Match | × Steep learning curve (opinion) |
| Haskell/OCaml/Erlang executable spec + QuickCheck | ◎ General-purpose | ○ ADTs, purity, properties as ∀ (tested by sampling); state via models | △/○ OCaml about 1 GB vs Python 64 GB in the Stack; FP error rates higher | ◎ Mature compilers and QuickCheck ecosystem | ◎ AUTOSAR 200+ issues, Klarna races, Dropbox, seL4 reference model, Cedar DRT | ◎ seL4, Volvo, Klarna, Dropbox, AWS (Lean) | △ FP learning cost |
| Mainstream reference model + PBT (Hypothesis / fast-check / jqwik) | ◎ General-purpose | △ No native sets-as-maths, logical quantifiers, refinement or underspecification; PBT libraries add generators and state machines | ◎ Largest corpus; agentic PBT finds real bugs at scale; nl2postcond caught 64 bugs | ◎ Hypothesis widely used (about 500k users) | ◎ Direct execution against the implementation; PBT kills about 50× more mutants (snippet) | ○ Widespread PBT use; few documented "spec-as-Python-model" industrial cases | ◎ Readable to engineers, but intent mixes with "how" |
| Plain maths notation (FOL + set theory) | ◎ Anything formalizable | ◎ Sets, relations, functions and quantifiers; state and time by convention | ○ Heavy maths in training data, but checkable translation weak (25.3% in 2022; FOL about 52–68%) | × Not checkable as-is; becomes checkable only via Z (fuzz, CZT, ProZ) or autoformalization into Isabelle/Lean | × None directly; △ via a Z animator | ? Industrial Z cases not gathered this session | ◎ for maths-literate readers; conventions are ambiguous |

- The strongest evidence for "test real implementations against a spec" (C5/C6) belongs to executable models plus random/property-based testing: Volvo AUTOSAR, Klarna, Dropbox, seL4's Haskell model and Cedar's Lean DRT. This holds whatever the model language is (Erlang, Haskell, Lean). The language matters less than having (a) an executable model, (b) generators and (c) a conformance relation that tolerates nondeterminism.
- The strongest LLM evidence (C3) is for Python/mainstream PBT. It concerns finding bugs from inferred properties, not writing complete system specifications. No study found compares LLMs writing a full system specification across these languages.
- The logic and constraint formats are best treated as checking back-ends (SMT, ATP, CP, ASP solvers) that a specification language compiles to or calls. They are not good vehicles for writing specification documents themselves (C7, C2 state/temporal gaps).

### Gaps
- Per-language corpus sizes in The Stack v2 (Prolog, Haskell, OCaml, Erlang, SMT-LIB, TPTP, MiniZinc, OCL, K, Datalog) were not obtained. huggingface.co and arxiv.org full text were blocked, and the search budget was exhausted. Only Stack v1 numbers (Python 64 GB, OCaml about 1 GB, Racket 0.5 GB) and the "Low" tier label for Prolog/OCaml were found.
- No head-to-head benchmark was found in which LLMs write the same system specification in several of these languages and are scored on semantic correctness.
- No study of LLMs generating K definitions was found. No NL→Datalog/Soufflé benchmark could be searched (budget exhausted).
- Not verified this session (background knowledge only; verify before use):
  - Z3's licence (believed MIT) and Soufflé's licence (believed UPL).
  - SWI-Prolog's licence (believed BSD-2) and ISO Prolog (believed ISO/IEC 13211-1:1995).
  - The OMG OCL 2.4 date (believed Feb 2014) and Eclipse OCL maintenance status.
  - Hypothesis's licence (believed MPL-2.0).
  - The stateful/model-based testing APIs: Hypothesis `RuleBasedStateMachine` with `@invariant`/`@precondition`, fast-check `fc.commands`/`modelRun`, and jqwik stateful actions.
  - Ericsson Media Proxy QuickCheck results, Prolog industrial cases, MiniZinc industrial cases, Z industrial cases (e.g., IBM CICS), and seL4's 2026 status.
- The current K licence is unclear: a 2019 source says UIUC, while the current repository page shows an RV copyright line.
- The confirmed bug count in the Agentic PBT paper was not retrievable from snippets.
- Text2Zinc numbers come from a search-tool summary of the paper, not a direct table read.

---

## Which candidates are genuinely general specification vehicles versus domain-specific?

### Takeaway
Only the general logics (FOL/TPTP, SMT-LIB, maths notation) and the general executable languages (Prolog, Haskell/OCaml/Erlang, mainstream languages, and K for semantics) impose no restriction on the target system. The logics lack built-in notions of state, time and modules. The executable languages lack native logical specification constructs. Datalog, ASP, MiniZinc and OCL are domain-specific by design: deductive queries, combinatorial search/configuration, finite-domain constraint optimization, and constraints over UML/MOF models respectively.

### Cited Findings
- SMT-LIB 2.7 is a many-sorted logic with theories, polymorphism and a theory of maps. It is a solver-interchange standard. — [smt-lib.org](https://smt-lib.org/language.shtml); [2.7 announcement, Feb 2025](https://groups.google.com/g/smt-lib/c/H_2pGqvgRas)
- TPTP covers classical FOL through higher-order logic and, since v9.0.0, non-classical logics, with 26,000+ problems across 50+ domains. — [TPTP v9.0.0](https://groups.google.com/g/tptp-world/c/bllz1Zqj0qM); [TPTP v9.1.0](https://groups.google.com/g/tptp-world/c/PNjDWZctAwE)
- Soufflé's stated purpose is static program analysis. QL compiles to Datalog over relational data. — [souffle wiki](https://github.com/oracle/souffle/wiki); [QL, ECOOP 2016](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.ECOOP.2016.2)
- Industrial ASP is concentrated in configuration, diagnosis/repair, planning and classification. — [KI 2018](https://link.springer.com/10.1007/s13218-018-0548-6)
- MiniZinc benchmarks (Text2Zinc, CP-Bench) are all optimization or satisfaction problems. — [Text2Zinc, Mar 2025](https://arxiv.org/html/2503.10642v1); [CP-Bench, Jun 2025](https://arxiv.org/html/2506.06052v1)
- OCL constraints are attached to UML class models. LLM studies supply the UML model as context. — [PathOCL, May 2024](https://arxiv.org/html/2405.12450v1); [Coding by Design, Oct 2023](https://arxiv.org/pdf/2310.04304v1.pdf)
- K has been used to give full semantics to C, Java, JavaScript, EVM and x86-64, which supports its generality as a semantics framework. — [arXiv 1912.02951](https://arxiv.org/pdf/1912.02951); [ISoLA 2018](https://fsl.cs.illinois.edu/publications/chen-park-rosu-2018-isola.pdf)
- Executable functional models have specified an OS kernel (seL4), AUTOSAR automotive basic software, a distributed file synchronizer (Dropbox), a database (dets/mnesia) and an authorization language (Cedar, in Lean). — [seL4 ICFP 2009](https://www.trustworthy.systems/publications/nictaabstracts/Klein_DE_09_2.abstract); [AUTOSAR 2015](https://research.chalmers.se/en/publication/219899); [Dropbox 2016](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf); [Klarna 2011](https://research.chalmers.se/en/publication/150540); [Cedar 2024](https://arxiv.org/pdf/2407.01688)

### Inferences
- General (no target restriction): FOL/TPTP, SMT-LIB (bounded by decidability and its theories), plain maths, Prolog, Haskell/OCaml/Erlang, mainstream languages plus PBT, and K (general for operational semantics of languages and systems).
- Domain-specific: Datalog (queries and static analysis), ASP (NP-type search and configuration), MiniZinc (finite-domain CSP/COP), OCL (UML/MOF model constraints). These fail requirement (c) as primary specification languages. They remain useful as sub-languages or back-ends (e.g., a configuration rule base in ASP, a schedule-validity check in MiniZinc).
- The "general" candidates split in two:
  - Logics: what, not how. They are rich in quantifiers, sets and relations, and weak on state, time and executability, so weak for conformance testing.
  - Executable languages: how creeps in. They are strong for conformance testing and weak at underspecification and quantifiers. The industrial pattern that works (seL4, Cedar) pairs an abstract logical spec (Isabelle, Lean) with an executable model plus differential or property-based testing.

### Gaps
- No source was found that systematically classifies these languages' expressiveness for system specification with state and temporal properties. The classification above is the researcher's synthesis.
- Temporal extensions (e.g., telingo for ASP) and Soufflé ADTs were not verified this session.

---

## Is there evidence that a heavily-trained mainstream language for executable specs yields better LLM output than a dedicated spec language, and what is lost?

### Takeaway
The evidence is mixed and indirect. A same-task comparison (CP-Bench) favours Python-embedded constraint modelling over MiniZinc (65% vs 50%), and corpus volume correlates with LLM quality (MultiPL-T, FPBench). However, two results show that a mainstream host language alone does not win: Rust-embedded Verus scored below dedicated Dafny (44% vs 82%), and the Python-based Pyke rule engine was the hardest target in Logic-LM. What is lost with mainstream executable specifications is native underspecification and nondeterminism, true quantification (sampled rather than proved), and abstraction from implementation. Industrial practice (seL4, Cedar) recovers these by pairing the executable model with a proof-oriented spec.

### Cited Findings
- On the same 101 constraint problems, Python-based frameworks reached up to 65% accuracy against a maximum of 50% for MiniZinc. — [CP-Bench, arXiv 2506.06052v1, Jun 2025](https://arxiv.org/html/2506.06052v1)
- After the benchmark was clarified, an agentic CPMpy (Python) approach solved all 101 problems. — [CP-Agent, Aug 2025](https://arxiv.org/html/2508.07468v2)
- Off-the-shelf LLMs succeeded at verified code generation 82.2% of the time in Dafny, 44.2% in Verus/Rust and 26.8% in Lean, across 12,504 specs. The authors attribute Verus's gap partly to ghost versus native types and overflow handling, and Lean's partly to training focused on theorem proving. — [Vericoding benchmark, arXiv 2509.22908, Sep 2025](https://arxiv.org/html/2509.22908v1)
- In the Logic-LM follow-up, LLMs found Prover9 (FOL) easiest to target, then Z3, then Pyke (a Python-based logic-programming engine). — [ALTA 2024 / arXiv 2406.00284](https://aclanthology.org/2024.alta-1.4.pdf)
- Low-resource languages get poor LLM output. Training-data volume (Python 64 GB vs OCaml about 1 GB) matters, and synthetic data can close much of the gap. — [MultiPL-T, OOPSLA 2024](https://arxiv.org/html/2308.09895v6)
- Purely functional Haskell and OCaml show higher LLM error rates than imperative or hybrid languages, even with GPT-5. — [Perish or Flourish?, Jan 2026](https://arxiv.org/pdf/2601.02060v1)
- Postconditions written as plain Python/Java assertions were generally correct and caught 64 Defects4J bugs. — [nl2postcond, FSE 2024](https://arxiv.org/abs/2310.01831v2)
- LLM agents writing Hypothesis PBTs found genuine bugs across 100 major Python packages. — [Agentic PBT, Oct 2025](https://arxiv.org/abs/2510.09907v1)
- They also found 45 new bugs with 32 fixes merged. — [ACL 2026 Findings](https://aclanthology.org/2026.findings-acl.683.pdf)
- In 2023-era models, GPT-4 correctly captured only 21% of documented properties as PBTs. — [Vikram et al., Jul 2023/2024](https://arxiv.org/abs/2307.04346v2)
- Testing a nondeterministic distributed system required a dedicated modelling technique that does not expose internal choices. — [Mysteries of Dropbox, ICST 2016](https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf)
- Cedar pairs a Lean model used for proofs with DRT against Rust. Properties not yet proved, and components without a model such as the parser, are covered by PBT. — [AWS blog, 2024](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development); [How We Built Cedar, Jul 2024](https://arxiv.org/pdf/2407.01688)
- seL4 used the Haskell executable model as the middle layer between an abstract Isabelle/HOL spec and C. — [ICFP 2009](https://www.trustworthy.systems/publications/nictaabstracts/Klein_DE_09_2.abstract)
- PBT users find it hard to judge test effectiveness and to build good input distributions. — [Goldstein et al., ICSE 2024](https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice)

### Inferences
- What drives LLM quality is the training frequency of the exact notation and idioms, not the host language. CPMpy and Hypothesis are well represented, so they do well. Pyke and Verus are rare idioms inside popular hosts, so they do poorly. Dafny, a dedicated language, does well, possibly because of benchmark-driven training attention. This matches the user's critique: a home-made internal DSL inherits the host's syntax but not training-data familiarity with its semantics.
- What is lost with a mainstream executable spec:
  - Underspecification and nondeterminism: a reference model must pick one answer unless it is written to return a set of allowed outcomes or a predicate. The Dropbox technique shows this is possible but non-trivial.
  - Universally quantified properties are only sampled, not proved.
  - Abstraction suffers, because the model tends to mirror an algorithm.
  - Data invariants and refinement relations have no checkable semantics beyond runtime assertions.
- What is gained: direct conformance testing, readability for engineers, and the best LLM generation evidence.
- The seL4 and Cedar pattern (abstract proof-oriented spec, executable model, randomized differential testing of production code) is the documented industrial answer to this trade-off. This is opinion supported by the two cases.

### Gaps
- No controlled study was found that asks LLMs to write the same system specification as (a) a Python/TS reference model plus PBT and (b) a dedicated specification language, then compares semantic fidelity.
- The vericoding and CP-Bench comparisons are confounded by dataset differences between languages. CP-Bench per-framework (OR-Tools vs CPMpy) numbers were not retrieved.

---

## What is known about the "spec as internal DSL" problem (conventions and libraries that LLMs have not learned)?

### Takeaway
There is direct evidence that LLMs degrade sharply on low-frequency APIs and DSLs: 38.58% valid low-frequency API calls for GPT-4o, and uncompilable CodeQL queries. Mitigations exist: documentation retrieval, compiler/parser-error repair loops, agentic tooling, fine-tuning on the DSL, and synthetic data. They narrow but do not eliminate the gap, and some hurt performance on common APIs. A bespoke specification library on top of Python would sit in the low-frequency regime. Established libraries such as Hypothesis (about 500k users) do not.

### Cited Findings
- On CloudAPIBench, frequent APIs give fewer hallucinations and rare APIs give more. GPT-4o made only 38.58% valid low-frequency API invocations. Documentation-augmented generation raised this to 47.94% but degraded high-frequency API performance through irrelevant retrievals. Selective retrieval gave an 8.20% absolute gain. — [Jain et al., arXiv 2407.09726, Jul 2024; ICSE-SEIP 2025](https://arxiv.org/abs/2407.09726); [ICSE 2025 SEIP page](https://conf.researchr.org/details/icse-2025/icse-2025-software-engineering-in-practice/33/On-Mitigating-Code-LLM-Hallucinations-with-API-Documentation)
- LLMs "often lack enough DSL knowledge, resulting in uncompilable queries" in CodeQL (a Datalog-based DSL). — [MoCQ, Apr 2025](https://arxiv.org/html/2504.16057v3)
- With agentic tooling (compiler feedback, documentation, iteration), CodeQL query compilation reached 100%, against 19% for a baseline agent. Semantic success was 53.4%. — [QLCoder, Nov 2025](https://arxiv.org/html/2511.08462v1)
- A 2B model fine-tuned on ASP patterns outperformed much larger general LLMs, suggesting that domain-specific training data, not model size, was the bottleneck (authors' claim). — [LLASP, Jul 2024](https://arxiv.org/abs/2407.18723)
- Self-instruct-style synthetic data fails for low-resource languages because the LLM's own output is poor. Test-validated translation from Python succeeds. — [MultiPL-T, OOPSLA 2024](https://arxiv.org/html/2308.09895v6)
- Parser-error feedback loops lift SMT-LIB syntactic validity to near 100%. — [Once4All, Aug 2025](https://arxiv.org/pdf/2508.20340)
- A small base model could not localize SMT-LIB errors without post-training. — [Sequent-Prover, Oct 2026](https://arxiv.org/pdf/2610.15258)
- RL with interpreter feedback lifted Prolog accuracy from 0.298 to 0.673 on held-out tasks. — [arXiv 2506.11027, Jun 2025](https://arxiv.org/html/2506.11027v2)
- Pyke, a Python-hosted logic-programming syntax, had the lowest tool-executable rate of the three Logic-LM solvers. — [ALTA 2024](https://aclanthology.org/2024.alta-1.4.pdf)
- Hypothesis has about 500k users, about 4% of Python users by maintainers' estimate. — [ICSE 2024](https://cis.upenn.edu/~bcpierce/papers/icse24-pbt-in-practice)
- Hypothesis is the leading Python PBT framework in a 244-project study. — [UFMG study](https://homepages.dcc.ufmg.br/~mtov/pub/2027-esem-pbt-python.pdf)
- Agents write Hypothesis PBTs that find real bugs at scale. — [Agentic PBT, Oct 2025](https://arxiv.org/abs/2510.09907v1)
- Even OCL, a standardized and long-established constraint DSL, is still often generated incorrectly by GPT-5 and Claude Sonnet 4.5. — [ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf)

### Inferences
- The user's critique is supported for bespoke libraries. A home-made specification library sits at the bottom of the frequency curve (CloudAPIBench). Its conventions would need retrieval or fine-tuning, and retrieval has side effects on common code.
- The critique does not transfer automatically to established PBT libraries. Hypothesis, fast-check and jqwik are not "home-made", and Hypothesis at least has strong evidence of effective LLM use. Its remaining weakness is C2 (thin specification semantics), not C3.
- Being a "dedicated standard language" does not guarantee LLM competence either. OCL is standardized yet poorly generated, and Dafny is dedicated yet well generated. Generation quality tracks the volume and quality of examples available in training data plus tooling feedback, not formal status.
- Every strong LLM result for niche notations (SMT-LIB near 100% syntax, CodeQL 100% compile, Prolog 0.67) depends on a machine checker in the loop. So C4 (a fast, precise checker giving good error messages) is a multiplier on C3 for any candidate.

### Gaps
- No study was found that measures LLM performance on a project-specific internal DSL for specifications (as opposed to public APIs or public DSLs).
- No data was found on how many in-context examples or how much documentation is needed to make an unseen spec DSL reliable for current (2026) frontier models.
- fast-check and jqwik LLM-generation studies were not found or searched (budget exhausted). Evidence is Python/Hypothesis-centric.
