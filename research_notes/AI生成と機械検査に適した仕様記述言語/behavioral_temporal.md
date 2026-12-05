# Behavioural, concurrency and temporal specification languages as candidates for an AI-generatable, machine-checkable specification language

Research date: 2026-12-05. Scope: TLA+/PlusCal (TLC, Apalache, TLAPS), Quint, P, Promela/SPIN, SMV/NuSMV/nuXmv, mCRL2, CSP/CSPm (FDR), Maude, UPPAAL, Petri nets, FizzBee, the temporal property logics LTL/CTL/MTL/STL, plus Alloy 6/PAT where they showed up in the same studies.

**How this was researched, and how far to trust it (read first).**
- In this session, WebFetch could not reach arxiv.org, huggingface.co or papers.cool, and the network allowlist covered package registries only. So most findings below come from search-engine extracts of the primary sources plus their URLs, not from full-text reads. Treat numbers from them as "seen in a search extract of the cited paper". Each such number names the paper it comes from, so a later reader with full access can check it.
- The shared web-search budget ran out partway through (about 25 searches by this agent). The topics I could not search are listed under Gaps.
- Some primary data was pulled directly from package registries, which were reachable: the GitHub Linguist gem on rubygems.org, the npm registry, crates.io, NuGet and PyPI. These are marked **[registry data, retrieved 2026-12-05]**.
- Statements tagged **[BK]** come from my background knowledge (training data up to about mid-2026). They come with the canonical URL but were **not re-verified in this session**. They are limited to well-established language-design facts. Unverified industrial anecdotes are listed only under Gaps, as "leads".
- Ratings (◎ strong / ○ adequate / △ weak or partial / × absent or no evidence) are the researcher's judgment. They sit under "Inferences", apart from the evidence.

---

## Q1. Which of these languages can express general (not only concurrent) software behaviour well? (C1 expressiveness/generality, C2 specification-suited features)

### Takeaway
Only a few candidates are general-purpose in the sense the user wants, meaning "does not restrict the kind of target":
- **TLA+**, and **Quint**, which shares TLA's semantics. Both are based on set theory and logic.
- **Maude**, based on rewriting logic and algebraic specification.
- **mCRL2**: process algebra with user-defined abstract data types, and the modal μ-calculus for properties.
- To a lesser degree **CSPm** (process algebra with a functional sub-language) and **FizzBee** (Python-like).

The others are tuned to one class of system:
- Promela: concurrent processes and channels.
- SMV: finite-state, hardware-like or requirements state machines.
- UPPAAL: real-time timed automata.
- Petri nets: concurrency and resource flow.
- P: asynchronous, event-driven, message-passing state machines.

LTL, CTL, MTL and STL are *property* languages, not system-description languages. They need a host model, or execution traces, to be checked against.

### Cited Findings
- **TLA+ basis.** TLA+ is built on ZF set theory plus Lamport's Temporal Logic of Actions. It has sets, functions, records, sequences, ∀/∃, CHOOSE, nondeterministic next-state relations, refinement as implication, and weak/strong fairness (WF/SF). Lamport presents it as a language for high-level specification of "systems", meaning any discrete system, not a protocol-specific notation. [BK] — [TLA+ home](https://lamport.azurewebsites.net/tla/tla.html); [Specifying Systems](https://lamport.azurewebsites.net/tla/book.html)
- **TLA+ can specify user-visible contracts, not just protocol internals.** Microsoft's Cosmos DB documentation says the precise definitions of its 5 consistency levels are given in TLA+ in the azure/azure-cosmos-tla repository (MIT). Hackett, Rowe and Kuppe wrote a ~390-line *client-focused* spec that does not model Cosmos DB internals. It checks 10 liveness and 14 safety properties, plus a refinement check that strong-consistency reads and writes match an atomic register. — [Microsoft Learn: consistency levels](https://learn.microsoft.com/azure/cosmos-db/consistency-levels); [Hackett et al., "Understanding Inconsistency in Azure Cosmos DB with TLA+", arXiv 2210.13661, Oct 2022 (ICSE-SEIP 2023)](https://arxiv.org/abs/2210.13661v1)
- **Quint** is "an executable specification language with delightful tooling based on the temporal logic of actions (TLA)". — [quint GitHub](https://github.com/informalsystems/quint) Its own materials describe it as aimed at "distributed systems, blockchain protocols, and verifying AI-generated code". — [Quint FAQ](https://quint.sh/faq); [About Quint](https://quint.sh/about) (both 2025–2026)
- **FizzBee** describes itself as "Easiest-ever formal methods language! Designed for developers crafting distributed systems, microservices, and cloud applications". Specs are written in Starlark, a restricted Python dialect. The model checker is written in Go and does breadth-first search from the initial state. — [fizzbee GitHub](https://github.com/fizzbee-io/fizzbee); [FizzBee quick start](https://fizzbee.io/design/tutorials/quick-start/)
- FizzBee can also estimate performance and reliability probabilistically, which goes beyond TLA+-style checking. — [Quint: A Reference of Formal Verification Tools](https://quint.sh/guides/formal-verification-tools)
- **FizzBee in use (opinion of a practitioner).** Jack Vanlightly (July 2024) called FizzBee "still relatively immature but it shows a lot of potential". He also said that writing the specification in Python let him "model more features of Paimon than I might have done with TLA+". — [Vanlightly, Apache Paimon consistency model part 3, 2024-07-03](https://jack-vanlightly.com/analyses/2024/7/3/understanding-apache-paimon-consistency-model-part-3)
- **P's style of specification.** In P, correctness specs are written as *global runtime monitors* that observe the system's execution and assert global safety or liveness invariants. The system itself is modelled as communicating state machines. — [P: PObserve overview](https://p-org.github.io/P/advanced/pobserve/pobserve/); [What is P?](https://p-org.github.io/P/whatisP/)
- **Promela** is "a process-modeling language whose intended use is to verify the logic of parallel systems". — [Wikipedia: Promela](https://en.wikipedia.org/wiki/Promela) (secondary)
- **Promela data.** Promela offers C-like processes, channels and bounded integers/arrays. It has no built-in sets, maps or quantifiers. [BK] — [spinroot.com](https://spinroot.com/spin/whatispin.html)
- **UPPAAL** is "an integrated tool environment for modeling, validation and verification of real-time systems modeled as networks of timed automata". — [Wikipedia: Uppaal](https://en.wikipedia.org/wiki/Uppaal_Model_Checker); [Pelánek, UPPAAL slides (MUNI)](https://www.fi.muni.cz/~xpelanek/IA158/slides/uppaal.pdf)
- **mCRL2** has "over sixty tools supporting visualisation, simulation, minimisation and model checking of complex systems", under the Boost licence. It has been used on industrial software "from healthcare applications to particle accelerators at CERN". — [mCRL2 home (202607.0 docs)](https://mcrl2.org/web/index.html)
- **mCRL2 on industrial models.** Cordis models (UML-like industrial control models) were translated automatically into mCRL2, and an industrial cylinder model was checked as a proof of concept. — [arXiv 2205.08146, May 2022](https://arxiv.org/pdf/2205.08146)
- **mCRL2 language features.** mCRL2 couples process algebra with abstract data types (sets, bags, functions, lists, quantifiers over data). Properties are written in a first-order modal μ-calculus. [BK] — [mcrl2.org](https://mcrl2.org/web/index.html)
- **CSPm** (the input language of FDR4) "combines the operators of Hoare's CSP with a functional programming language". — [FDR4 manual introduction](https://cocotec.io/fdr/manual/introduction.html); [Wikipedia: FDR](https://en.wikipedia.org/wiki/FDR_(software))
- **CSP specification style.** In CSP, a specification is itself a process, and correctness is expressed as refinement (traces, failures, failures-divergences) between processes. [BK] — [FDR4 page](https://cocotec.io/fdr/)
- **nuXmv** "has been used in several industrial projects as verification back-end" and is "the basis for several extensions to cope with requirements analysis". — [The nuXmv Symbolic Model Checker (CAV 2014 paper)](https://www.sergiomover.eu/paper/nuxmv.pdf)
- **SMV language style.** SMV-family input is a finite-state (in nuXmv, also infinite-state via SMT) synchronous or asynchronous transition system made of modules. Properties are LTL, CTL or invariants. [BK] — [nuxmv.fbk.eu](https://nuxmv.fbk.eu/)
- **Maude** is based on rewriting logic. Functional modules are equational (algebraic) specifications of data types, and system modules hold rewrite rules for concurrent or nondeterministic change. Tools include reachability `search` and an LTL model checker. Rewriting logic has been promoted as a semantic framework in which other languages and models (including the K framework's early versions) are given executable semantics. [BK] — [maude.cs.illinois.edu](https://maude.cs.illinois.edu/)
- **Petri nets** (place/transition nets, and Coloured Petri Nets with ML-typed tokens in CPN Tools) model concurrency, synchronisation and resource flow. PNML is their standard interchange format (ISO/IEC 15909-2). [BK] — [pnml.org](https://www.pnml.org/); [cpntools.org](https://cpntools.org/)
- **Temporal logics are property languages, not system models.** LTL and CTL are the property languages of SPIN and NuSMV. MTL and STL add real-time intervals (STL over continuous signals, used in cyber-physical-system monitoring). None of them describes system state or data on its own. [BK]
- **Alloy and PAT were also benchmarked.** SysMoBench evaluated Alloy and PAT (a CSP# model checker) as well as TLA+. The authors concluded that "TLA+ remains the practical choice", partly because existing LLMs are less familiar with Alloy and PAT. — [SysMoBench, arXiv 2509.23130 (ICLR 2026)](https://arxiv.org/abs/2509.23130)

### Inferences
- **On generality (C1).** TLA+, Quint, Maude and mCRL2 place no inherent limit on the domain: they can describe business rules, data stores, APIs (as in Cosmos DB's client-centric spec) or sequential algorithms, not just protocols. The limit in practice is the *checking tools*. TLC and Apalache need finite or bounded instances, so specs with unbounded data must be bounded for checking or proved with TLAPS. Quint inherits TLA's semantics but has a type system and a restricted fragment (for example, no TLAPS-style proofs), so it is slightly narrower than raw TLA+.
- **P** is general in the sense that any program can be modelled as state machines. But it is *operational* ("how"), not declarative: specs are monitors over events. That suits async, event-driven services very well and declarative data or contract specs less well.
- **Promela, SMV, UPPAAL and Petri nets** have deliberately weak data languages (no sets, maps or quantifiers in Promela and SMV; C-like bounded data in UPPAAL). For the user's requirement (c), "must not restrict the target", these are the weakest. They do excel in their niches: protocol and interleaving bugs (Promela), hardware and requirements state machines (SMV), timing (UPPAAL), and resource or workflow concurrency (Petri nets).
- **FizzBee** gives programmers Python-like data structures, so it is more expressive for data than Promela. But its declarative/logical features (sets, quantified invariants, refinement) are less established than TLA+'s, and there is little public evidence beyond the author's documentation.
- **LTL, CTL, MTL and STL** should be seen as a complementary layer: the "temporal-property sub-language" of whichever host language is chosen, and the natural language of runtime monitors. They are not candidates in their own right for (c).

### Gaps
- I could not fetch the official language references (TLA+ hyperbook, Quint language docs, P manual, Maude manual). The feature lists marked [BK] are from background knowledge. A writer needing exact feature tables (for example, whether Quint supports temporal properties/fairness in all backends, or whether P has a verifier beyond systematic testing) should re-check the official docs.
- No source found that compares expressiveness across these languages on the same non-concurrent (business-logic/data-centric) example.

---

## Q2. What is the published evidence on LLM generation quality for each language, with numbers? (C3)

### Takeaway
- **TLA+ is by far the most studied** behavioural spec language for LLM generation: at least 6 dedicated papers in 2025–2026. The results are consistent: **LLMs now usually produce *parsable* TLA+, but semantically correct, model-checkable TLA+ is rare.**
  - About 8.6% (best TLC pass) in the 30-model study.
  - About 16% (default) to 26% (with interface names) for the best model on TLA+-Bench.
  - 28% falling to 18% after identifier renaming for Claude Opus 4.8 (ALIAS).
  - About 46% conformance to real system traces on SysMoBench (secondary figure).
- **Quint, P and FizzBee** have vendor tooling for LLM generation (Quint LLM Kit, PeasyAI, FizzBee agent skills) but **no published benchmark**.
- **Promela, SMV, mCRL2, CSPm, Maude, UPPAAL and Petri nets**: **no direct LLM-generation evaluation found**. Alloy and PAT did badly when tried in SysMoBench.
- **LTL and STL** have a large NL→formula literature. Accuracy ranges from single digits to about 99% depending on the benchmark, so the numbers are not comparable across papers.
- **Corpus presence.** GitHub Linguist recognises TLA (.tla), Promela (.pml) and Alloy (.als). It does not recognise Quint, P, CSPm, mCRL2, SMV, Maude, UPPAAL or PNML. That is a structural disadvantage for those languages in code corpora built with Linguist-style language detection.

### Cited Findings
**TLA+: dedicated studies (2025–2026)**
- **Bisharat et al., "Can LLMs Write Correct TLA+ Specifications? Evaluating Natural-Language-to-TLA+ Generation", arXiv 2606.05792 (June 2026); also ICSOFT 2026 per search extract.**
  - Setup: 30 LLMs from 8 families (25 open-weight under 4 prompting strategies, plus 5 proprietary with few-shot), tested on 205 TLA+ specifications from TLA+ Foundation examples. Each spec has natural-language comments and a TLC configuration, and every output was checked with SANY and TLC.
  - Best SANY (syntax) pass rate: **26.6%**. Best TLC (semantic) pass rate: **8.6%**.
  - Semantic success appeared *only* under progressive prompting; direct and few-shot prompting produced no semantically valid outputs.
  - Larger models were not reliably better: a smaller DeepSeek model beat its 70B variant.
  - Code-specialised models did worse, which the authors attribute to negative transfer from mainstream programming languages.
  - Conclusion: current LLMs "do not generate reliable TLA+ specifications without expert oversight".
  - Sources (search extract): [arXiv abs](https://arxiv.org/abs/2606.05792); [AI4FM project page](https://ai4fm.cs.luc.edu/papers/llm-tla-evaluation/). Note: the Loyola project pages mention "25 LLMs" while the paper says 30 (25 open + 5 proprietary).
- **Bisharat et al., "TLA+-Bench: An Execution-Grounded Benchmark and Dataset for NL-to-TLA+ Specification Generation", arXiv 2607.23425 (July 2026).**
  - Setup: 403 model-checked "gold" plus 897 parse-only "silver" specifications, collected from 13 repositories. Grading is by TLC execution, not textual similarity.
  - The strongest model is correct about **16%** of the time by default and **26%** when given interface names. Open models score **at most 1%**. Correctness falls sharply with difficulty.
  - ALIAS attributes the 16% to Claude Opus 4.5 and gives GPT-5 as **4%** on TLA+-Bench's own settings.
  - Sources: [arXiv abs](https://arxiv.org/abs/2607.23425); [ALIAS](https://arxiv.org/abs/2610.29767v1); code at github.com/LUC-AI4FM/tla_benchmark (search extract).
- **"ALIAS: Evaluating Performance and Memorization in LLM-Written TLA+ Specifications", arXiv 2610.29767 (Oct 2026).**
  - Setup: 111 TLA+-Bench tasks, with consistent identifier renaming used as a memorisation probe.
  - Renaming lowered **Claude Opus 4.8 from 28% to 18%** and **GPT-5 from 9% to 7%** (pass rate ≈ pass@1 over 5 samples).
  - The authors argue much of that drop comes from the *grading procedure*, not memorisation.
  - Opus 4.8 reproduced long verbatim runs from the original file in **46 of 111** specs, but renamed copies that exist nowhere online produced such runs too, because TLA+ modules share boilerplate.
  - Source: [arXiv 2610.29767v1](https://arxiv.org/abs/2610.29767v1). A critique ([DEV Community post](https://dev.to/alphashark/a-tla-benchmark-can-reject-a-correct-llm-specification-because-the-model-didnt-guess-a-name-the-5fgl)) says a benchmark can reject a correct spec because the model did not guess an identifier the prompt never supplied.
- **TLA-Prover (arXiv 2606.06133, June 2026)** reports **30% TLC pass@1** on its own 30-problem held-out set after preference-optimised LoRA fine-tuning. This is not comparable to the above. — [arXiv 2606.06133](https://arxiv.org/pdf/2606.06133) (cited via the ALIAS search extract)
- **SysMoBench (arXiv 2509.23130, Sept 2025; ICLR 2026).**
  - Setup: real systems (11, per arXiv 2607.13092) paired with harnesses and expert invariants. Four automated metrics: syntax, runtime correctness, **conformance to real system traces**, and invariant correctness.
  - Headline averages (secondary summaries; I could not confirm them against the paper's tables): frontier models are near 100% on syntax but average about **46% conformance** and about **41% invariants**. [daily.dev summary](https://daily.dev/posts/can-llms-model-real-world-systems-in-tla--odidluhme)
  - Per-system examples from the ICLR version:
    - Etcd Raft: Claude-Sonnet-4 100% conformance and 100% invariants; GPT-5 80% conformance and 100% invariants.
    - Redis Raft, basic modelling agent: Claude-Sonnet-4 **7.69%** conformance and 69.23% invariants (15.38% and 92.31% with the code-translation agent). GPT-5 failed the syntax check.
    - Sources: [ICLR 2026 PDF](https://www.cs.ubc.ca/~bestchai/papers/iclr26-sysmobench.pdf); [arXiv v3](https://arxiv.org/html/2509.23130v3).
  - Secondary summary: safety properties were violated in **8.3%** of cases versus **41.9%** for liveness, which the authors read as weakness with temporal/fairness reasoning. — [Liner review](https://liner.com/review/sysmobench-evaluating-ai-on-formally-specifying-complex-realworld-systems) (secondary; unverified)
  - Common errors: TLA+ mixed with other languages' syntax, misused maths operators, and TLC config files that did not match the declared constants and variables. — [SysMoBench](https://arxiv.org/abs/2509.23130)
  - **Alloy and PAT** (Spinlock system): nearly all generated models failed parsing or type-checking. PAT outputs often borrowed syntax from C, Promela or PRISM. — [SysMoBench PDF](https://arxiv.org/pdf/2509.23130)
- **JS-SAM, arXiv 2607.13092 (July 2026)** proposes *executable JavaScript* as a checkable specification language on SysMoBench. It reports that every model wrote syntactically valid specs in both JavaScript and TLA+, consistent with syntax being "saturated". — [arXiv 2607.13092](https://arxiv.org/pdf/2607.13092)
- **Other 2026 TLA+/LLM work (found as titles only; no numbers extracted):**
  - "Verifier-Guided Repair of LLM-Generated TLA+ Specifications: A Skill-Mediated Agentic Loop for NASA DDMR-26", [arXiv 2612.04376](https://arxiv.org/html/2612.04376), Dec 2026.
  - "Specula: Scaling formal specifications for autonomous model checking of system code", [arXiv 2607.25333](https://arxiv.org/pdf/2607.25333), July 2026.
  - "TLAPS-Bench: Formally Proving Correctness of Real-World System Specifications with TLA+ Proof System", [arXiv 2611.02849](https://arxiv.org/pdf/2611.02849), Nov 2026.

**Quint, P, FizzBee: vendor tooling, no benchmarks found**
- **Quint LLM Kit.** Informal Systems open-sourced the "Quint LLM Kit": "Agents and tools for AI-assisted spec writing, spec validation, writing code from specs and setting up Quint Connect" (X post dated 19 Feb, inferred to be 2026). Its `quint-modeling` agent generates Quint from natural-language requirements, source code (Rust, Go, TypeScript…) or an existing TLA+ spec. — [Informal Systems on X](https://x.com/informalinc/status/2024514367749050438); [quint-llm-kit GitHub](https://github.com/informalsystems/quint-llm-kit)
- **Quint case-study claims (vendor/secondary, no controlled measurement).**
  - For "Fast Tendermint", an engineering estimate of "several months" was reportedly finished in about a week using LLM + Quint. — [Agent Wars write-up of "Reliable Software in the LLM Era", 2026-03-12](https://agent-wars.com/news/2026-03-12-reliable-software-in-the-llm-era) (secondary)
  - For the Emerald EVM codebase, AI read the code, wrote a Quint spec (with Choreo), and produced most of the model-based-testing driver. — [Quint blog: MBT EVM networks with Quint and AI](https://quint.sh/posts/quint_connect_emerald)
  - The two sources disagree on how much the AI did. Neither claims the AI worked without human review.
- **P: PeasyAI.** It generates P models and specification monitors from design documents, using ensemble generation, an auto-fix loop and a human-in-the-loop fallback. It integrates with Cursor and Claude Code via MCP and draws on "1,200+ RAG examples". **No published evaluation found.** — [p-org/P GitHub](https://github.com/p-org/P); [P docs](https://p-org.github.io/P/). A third-party September 2026 landscape note also says it found no PeasyAI benchmark. — [cognitive-fab/poly landscape-2026-09](https://github.com/cognitive-fab/poly/blob/main/docs/research/landscape-2026-09.md) (secondary, unverified)
- **FizzBee** ships "skills for AI coding assistants (Claude Code, Cursor, Gemini CLI…)". No evaluation found. — [fizzbee GitHub](https://github.com/fizzbee-io/fizzbee)

**Promela, SMV, mCRL2, CSPm, Maude, UPPAAL, Petri nets**
- **Promela.** No study found that directly evaluates LLM-written Promela. The closest is "As You Wish" (arXiv 2606.18519, June 2026). There an LLM produces XML mission plans, a hand-written converter turns them into Promela, a second LLM writes LTL, and SPIN verifies the result. The authors note there is no guarantee that the generated LTL matches the natural-language intent. — [arXiv 2606.18519](https://arxiv.org/pdf/2606.18519)
- **The others.** I found nothing for NuSMV/nuXmv, mCRL2, CSPm/FDR, Maude, UPPAAL or Petri nets. The search budget ran out before I could search them individually, so this is "not found in limited search", not "confirmed absent".

**LTL / CTL / MTL / STL (property languages)**
- **nl2spec (Cosler et al., CAV 2023).** Interactive mode reached **86.11%** on a 36-instance "hard" set (about 1.4 interaction rounds). Non-interactive Codex scored **44.4%** with a minimal prompt. — [Springer CAV 2023](https://link.springer.com/chapter/10.1007/978-3-031-37703-7_18)
- **VLTL-Bench (arXiv 2507.00877, July 2025).** nl2spec scored **34.8 / 33.6 / 29.6** on three datasets for lifted NL→LTL. — [arXiv 2507.00877](https://arxiv.org/pdf/2507.00877v1)
- **ConformalNL2LTL (arXiv 2504.21022, Apr 2025).** On 182 navigation tasks: nl2spec **73.16%** versus UA-NL2LTL **87.4%**. — [arXiv 2504.21022](https://arxiv.org/pdf/2504.21022)
- **REQ2LTL (arXiv 2512.17334, Dec 2025).** nl2spec and NL2LTL reach about **90% binary accuracy** on academic benchmarks, described as "moderate semantic precision". — [arXiv 2512.17334](https://arxiv.org/pdf/2512.17334)
- **NL2TL.** A fine-tuned T5-large scored **>95%** across 5 domains; few-shot GPT-4 averaged about **77.7%** (secondary summary). — [Lacuna summary of NL2TL](https://lacuna.tiptreesystems.com/work/nl2tl-transforming-natural-languages-to-temporal-logics-using-large-language/wrk_bd71ba77884e6bd0aedf4c5cba576252)
- **GraFT (arXiv 2512.16814, Dec 2025).** Grammar-forced translation, reporting an average of **99.6%** across its datasets. — [arXiv 2512.16814](https://arxiv.org/pdf/2512.16814)
- **NeuroNL2LTL (arXiv 2605.22874, May 2026).** On a harder, context-grounded benchmark: NL2TL **6.8%** semantic equivalence, Claude 3.5 Sonnet (5-shot) **15.4%**, NeuroNL2LTL **27.8%**. — [arXiv 2605.22874](https://arxiv.org/html/2605.22874)
- **STL specifically.** SCP-NL2TL (arXiv 2608.05439, Aug 2026) adds selective conformal prediction with semantic verification. No STL-specific accuracy figure was extracted. — [arXiv 2608.05439](https://arxiv.org/pdf/2608.05439)

**Training-corpus presence**
- **GitHub Linguist 9.4.0 [registry data, retrieved 2026-12-05].** Downloaded from rubygems.org, the language list `lib/linguist/languages.yml` contains:
  - `TLA` (type programming, extension `.tla`, language_id 364)
  - `Promela` (`.pml`)
  - `Alloy` (`.als`)
  - also Isabelle, Dafny, Lean, Boogie, F*, Rocq Prover, Agda, Idris, B (Formal Method)
  - **No entry** for Quint (`.qnt`), P, CSPm, mCRL2, SMV/NuSMV, Maude, UPPAAL or PNML/Petri nets, and none for FizzBee (`.fizz`). FizzBee's Starlark syntax *is* listed (`Starlark`).
  - Sources: [github-linguist gem 9.4.0 on rubygems](https://rubygems.org/gems/github-linguist/versions/9.4.0); upstream file [languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)
- **The Stack v2.** The dataset card lists **658 languages** (67.5 TB full; 32.1 TB deduplicated). The StarCoder2 paper counts **619** after excluding 39. **No per-language file counts for TLA+, Promela or Alloy were found.** — [HF dataset card](https://huggingface.co/datasets/bigcode/the-stack-v2); [StarCoder 2 and The Stack v2, arXiv 2402.19173, Feb 2024](https://arxiv.org/html/2402.19173)
- **Indirect sizing.** The public TLA+ corpus is small. TLA+-Bench could collect only 403 model-checkable plus 897 parse-only specs from 13 repositories, and the 30-model study used 205 curated specs from the TLA+ Foundation examples. — [TLA+-Bench](https://arxiv.org/abs/2607.23425); [2606.05792](https://arxiv.org/abs/2606.05792)

### Inferences
- **Benchmarks disagree.** The TLA+ numbers differ widely (8.6% → 16% → 28% → ~46% conformance). The causes are different definitions of "correct" (TLC run vs. trace conformance vs. invariant checks), prompts that do or don't give interface names, model generation (2025 vs. late-2026 models) and grading artefacts (ALIAS). Taken together, frontier-model accuracy for *unassisted, one-shot* TLA+ generation was roughly 10–30% in 2026. Agentic loops with parser and model-checker feedback, and reference code to translate from, score much higher.
- **Syntax is effectively solved for TLA+ with frontier models; semantics and liveness are not.** That points to a workflow where the machine checker (SANY/TLC/Apalache) sits *inside* the LLM loop. That workflow is available for any language with a fast checker.
- **Corpus visibility favours some languages.** Linguist recognition is used, directly or via go-enry, by GitHub-derived code datasets. Its absence for Quint, P, mCRL2, CSPm, SMV, Maude, UPPAAL and PNML means those files are likely unlabelled or mislabelled in such corpora. **This is inferred, not measured.** P's `.p` extension also collides with other languages.
  - Quint (TypeScript-like syntax), P (C#/Java-like) and FizzBee (Python/Starlark) may benefit from transfer from mainstream languages. But the 30-model study found code-specialised models did *worse* on TLA+, so "transfer" can cut both ways. There is no direct evidence either way for Quint, P or FizzBee.
- **For property languages (LTL/STL),** well-grounded, constrained translation (grammar-forced, with atomic propositions supplied) does very well. Open-context translation remains poor (6.8–27.8% on NeuroNL2LTL).

### Gaps
- No quantitative LLM-generation study found for Quint, P, FizzBee, Promela, SMV, mCRL2, CSPm, Maude, UPPAAL or Petri nets. For the classical tools this may be because the web-search budget ran out. It is a real evidence gap for the comparison.
- No per-language file counts in The Stack v2 or GitHub could be obtained. Hugging Face, GitHub search and arXiv were blocked or unsearchable in this session. A follow-up with network access should count `.tla`, `.pml`, `.qnt`, `.p`, `.smv`, `.mcrl2`, `.csp`, `.maude`, `.fizz` files on GitHub and in the-stack-v2 metadata.
- The SysMoBench averages (46% / 41%) and the 8.3% / 41.9% safety/liveness figures come from secondary summaries. They should be checked against the paper's tables.
- None of the numbers above were read from full text. arXiv could not be fetched; all came from search-engine extracts of the cited papers.

---

## Q3. What concrete mechanisms exist to check a real implementation against the spec, and how well did they work in practice? (C5)

### Takeaway
There are four families of mechanism, each with real but uneven evidence:
1. **Trace validation.** Log the implementation's execution and ask the model checker whether the trace is a behaviour of the spec.
   - TLA+: the Cirstea/Kuppe/Merz framework, and Microsoft CCF's "smart casual verification", which found 6 consensus bugs.
   - P: PObserve on production logs.
   - TLA+ conformance scoring in SysMoBench.
2. **Model-based test generation.** Enumerate or simulate spec behaviours and drive the implementation with them.
   - MongoDB Realm Sync: 100% branch coverage.
   - Quint Connect for Rust.
   - UPPAAL-TRON / Yggdrasil for real-time systems.
3. **Runtime monitors** derived from temporal properties (P monitors, LTL/STL monitoring).
4. **Hard lesson.** Retro-fitting trace checking onto a large existing codebase with a high-level spec *failed* at MongoDB in 2020: it cost more than it was worth. The successes involve purpose-built instrumentation or specs written to match the code's granularity.

### Cited Findings
**TLA+ trace validation**
- **Cirstea, Kuppe, Merz et al., "Validating Traces of Distributed Programs Against TLA+ Specifications"** (SEFM 2024, LNCS 15280, pp. 126–143; extended journal version in Software and Systems Modeling 2026).
  - Components: a Java instrumentation API for recording traces, TLA+ operators that relate traces to specs, and scripts that run TLC. Checking is reduced to constrained model checking.
  - Traces need only record updates to (selected) spec variables, so partial logging is supported.
  - Applied to several distributed programs, it "found discrepancies between specifications and implementations in all cases". Bug counts and program names were not in the extracts.
  - Sources: [arXiv 2404.16075 (Apr 2024)](https://arxiv.org/abs/2404.16075); [Springer LNCS chapter](https://link.springer.com/chapter/10.1007/978-3-031-77382-2_8); [SoSyM 2026 journal article](https://link.springer.com/article/10.1007/s10270-026-01416-3); [Merz slides, IFIP WG2.2 Aachen 2025](https://www.uni-muenster.de/IFIP-WG22/Web/meeting/Aachen25/merz-slides.pdf)
- **Microsoft CCF, "Smart Casual Verification of the Confidential Consortium Framework" (Howard et al., NSDI 2025).**
  - Model checking, simulation and **trace validation** of CCF's consensus found **6 bugs (5 safety, 1 liveness)**. Examples: election quorums tallied against the wrong set, commit-index advancement, premature node retirement.
  - The trace spec extends the original spec with a line-number variable; failing to reach the end of the trace signals a mismatch.
  - Finding a serious safety bug through trace validation ("Commit advance on AE-NACK", §7) "led to increased investment in trace validation".
  - Sources: [USENIX NSDI 2025 paper](https://www.usenix.org/system/files/nsdi25-howard.pdf); [NSDI slides](https://www.usenix.org/system/files/nsdi25_slides-howard.pdf); [arXiv 2406.17455 (June 2024)](https://arxiv.org/pdf/2406.17455); [Murat Demirbas blog summary, Feb 2025](http://muratbuffalo.blogspot.com/2025/02/smart-casual-verification-of.html); [Decentralized Thoughts, 2025-05-23](https://decentralizedthoughts.github.io/2025-05-23-smart-casual-verification/)
- **SysMoBench conformance metric.** It checks LLM-written TLA+ models against traces of the real system, so trace conformance is being used as an *automatic grader* for spec quality. — [SysMoBench](https://arxiv.org/abs/2509.23130)
- **Related newer work (titles only):**
  - OmniLink, specification-based trace validation of concurrent systems with "substep linearizability" ([arXiv 2601.11836, Jan 2026](https://arxiv.org/pdf/2601.11836)).
  - "TraceLinking Implementations with Their Verified Designs" ([ACM DL 10.1145/3763128](https://dl.acm.org/doi/10.1145/3763128)).
  - A practitioner survey: [Arne Vogel, "Trace Validation & Model Based Testing: State of the Art"](https://www.arnevogel.com/trace-validation-and-model-based-testing/) (date not captured).

**MongoDB: trace checking vs. test-case generation**
- **Davis et al. (MongoDB), "eXtreme Modelling in Practice", PVLDB 13 (2020).** Two case studies with opposite outcomes:
  - **Model-based trace checking (MBTC)** of the MongoDB Server against TLA+ specs was **cancelled**: it "cost more effort than it was worth". It had been applied to only 5 handwritten tests and 1 randomised test. Reasons: the spec was too high-level relative to the implementation, and adding trace collection to the existing C++ codebase was hard.
  - **Model-based test-case generation (MBTCG)** for Realm Sync's operational-transformation algorithm **succeeded**. Enumerating all spec behaviours and generating C++ unit tests reached **100% branch coverage** of the specified algorithm. One summary cites **4,913** generated tests (secondary; unverified).
  - Sources: [VLDB PDF](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf); [arXiv 2006.00915 (June 2020)](https://arxiv.org/abs/2006.00915); [A. J. J. Davis blog](https://emptysqua.re/blog/extreme-modelling-in-practice/)
- **Follow-up post.** MongoDB's engineering blog later published "Conformance Checking at MongoDB: Testing That Our Code Matches Our TLA+ Specs", which revisits the same split. Its date and any newer results were not extracted. — [MongoDB blog](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs); [emptysqua.re mirror](https://emptysqua.re/blog/mongodb-conformance-checking/)

**P language: PObserve**
- **What it is.** PObserve checks formal P specifications against a running implementation *through its service logs*, without extra instrumentation. The user supplies a log parser that emits events plus P spec monitors (global invariants, safety or liveness). It works on logs from integration tests or production. — [P docs: PObserve](https://p-org.github.io/P/advanced/pobserve/pobserve/)
- **Origin.** AWS's 2025 CACM article says the P team built PObserve in **2023** to validate distributed-system correctness during testing and in production. The approach is post hoc: logs are checked against the behaviours the spec allows. — [Brooker & Desai, "Systems Correctness Practices at Amazon Web Services", CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)
- **No independent evaluation.** No PObserve evaluation with metrics (bugs found, overhead) was found; the sources are project docs and the AWS article.

**Quint: model-based testing**
- **Quint Connect** is a Rust library that connects a Quint spec to the implementation. It replays spec-derived scenarios (from random simulation, witnesses or `quint run`) against the code, can run in CI, and is pitched as "LLM-friendly": AI writes and maintains the glue code.
  - First experiment: switching Malachite (a BFT consensus implementation) to Fast Tendermint.
  - Sources: [quint-connect GitHub](https://github.com/informalsystems/quint-connect); [Quint blog: A new LLM-friendly library for MBT](https://quint.sh/posts/quint_connect); [Quint docs: Model-based testing](https://quint-lang.org/docs/model-based-testing)
- **Other vendor case studies.**
  - Model-based testing of Neutron's liquidity-pool migration. — [Informal Systems blog](https://informal.systems/blog/model-based-testing-to-secure-neutrons-liquidity)
  - EVM networks (Emerald), where AI produced most of the test driver. — [quint.sh/posts/quint_connect_emerald](https://quint.sh/posts/quint_connect_emerald)
  - Quantitative outcomes were not extracted.
- **Registry activity [registry data, retrieved 2026-12-05].** The `quint-connect` crate on crates.io: first published 2025-12-19, latest 0.1.2 updated 2026-05-25, 155,856 total downloads. — [crates.io/crates/quint-connect](https://crates.io/crates/quint-connect)

**UPPAAL: real-time model-based testing**
- **UPPAAL-TRON** did online black-box testing ("real-time stimulation and conformance checking") of a real industrial embedded device, a temperature controller for cooling plants. — ["Testing real-time embedded software using UPPAAL-TRON: an industrial case study" (EMSOFT; authors from Aalborg University)](https://homes.cs.aau.dk/~bnielsen/Published/emsoft-long.pdf) (year 2005 per BK; not verified this session)
- **Yggdrasil.** A 2025 paper reviews 3 industrial case studies (medical devices, automotive, pump manufacturing) that used UPPAAL's test-generation functionality. — [arXiv 2501.12932, Jan 2025](https://arxiv.org/pdf/2501.12932)

**Temporal-logic monitors**
- LTL, MTL and STL formulas can be compiled into runtime monitors that check implementation traces (runtime verification). This is the mechanism by which a pure property language (no system model) can still test an implementation. [BK]
- P's spec monitors are an industrial instance of the same idea. — [P docs](https://p-org.github.io/P/advanced/pobserve/pobserve/)

### Inferences
- **The successes share a pattern.** Either (a) the spec was written at, or refined to, a granularity matching code-level events (CCF's trace spec; P monitors over log events), or (b) the spec was small and algorithmic, so exhaustive enumeration was tractable (Realm Sync OT). The MongoDB 2020 failure is the cautionary case: a high-level spec plus retro-fitted logging in a large legacy C++ codebase.
- **For the user's goal (conformance-testing scripts):**
  - TLA+ has the strongest *peer-reviewed* trace-validation evidence (SEFM 2024, NSDI 2025).
  - P has the most production-oriented design (log-based, no instrumentation, used at AWS), but published outcome metrics are thin.
  - Quint has the most "packaged" MBT harness (Rust only) with AI-generated glue code, but the evidence is vendor case studies.
  - UPPAAL is the reference for timed systems.
  - All approaches need a hand-written (or LLM-written) **mapping layer** between implementation events and spec actions or variables. This layer is where most of the effort, and most of the failures, occur.
- **Interaction with LLM generation.** LLM-written specs (Q2) plus trace validation is a natural loop: real traces catch spec mistakes that the model checker alone cannot. SysMoBench already uses this as its grader.

### Gaps
- No quantitative results (bugs found, false-positive rate, engineering cost) were obtained for PObserve, Quint Connect, Neutron/Emerald MBT, or the newer MongoDB conformance-checking blog.
- No implementation-conformance tooling evidence found for SMV, mCRL2, CSPm/FDR, Maude, Petri nets or FizzBee; the search budget ran out. Leads to check:
  - mCRL2/CADP-style conformance testing (ioco, e.g., JTorX/TorXakis).
  - Model extraction from C to Promela (Modex).
  - Coyote, the C# systematic-testing descendant of P#.
- The specific programs and bug counts in the Cirstea/Kuppe/Merz evaluation were not extracted.

---

## Q4. Tool maturity, licence and maintenance (C4); industrial track record (C6); learning cost and readability (C7)

### Takeaway
- **TLA+** has the deepest tooling (TLC explicit-state, Apalache symbolic/SMT, TLAPS proofs), an active foundation, and the best-documented industrial record (AWS since about 2011 [BK], Microsoft Azure/CCF, MongoDB). Its steep learning curve is repeatedly cited.
- **P** has strong AWS backing (2025 CACM) and is positioned as the more programmer-approachable option. Evidence that it is *easier* is anecdotal.
- **Quint** is actively released (64 npm versions; v0.35.0 on 2026-11-27) but its industrial record is mostly its own company's blockchain work.
- **Licences vary sharply.**
  - Restrictive for commercial use: nuXmv (non-commercial/academic only), FDR4 (free only for academic teaching and research), UPPAAL (commercial and academic licences).
  - Permissive: NuSMV (LGPL), mCRL2 (Boost), Quint (Apache-2.0), P (MIT), Maude (GPL).
- **Japanese cases** found were blog-level only (Toreta, Square Enix mention, Finatext trial).

### Cited Findings
**C4: tools and maintenance**
- **TLA+ Foundation.** Launched under the Linux Foundation in April 2023 to fund tools, research and education. — [TechCrunch, 2023-04-21](https://techcrunch.com/2023/04/21/linux-foundation-launches-new-organization-to-maintain-tla/amp/)
- **Apalache releases.**
  - v0.62.3 (2026-10-01; Cartesian-product membership rewrite).
  - v0.62.2 (2026-08-26).
  - v0.59.0 (2026-08-05; breaking change: configuration moved to strict JSON).
  - The repository moved from informalsystems/apalache to apalache-mc/apalache.
  - Sources: [Apalache releases](https://github.com/apalache-mc/apalache/releases); [v0.62.3](https://github.com/apalache-mc/apalache/releases/tag/v0.62.3); [CHANGES.md](https://github.com/apalache-mc/apalache/blob/main/CHANGES.md)
- **Apalache at CAV 2026.** A tool paper, "The TLA+ Model Checker Apalache", appeared at CAV 2026 (dated 26 July 2026). — [ACM DL / Springer](https://dl.acm.org/doi/10.1007/978-3-032-32519-8_8)
- **FuzzTLA ("Who Checks the Model Checkers: Hardened Testing of TLA+ Tools", arXiv 2612.06013, Dec 2026)** found **110 issues**, including **17 in Apalache**. It was funded by a TLA+ Foundation grant. — [arXiv 2612.06013](https://arxiv.org/html/2612.06013). This is evidence of active scrutiny, and also of residual tool bugs.
- **TLAPS.** No 2025–2026 release information was found. It is referenced as part of the "TLC, Apalache, TLAPS trifecta". — [arXiv 2612.06013](https://arxiv.org/html/2612.06013); [TLAPS-Bench arXiv 2611.02849](https://arxiv.org/pdf/2611.02849)
- **Quint (npm `@informalsystems/quint`) [registry data, retrieved 2026-12-05].**
  - Created 2022-12-22; 64 published versions.
  - Recent releases: 0.32.0 (2026-03-31), 0.33.0 (2026-09-28), 0.33.1 (2026-10-28), 0.34.0 (2026-11-22), 0.35.0 (2026-11-27). Licence Apache-2.0.
  - Still pre-1.0. — [npm registry](https://www.npmjs.com/package/@informalsystems/quint)
- **Quint organisation.** Per its About page, Quint has been an independent company since 2025, spun out of Informal Systems. The GitHub org appears as quint-co. — [quint.sh/about](https://quint.sh/about)
- **P (NuGet package `p`) [registry data, retrieved 2026-12-05].** Versions 3.0.2 (2025-12-12), 3.0.3 (2026-02-04), 3.0.4 (2026-03-13) and 3.1.0 (2026-06-03). Licence MIT; described as "The P Programming Language Compiler". — [nuget.org/packages/p](https://www.nuget.org/packages/P)
- **P repository.** The GitHub repo lists PObserve under "What's New", with recent activity in January 2026 per search extract. — [p-org/P](https://github.com/p-org/P)
- **Maude.** The Python bindings `maude` on PyPI are at 1.6.0 (2025-11-02; earlier 1.5.0 2025-01-02, 1.4.0 2024-03-24), licence GPLv2. — [pypi.org/project/maude](https://pypi.org/project/maude/) [registry data, retrieved 2026-12-05]. The core Maude system version was not verified this session.
- **mCRL2** latest release is 202607.0 (July 2026), Boost licence. — [mcrl2.org](https://mcrl2.org/web/index.html)
- **nuXmv / NuSMV licences.**
  - nuXmv "can be used only for non-commercial or academic purposes" and is not LGPL; business operations and commercial products are excluded. — [nuXmv licence](https://nuxmv.fbk.eu/license.html); [nuXmv FAQ](https://nuxmv.fbk.eu/faq-list.html)
  - NuSMV 2 is LGPL, permitting research and commercial use. — [NuSMV 2.7.0](https://nusmv.fbk.eu/articles/270/)
- **FDR4.** "Only freely available for academic teaching and research purposes"; commercial licensing is through Cocotec. Documentation is at version 4.2.7. — [FDR4](https://cocotec.io/fdr/); [FDR manual](https://cocotec.io/fdr/manual/)
- **UPPAAL.** Commercial and academic licences; stable release 5.0.0 dated 2023-07-14 per Wikipedia. **This may be outdated**: current version not verified. — [Wikipedia: Uppaal](https://en.wikipedia.org/wiki/Uppaal_Model_Checker)
- **FizzBee.** The model checker is written in Go. The project is open source on GitHub; no information on releases, licence or the maintainer team was extracted. — [fizzbee GitHub](https://github.com/fizzbee-io/fizzbee)

**C6: industrial track record**
- **AWS (2025).** The CACM article (Brooker & Desai) describes AWS combining TLA+, the **P** language, property-based testing, deterministic simulation and fault injection. — [CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)
- **AWS (P).** The P project states that teams across AWS building flagship products use P to reason about their designs. — [p-org/P](https://github.com/p-org/P); [P case studies](https://p-org.github.io/P/casestudies/)
- **AWS (2014/2015).** The earlier CACM article "How Amazon Web Services Uses Formal Methods" (Newcombe et al. per BK; 2015 per BK) reports DynamoDB as an early success; one engineer learned TLA+ and wrote the spec in about two weeks. — [CACM](https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/)
- **AWS (2025 outage fix, unverified).** A Japanese blog reports that TLA+ was also used in fixing the October 2025 DynamoDB incident. — summarised in search extract of [zenn.dev/finatext](https://zenn.dev/finatext/articles/52a31182887493) (secondary; unverified)
- **Microsoft Azure Cosmos DB.**
  - Official docs point to the TLA+ specs as the precise definition of the consistency levels. — [Microsoft Learn](https://learn.microsoft.com/azure/cosmos-db/consistency-levels)
  - The spec work surfaced 2 documentation issues (since fixed) and helped explain the root cause of a **28-day high-priority outage**. — [arXiv 2210.13661](https://arxiv.org/pdf/2210.13661)
- **Microsoft CCF.** 6 consensus bugs found (NSDI 2025). — [USENIX](https://www.usenix.org/system/files/nsdi25-howard.pdf)
- **MongoDB.** TLA+ trace checking and test-case generation (VLDB 2020), with a later conformance-checking blog post. — [VLDB](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf); [MongoDB blog](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs)
- **Informal Systems / Quint.** Malachite / Fast Tendermint, Neutron liquidity-pool migration, Emerald EVM. These are vendor-authored. — [quint.sh/posts/quint_connect](https://quint.sh/posts/quint_connect); [informal.systems blog](https://informal.systems/blog/model-based-testing-to-secure-neutrons-liquidity)
- **mCRL2.**
  - Cordis SUITE integration with mCRL2 as verification back-end, described as ongoing. — [arXiv 2205.08146](https://arxiv.org/pdf/2205.08146)
  - An overview chapter says ASML is developing the "Alias" language, and that both of the FMDE solutions it describes build on mCRL2. — [arXiv 2302.03503 (Feb 2023)](https://arxiv.org/pdf/2302.03503)
  - Healthcare and CERN applications. — [mcrl2.org](https://mcrl2.org/web/index.html)
- **nuXmv.** "Used in several industrial projects as verification back-end". — [nuXmv paper](https://www.sergiomover.eu/paper/nuxmv.pdf)
- **UPPAAL.**
  - At least 17 case studies since 1995, per Wikipedia (dated). — [Wikipedia](https://en.wikipedia.org/wiki/Uppaal_Model_Checker)
  - Industrial cooling-plant temperature controller (TRON). — [EMSOFT paper](https://homes.cs.aau.dk/~bnielsen/Published/emsoft-long.pdf)
  - Medical, automotive and pump-manufacturing case studies. — [arXiv 2501.12932](https://arxiv.org/pdf/2501.12932)
- **FizzBee.** No named company found; individual analyses only (Vanlightly's Paimon analysis). — [Vanlightly 2024](https://jack-vanlightly.com/analyses/2024/7/3/understanding-apache-paimon-consistency-model-part-3)
- **Japan (blog-level evidence only):**
  - Toreta: TLA+/PlusCal used to design a distributed system. — [note.com/hden](https://note.com/hden/n/nf7098496da0f)
  - Square Enix: TLA+ reportedly used for part of the specification of *Final Fantasy XV Pocket Edition*, per a blog mention found in search; unverified primary source. — search extract around [zenn.dev/finatext](https://zenn.dev/finatext/articles/52a31182887493) and [dev.to/ytannai](https://dev.to/ytannai/-42m6)
  - Finatext: hands-on TLA+ trial. — [zenn.dev/finatext](https://zenn.dev/finatext/articles/52a31182887493)
  - Introductory articles. — [Classmethod DevelopersIO](https://dev.classmethod.jp/articles/what-is-tlaplus/); [masateruk blog on AWS formal methods, 2018-10-23](https://masateruk.hatenablog.com/entry/2018/10/23/094048)
  - A Japanese formal-methods adoption guidance document (MRI, "フォーマルメソッド導入ガイダンス", H29/2017 edition) has a chapter 12 of application cases. Its contents were not extracted. — [formal.mri.co.jp PDF](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)

**C7: learning cost and readability**
- **A critical evaluation of AWS's formal-methods use** reports recurring challenges: "the steep learning curve and the difficulty of choosing an appropriate level of abstraction". It also notes that AWS's own sources report short learning curves (2–3 weeks). — ["Formal Methods in Industry: A Critical Evaluation of Their Use at Amazon Web Services", ACM DL 10.1145/3815784](https://dl.acm.org/doi/abs/10.1145/3815784?af=R) (publication date not captured; likely 2026)
- **P framed as more approachable.** A practitioner review of the 2025 AWS article says that after TLA+ proved successful, "something more approachable to programmers was needed", which is where P comes in. — [Medium, "Do you need P?"](https://sodkiewiczm.medium.com/do-you-need-p-systems-correctness-practices-at-aws-6140c2af6de2) (secondary opinion)
- **Hacker News anecdotes.** Commenters on the AWS article claim low time-to-productivity with P, and that TLA+'s real difficulty is learning to think abstractly. — [HN thread 43547593](https://news.ycombinator.com/item?id=43547593) (anecdotal)
- **On formal methods in general (FizzBee thread).** A commenter on the FizzBee Show HN thread says TLA+-like tools are "incredibly complex to learn and use" and that even in companies using them only a few people actually do. — [HN: Show HN FizzBee](https://news.ycombinator.com/item?id=39904256) (anecdotal)
- **FizzBee author on TLA+ syntax.** The FizzBee author considered transpiling FizzBee to TLA+ but found that syntax differences made it impractical. — [Materialized View interview with JP Kadarkarai](https://materializedview.io/p/fizzbee-tla-and-formal-software-verification)

### Inferences
- **Industrial track record ranking (on evidence found):** TLA+ (multiple named organisations, peer-reviewed reports, bugs found) > P (AWS, Microsoft; fewer public metrics) > UPPAAL, mCRL2, nuXmv, SMV (academic–industrial collaborations, embedded and real-time) > Quint (vendor and blockchain) > FizzBee (individuals).
- **Licensing matters for an industrial conformance-testing toolchain.** nuXmv, FDR4 and UPPAAL require commercial licences outside academia. TLA+ tools (MIT per BK), Apalache (Apache-2.0 per BK), Quint (Apache-2.0), P (MIT), mCRL2 (Boost), NuSMV (LGPL) and Maude (GPL) do not.
- **On learning cost:** the shift AWS describes is "TLA+ plus P plus lightweight methods", not "replace TLA+ with P". The claim that P is easier is plausible given its programmer-style syntax, but is backed only by practitioner opinion. LLM assistance may lower the TLA+ learning-curve barrier for *writing*, but Q2 shows that *reviewing* LLM-generated TLA+ still needs expertise.

### Gaps
- No verified 2025–2026 release or maintenance data for TLC/tla2tools, TLAPS, SPIN, CPN Tools, Maude core, CSPm/FDR (beyond doc version 4.2.7), UPPAAL (beyond 5.0.0 in 2023) or FizzBee. The search budget ran out, and GitHub, Homebrew and Debian were unreachable.
- Well-known industrial **leads not verified in this session** (from background knowledge; check before citing):
  - SPIN at NASA/JPL (flight software) and Lucent (PathStar); SPIN's 2001 ACM Software System Award.
  - P used for the Windows 8 USB 3.0 driver stack (PLDI 2013) and for verifying Amazon S3's strong-consistency rollout (2020–2021).
  - Intel's use of TLA+ for cache-coherence protocols (Batson & Lamport).
  - Coyote (the P# lineage) used in Azure services.
  - CPN Tools at Ericsson/Nokia; UPPAAL with Bang & Olufsen's protocol (1997).
  - Maude-NPA for cryptographic protocol analysis.
  - TLA+ at Elastic, CockroachDB, Datadog, Azure Service Fabric.
  - Cocotec's Coco Platform customers.
- Japanese cases: no peer-reviewed or company-official TLA+/SPIN/UPPAAL case was found in the limited search. Leads to check: IPA/SEC formal-methods case collections, JAXA (model checking of spacecraft software), automotive (Denso/Toyota), and the MRI guidance chapter above.
- The publication date of the "critical evaluation of AWS" paper (DOI 10.1145/3815784) and of the MongoDB conformance-checking blog were not captured.

---

## Q5. Consolidated per-language evaluation (C1–C7) and summary table

### Takeaway
No single language scores well on every criterion:
- **TLA+** leads on generality, specification features, tools, industrial evidence and published LLM evaluation, but has measured low LLM semantic accuracy (about 9–28% one-shot) and a steep learning curve.
- **Quint** offers TLA semantics with programmer syntax and the most AI-oriented MBT tooling, but has little independent evidence.
- **P** leads on production conformance (log-based monitoring at AWS) and approachability, but is operational and event-machine-centric and has no LLM benchmark.
- **The classical model-checker languages** (Promela, SMV, mCRL2, CSPm, UPPAAL, Petri nets, Maude) are mature in their niches. They have no LLM evidence and, except Maude and mCRL2, restricted data and abstraction.
- **LTL, CTL, MTL and STL** are property sub-languages to pair with a host language, and the best-studied for NL→formal translation.

### Cited Findings
Per-language structured evaluation. Each line points back to sources above; [BK] = background knowledge, not re-verified.

**TLA+ / PlusCal (TLC, Apalache, TLAPS)**
- C1: General discrete systems; client-centric API contracts shown in Cosmos DB. — [arXiv 2210.13661](https://arxiv.org/abs/2210.13661v1); [TLA+ home](https://lamport.azurewebsites.net/tla/tla.html) [BK]
- C2: Sets, functions, ∀/∃, nondeterminism, invariants, refinement, temporal properties, fairness [BK]. Refinement checking was used in Cosmos DB (refinement to an atomic register). — [arXiv 2210.13661](https://arxiv.org/pdf/2210.13661)
- C3: Linguist-recognised (`.tla`) [registry data]. Results:
  - 26.6% syntax / 8.6% TLC (30 LLMs). — [2606.05792](https://arxiv.org/abs/2606.05792)
  - 16% default, 26% with interface names (best model). — [2607.23425](https://arxiv.org/abs/2607.23425)
  - Opus 4.8 28%→18% after renaming. — [2610.29767](https://arxiv.org/abs/2610.29767v1)
  - About 46% conformance (secondary). — [SysMoBench](https://arxiv.org/abs/2509.23130)
- C4: TLC + Apalache (active, v0.62.3 Oct 2026; CAV 2026) + TLAPS; TLA+ Foundation; FuzzTLA found 110 tool issues. — [Apalache releases](https://github.com/apalache-mc/apalache/releases); [2612.06013](https://arxiv.org/html/2612.06013)
- C5: Trace validation (SEFM 2024 / SoSyM 2026; CCF's 6 bugs); MBTCG reached 100% branch coverage at MongoDB; MBTC failed there in 2020. — [2404.16075](https://arxiv.org/abs/2404.16075); [NSDI 2025](https://www.usenix.org/system/files/nsdi25-howard.pdf); [VLDB 2020](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf)
- C6: AWS (since ~2011 per CACM [BK]), Microsoft (Cosmos DB, CCF), MongoDB; Japanese blog-level cases. — [CACM](https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/); [CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)
- C7: "Steep learning curve" and abstraction difficulty (critical evaluation), versus AWS's reported 2–3 weeks. — [ACM 10.1145/3815784](https://dl.acm.org/doi/abs/10.1145/3815784?af=R)

**Quint**
- C1/C2: TLA-based semantics with types and programmer syntax. — [quint GitHub](https://github.com/informalsystems/quint). Exact feature coverage (fairness, refinement, proofs) not re-verified.
- C3: Not Linguist-recognised [registry data]. LLM Kit (Feb 2026); vendor claims of months→about a week; **no benchmark**. — [quint-llm-kit](https://github.com/informalsystems/quint-llm-kit); [Agent Wars 2026-03-12](https://agent-wars.com/news/2026-03-12-reliable-software-in-the-llm-era)
- C4: npm, 64 versions, v0.35.0 on 2026-11-27, Apache-2.0, pre-1.0 [registry data]. Uses Apalache as its symbolic backend [BK].
- C5: Quint Connect (Rust MBT; crate created 2025-12; 155,856 downloads) [registry data]; Neutron and Emerald case studies. — [quint.sh/posts/quint_connect](https://quint.sh/posts/quint_connect)
- C6: Informal Systems / Quint company and Cosmos-ecosystem projects (Malachite, Neutron, Emerald). — [informal.systems blog](https://informal.systems/blog/model-based-testing-to-secure-neutrons-liquidity)
- C7: Marketed as "the modern TLA+ alternative" with programmer-friendly syntax. — [Quint FAQ](https://quint.sh/faq). No independent learning-cost data.

**P language**
- C1: Communicating event-driven state machines; best for asynchronous distributed services. — [What is P?](https://p-org.github.io/P/whatisP/)
- C2: Specs are safety/liveness monitors. Nondeterminism and abstraction come through models of the environment [BK]. Less declarative (no native set-theoretic or quantified spec layer comparable to TLA+) [BK; verify].
- C3: Not Linguist-recognised (and `.p` collides with other languages) [registry data]. PeasyAI (1,200+ RAG examples, MCP); **no benchmark**. — [p-org/P](https://github.com/p-org/P)
- C4: MIT; NuGet 3.1.0 on 2026-06-03 [registry data]. The checker does systematic exploration / testing of the model [BK].
- C5: **PObserve**: production and test log checking without instrumentation, built at AWS in 2023. — [PObserve docs](https://p-org.github.io/P/advanced/pobserve/pobserve/); [CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)
- C6: "Teams across AWS building flagship products". — [p-org/P](https://github.com/p-org/P). Microsoft origins [BK].
- C7: Described as more approachable to programmers (opinion). — [Medium](https://sodkiewiczm.medium.com/do-you-need-p-systems-correctness-practices-at-aws-6140c2af6de2); [HN](https://news.ycombinator.com/item?id=43547593)

**Promela / SPIN**
- C1/C2: Concurrent processes and channels; LTL properties; weak data abstraction. — [Wikipedia: Promela](https://en.wikipedia.org/wiki/Promela); [spinroot](https://spinroot.com/spin/whatispin.html) [BK]
- C3: Linguist-recognised (`.pml`) [registry data]. No direct LLM study. In SysMoBench, LLMs leaked Promela syntax into PAT models (indirect evidence that Promela is in training data). — [SysMoBench PDF](https://arxiv.org/pdf/2509.23130); [As You Wish](https://arxiv.org/pdf/2606.18519)
- C4–C7: Mature tool [BK]; 2026 maintenance not verified; industrial leads (NASA/JPL, Lucent) unverified this session.

**SMV / NuSMV / nuXmv**
- C1/C2: Finite-state (nuXmv: infinite-state via SMT) transition systems with LTL/CTL; strong for requirements and hardware-style state machines [BK].
- C3: Not Linguist-recognised; no LLM study found.
- C4: NuSMV LGPL; nuXmv non-commercial only. — [nuXmv licence](https://nuxmv.fbk.eu/license.html); [NuSMV 2.7.0](https://nusmv.fbk.eu/articles/270/)
- C5: No evidence found.
- C6: "Several industrial projects as verification back-end". — [nuXmv paper](https://www.sergiomover.eu/paper/nuxmv.pdf)
- C7: No data.

**mCRL2**
- C1/C2: Process algebra with abstract data types and μ-calculus properties [BK].
- C3: Not Linguist-recognised; no LLM study.
- C4: Boost licence; 202607.0; more than 60 tools. — [mcrl2.org](https://mcrl2.org/web/index.html)
- C5: No direct evidence found.
- C6: Cordis, ASML "Alias", CERN, healthcare. — [arXiv 2205.08146](https://arxiv.org/pdf/2205.08146); [arXiv 2302.03503](https://arxiv.org/pdf/2302.03503)
- C7: No data.

**CSP / CSPm (FDR4)**
- C1/C2: Process algebra with a functional sub-language; specification-as-refinement. — [FDR manual](https://cocotec.io/fdr/manual/introduction.html)
- C3: Not Linguist-recognised; no LLM study.
- C4: FDR 4.2.7; free only for academic use, commercial via Cocotec. — [cocotec.io/fdr](https://cocotec.io/fdr/)
- C5–C7: No evidence extracted. Cocotec's Coco Platform customers are an unverified lead.

**Maude**
- C1/C2: Rewriting logic plus equational (algebraic) specification; very general; search and LTL model checking [BK].
- C3: Not Linguist-recognised; no LLM study.
- C4: GPL; Python bindings 1.6.0 (2025-11-02) [registry data].
- C5–C7: No evidence extracted. Industrial use (e.g., protocol analysis) is an unverified lead.

**UPPAAL (timed automata)**
- C1/C2: Real-time systems (networks of timed automata; TCTL subset) [BK]. — [Wikipedia](https://en.wikipedia.org/wiki/Uppaal_Model_Checker)
- C3: Models are XML (not Linguist-recognised); no LLM study.
- C4: Commercial and academic licences; 5.0.0 (2023, possibly outdated).
- C5: **TRON** online conformance testing on an industrial controller; Yggdrasil test generation in 3 industrial case studies. — [EMSOFT](https://homes.cs.aau.dk/~bnielsen/Published/emsoft-long.pdf); [arXiv 2501.12932](https://arxiv.org/pdf/2501.12932)
- C6: At least 17 case studies (Wikipedia, dated).
- C7: GUI-based [BK].

**Petri nets (P/T, Coloured / CPN Tools, PNML)**
- C1/C2: Concurrency, resource flow and workflow; CPN adds typed data [BK].
- C3: PNML is not Linguist-recognised; no LLM study.
- C4–C6: Not researched (budget). Leads: CPN Tools industrial use.
- C7: Visual notation [BK].

**FizzBee**
- C1/C2: Python/Starlark-like; distributed systems, microservices, cloud; nondeterminism and invariants; probabilistic performance modelling. — [fizzbee GitHub](https://github.com/fizzbee-io/fizzbee); [Quint tools guide](https://quint.sh/guides/formal-verification-tools)
- C3: The `.fizz` extension is not recognised, though Starlark is [registry data]. Ships AI skills; no benchmark.
- C4: Go model checker (BFS); maturity is "relatively immature" (2024). — [Vanlightly](https://jack-vanlightly.com/analyses/2024/7/3/understanding-apache-paimon-consistency-model-part-3)
- C5: No evidence found.
- C6: No named organisations found.
- C7: Python syntax, likely low learning cost [inference].

**LTL / CTL / MTL / STL (property languages)**
- C1: Not system-description languages [BK].
- C2: Temporal properties only.
- C3: Most-studied NL→formal translation area; numbers range from 6.8% to 99.6% depending on the benchmark. — [nl2spec](https://link.springer.com/chapter/10.1007/978-3-031-37703-7_18); [NeuroNL2LTL](https://arxiv.org/html/2605.22874); [GraFT](https://arxiv.org/pdf/2512.16814)
- C4: Supported by SPIN, NuSMV/nuXmv and UPPAAL (TCTL subset) [BK].
- C5: Runtime monitors [BK].

**Alloy 6 / PAT (added; detailed coverage likely belongs to other researchers)**
- In SysMoBench, nearly all LLM-generated Alloy and PAT models failed parsing or type-checking, and the authors note LLMs are "less familiar" with them. — [SysMoBench](https://arxiv.org/abs/2509.23130)
- Alloy is Linguist-recognised (`.als`) [registry data].

**Executable programming-language specs (added)**
- JS-SAM proposes executable JavaScript as a checkable spec language. Every model produced syntactically valid specs. — [arXiv 2607.13092](https://arxiv.org/pdf/2607.13092)

### Inferences
**Summary table.** These ratings are the researcher's judgment from the evidence above (◎ strong / ○ adequate / △ weak or partial / × none or no evidence found). "No evidence" often reflects this session's limited search, not proven absence.

| Language | C1 Generality | C2 Spec features | C3 LLM presence/quality | C4 Tools | C5 Impl. checking | C6 Industry | C7 Readability/learning |
|---|---|---|---|---|---|---|---|
| TLA+ / PlusCal | ◎ set theory + TLA; any discrete system; API contracts shown | ◎ sets/functions/quantifiers/refinement/fairness | ○ most-studied, in Linguist, but one-shot semantic accuracy ~9–28%; syntax ~solved | ◎ TLC + Apalache (active 2026) + TLAPS; MIT/Apache (BK); foundation | ○ trace validation proven (CCF 6 bugs); MBTCG OK; MBTC failed at MongoDB 2020 | ◎ AWS, Azure, MongoDB, peer-reviewed | △ "steep learning curve" (critical evaluation); maths notation |
| Quint | ◎ (TLA semantics) / ○ typed fragment | ○ TLA-based; exact coverage not verified | △ LLM Kit, vendor anecdotes; not in Linguist; no benchmark | ○ very active (v0.35.0 Nov 2026), Apache-2.0, pre-1.0 | ○ Quint Connect (Rust MBT), vendor cases | △ mostly vendor and blockchain | ○ programmer syntax (claimed) |
| P | ○ event-driven state machines; less suited to data-centric/sequential contracts | △ operational; monitors for safety/liveness | △ PeasyAI, no benchmark; not in Linguist | ○ MIT, active (3.1.0 Jun 2026); systematic testing (BK) | ◎ PObserve on prod logs (no published metrics) | ◎ AWS flagship teams (+ Microsoft, BK) | ○ programmer-friendly (anecdotal) |
| Promela / SPIN | △ concurrency-centric | △ no sets/quantifiers; LTL | △ in Linguist; no LLM study | ○ mature (BK); 2026 status unverified | △ no evidence found | ○ historic (leads unverified) | ○ C-like |
| SMV / NuSMV / nuXmv | △ finite-state / requirements | △ LTL/CTL, weak data | × none found | ○ NuSMV LGPL; nuXmv non-commercial only | △ none found | ○ industrial back-end | △ |
| mCRL2 | ○ process algebra + ADTs | ○ μ-calculus, data quantifiers | × none found | ○ Boost, 202607.0, 60+ tools | △ none found | ○ Cordis/ASML/CERN | △ |
| CSPm / FDR4 | ○ | ○ refinement-as-spec | × none found | ○ but commercial licence for industry | △ none found | ○ (leads unverified) | △ |
| Maude | ◎ rewriting logic, very general | ○ algebraic + LTL MC | × none found | ○ GPL, bindings 2025 | △ none found | △ mostly academic (unverified) | △ |
| UPPAAL | △ real-time focus | ○ for timing | × none found | ○ commercial licence; v5 (2023) | ○ TRON, Yggdrasil industrial | ○ 17+ case studies | ○ GUI |
| Petri nets | △ concurrency/resource | △ | × none found | ○ (not verified) | △ none found | ○ (leads) | ○ visual |
| FizzBee | ○ Python-like, distributed focus | ○ nondeterminism, invariants, probabilistic | △ AI skills; no benchmark; Starlark in Linguist | △ young / "immature" (2024) | × none found | × none named | ◎ Python syntax (inferred) |
| LTL/CTL (property) | n/a (property only) | ○ temporal only | ○ many studies; 6.8%–99.6% by benchmark | ◎ in most checkers (BK) | ○ runtime monitors (BK) | ○ via host tools | △ |
| MTL/STL (property) | n/a (CPS signals) | ○ real-time/signal | △ few STL-specific numbers | ○ (BK) | ○ monitoring/falsification (BK) | ○ automotive/CPS (BK, unverified) | △ |

**Patterns across the table** (judgment, not a recommendation):
- Only TLA+ (and partly Quint) has *both* published LLM-generation measurements *and* peer-reviewed implementation-conformance evidence.
- P is strongest on production conformance but weakest on declarative spec features.
- FizzBee and Quint are the most "LLM-era" in tooling but have the least independent evidence.
- A plausible architecture, if any is chosen: one general spec language plus LTL-style temporal properties, with a trace-validation or MBT harness.

**Answers to the key questions, compressed:**
1. General (non-concurrency-only) behaviour: TLA+ ≈ Maude > Quint ≈ mCRL2 > CSPm ≈ FizzBee ≈ P > Promela ≈ SMV ≈ UPPAAL ≈ Petri nets.
2. LLM generation numbers exist essentially only for TLA+ (multiple studies, about 8.6–28% one-shot semantic correctness; ~46% trace conformance on SysMoBench) and for LTL/STL translation (wide range). Alloy and PAT were near-total failures in one study. Nothing published for the rest.
3. Implementation checking: TLA+ trace validation (CCF: 6 bugs; SEFM: discrepancies in every case studied), MongoDB MBTCG (100% branch coverage) versus MBTC (cancelled), P PObserve (production logs, no metrics), Quint Connect (vendor cases), UPPAAL-TRON/Yggdrasil (industrial real-time).

### Gaps
**Explicit list of evidence gaps:**
1. Full-text verification of every arXiv number (2606.05792, 2607.23425, 2610.29767, 2509.23130, 2607.13092). This session saw search extracts only, because arxiv.org was blocked.
2. Per-language corpus counts (GitHub, The Stack v2) for TLA+, Promela, Quint, P, SMV, mCRL2, CSPm, Maude, UPPAAL, PNML, FizzBee.
3. Any LLM-generation benchmark for Quint, P, FizzBee, Promela, SMV, mCRL2, CSPm, Maude, UPPAAL or Petri nets.
4. Quantitative outcomes for PObserve, Quint Connect, and the post-2020 MongoDB conformance work.
5. 2025–2026 maintenance status for TLC, TLAPS, SPIN, CPN Tools, Maude core, FDR4, UPPAAL and FizzBee; FizzBee's licence and governance.
6. Verified industrial cases for SPIN, P (S3, Windows USB), Intel TLA+, CPN, Maude and Cocotec; these remain unverified leads.
7. Japanese industrial cases beyond blog posts (IPA/SEC, JAXA, automotive).
8. Controlled studies of learning cost for TLA+ versus P versus Quint versus FizzBee. Only opinions and anecdotes were found.
9. Exact language-feature confirmation from official manuals for the [BK]-tagged claims.
