# Cross-language quantitative evidence on LLM familiarity with, and generation quality in, specification languages (as of 2026-12-05)

Access note (read first): this session had restricted network access. arxiv.org, huggingface.co, aclanthology.org, openreview.net, semanticscholar.org and most project websites were unreachable (DNS failure or proxy HTTP 403), and the shared web-search budget ran out after one query. Evidence therefore comes from (a) the GitHub REST search API (live counts, retrieved 2026-12-05), (b) primary files in public GitHub repositories (benchmark READMEs, leaderboard data files, the GitHub Linguist language list, the BigCode Stack v1 language mapping), and (c) one web-search summary of the Cao et al. ACL 2025 paper. Paper-internal tables that only exist in PDFs (FM-bench per-language numbers, AlgoVeri, VerifyThisBench, the 2026 TLA+ papers, OCL/SysML v2/Event-B/Gherkin studies) could NOT be read and are listed under Gaps. Items I recall from model knowledge but could not re-check are listed separately under Gaps as "leads to verify". They are not presented as findings.

## Q1. Training-data presence: how much of each candidate language exists in public code that LLMs train on?

### Takeaway
All mainstream baselines exceed the formal specification languages by 3 to 7 orders of magnitude in public GitHub repositories. Among the candidates, only Prolog, Lean, Gherkin and Rocq/Coq have 10^4 or more repositories. TLA+, Isabelle, Alloy, SMT-LIB, Dafny, Promela and F* have about 10^3. Z, VDM, B/Event-B, SMV, Why3, OCL and LTL are not recognised as GitHub languages at all, and SysML/Quint are nearly absent. Lean is the clear outlier in growth: its new repositories increased about 14x from 2024 to 2026. The BigCode Stack v1 language mapping excluded TLA+, Dafny, F*, Promela and B outright and dropped the main file extensions of Coq (.v) and Prolog (.pl).

### Cited Findings

**A. GitHub Linguist recognition.** GitHub's language detector also feeds most code-corpus labelling. Source: [Linguist languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml), fetched 2026-12-05.
- Recognised as programming languages, with their extensions:
  - TLA (`.tla`), Alloy (`.als`), Promela (`.pml`), B (Formal Method) (`.mch`), Rocq Prover (`.v`, `.coq`; aliases coq/rocq)
  - Lean (`.lean`, `.hlean`) and a separate Lean 4 entry (`.lean`, alias lean4)
  - Isabelle (`.thy`), Isabelle ROOT, Agda (`.agda`), F* (`.fst`, `.fsti`), Dafny (`.dfy`), Boogie (`.bpl`), SMT (`.smt2`, `.smt`, `.z3`)
  - Prolog (`.pl`, `.pro`, `.prolog`, `.yap`, ...), Gherkin (`.feature`, `.story`; alias cucumber)
  - SysML (`.sysml`; aliases sysmlv2/sysml2), Quint (`.qnt`), Haskell, Python, Ada.
- Not present as Linguist languages, confirmed because GitHub search rejects them as qualifiers (HTTP 422 "None of the search qualifiers apply"): Z notation, VDM, Event-B, NuSMV/SMV, Why3/WhyML, OCL, SMT-LIB (as a name; the language is called "SMT"), Maude, Uppaal. — [GitHub REST search API](https://api.github.com/search/repositories?q=language:VDM), queried 2026-12-05.
- ACSL (in C comments), JML (in Java comments), Verus (Rust), SPARK (Ada) and LTL (embedded in tools) are not separate languages. Their data is mixed into the host language and cannot be counted this way. — [Linguist languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)

**B. GitHub repositories whose primary language is X.** Source: GitHub REST search API `search/repositories?q=language:X` (forks excluded by default), retrieved 2026-12-05; e.g. [query for TLA](https://api.github.com/search/repositories?q=language:TLA).

| Language (Linguist name) | Repos (primary language) | Python ÷ X | X as % of Haskell |
|---|---|---|---|
| Python | 37,217,354 | 1x | — |
| Java | 22,222,668 | 2x | — |
| TypeScript | 20,469,114 | 2x | — |
| C | 4,534,670 | 8x | — |
| Rust (host of Verus) | 1,564,475 | 24x | — |
| Haskell | 166,105 | 224x | 100% |
| OCaml | 44,498 | 836x | 26.8% |
| Prolog | 40,965 | 909x | 24.7% |
| Lean (see caveat) | 29,040 | 1,282x | 17.5% |
| Gherkin | 18,004 | 2,067x | 10.8% |
| Ada (host of SPARK) | 10,725 | 3,470x | 6.5% |
| Rocq Prover / Coq | 8,995 | 4,138x | 5.4% |
| Agda | 3,422 | 10,876x | 2.1% |
| Idris | 2,520 | 14,769x | 1.5% |
| TLA (TLA+) | 1,605 | 23,188x | 0.97% |
| Isabelle | 1,543 | 24,120x | 0.93% |
| Alloy | 1,384 | 26,891x | 0.83% |
| SMT (SMT-LIB) | 1,360 | 27,366x | 0.82% |
| Dafny | 821 | 45,332x | 0.49% |
| Promela | 708 | 52,567x | 0.43% |
| F* | 597 | 62,341x | 0.36% |
| Boogie | 76 | 489,702x | 0.05% |
| Quint | 52 | 715,718x | 0.03% |
| SysML | 2 | — | ~0% |
| B (Formal Method), Lean 4, Isabelle ROOT | 0 (recognised, but the search index assigns no repos) | — | — |
| Z, VDM, Event-B, SMV/NuSMV, Why3, OCL | not a GitHub language (HTTP 422) | — | — |

**C. Growth: repositories created per year by primary language.** Same API with a `created:` range, retrieved 2026-12-05; 2026 covers 1 Jan to 5 Dec.

| Language | 2021 | 2023 | 2024 | 2025 | 2026 YTD |
|---|---|---|---|---|---|
| Lean | 389 | 1,015 | 1,495 | 2,909 | 21,574 |
| Rocq/Coq | 608 | 586 | 667 | 861 | 1,590 |
| TLA | 142 | 142 | 151 | 211 | 365 |
| Dafny | 50 | 117 | 171 | 156 | 195 |
| Isabelle | 147 | 116 | 147 | 139 | 257 |
| Alloy | 79 | 108 | 117 | 169 | 211 |
| Agda | 277 | 295 | 276 | 297 | 368 |
| F* | 55 | 79 | 57 | 60 | 135 |
| Promela | 24 | 117 | 118 | 134 | 170 |
| SMT | 121 | 136 | — | 163 | — |
| Gherkin | 1,663 | 2,443 | 2,289 | 2,323 | 2,897 |
| Prolog | 2,992 | 3,554 | 3,726 | 4,605 | 6,505 |
| Haskell | 12,224 | 10,609 | 10,213 | 10,253 | 9,696 |
| Quint | 0 | 0 | — | 3 | — |

**D. GitHub topic tags.** These cover languages without a Linguist entry. Counts are of repositories tagged with the topic, retrieved 2026-12-05 from the [GitHub search API](https://api.github.com/search/repositories?q=topic:event-b):
- lean4 4,755; coq 755 (+ rocq 127); tlaplus 188 + tla-plus 256; dafny 122; isabelle 119; agda 360; verus 83; fstar 34
- event-b 46; b-method 23; atelier-b 14; vdm 72; vdm-sl 18; overture 35; z-notation 6
- ocl 71; nusmv 36; nuxmv 20; promela 50; why3 17; spark-ada 35; frama-c 49; acsl 38; jml 42; openjml 9; smt-lib 41; z3 548
- prolog 2,638; sysml 165; sysml-v2 77 + sysmlv2 50; gherkin 1,468; cucumber 3,756
- ltl 489; temporal-logic 158; model-checking 604; formal-verification 4,970; formal-methods 1,264
- Some tags are ambiguous. "alloy" (386) also names unrelated products, and "verus" and "ltl" may collide with other meanings.

**E. BigCode The Stack v1 / StarCoder language selection.**
- The BigCode mapping `programming-languages-to-file-extensions.json` has 370 language entries and was "clean[ed] up ... to avoid clashes". — [bigcode-dataset/language_selection](https://github.com/bigcode-project/bigcode-dataset/tree/main/language_selection), fetched 2026-12-05.
- In that mapping:
  - Isabelle (`.thy`), Lean (`.lean`, `.hlean`), Agda (`.agda`), Alloy (`.als`), SMT (`.smt2`, `.smt`), Idris, Haskell, Ada and Cucumber/Gherkin (`.feature`) are present.
  - Coq is mapped only to `.coq`. The real Coq extension `.v` is mapped to nothing; Verilog keeps only `.veo`.
  - Prolog is mapped only to `.prolog` and `.yap`, because `.pl` goes to Perl.
  - TLA, Dafny, F*, Promela, B, Boogie, Quint, SysML, OCL, VDM, Z and Why3 have no entry.
  - Source: [programming-languages-to-file-extensions.json](https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json)
- The Stack v2 / StarCoder2 covers "600+ programming languages". StarCoder2-3B/7B were trained on 3+ trillion tokens and 15B on 4+ trillion. — [bigcode-project/starcoder2 README](https://github.com/bigcode-project/starcoder2), [bigcode-project/the-stack-v2 README](https://github.com/bigcode-project/the-stack-v2)

### Inferences
- The gap in raw volume is very large. On repository counts, TLA+ is about 1/23,000 of Python, Dafny about 1/45,000 and Lean about 1/1,300. Repository counts are only a proxy for training tokens, but they make clear that every specification language is a low-resource language. Within the candidates, Lean, Prolog, Gherkin and Rocq are about one to two orders of magnitude richer than TLA+, Alloy, Dafny, Isabelle and SMT-LIB.
- Languages that GitHub Linguist does not recognise (Z, VDM, Event-B, SMV, Why3, OCL) are probably under-collected or mislabelled in Linguist-driven corpora such as The Stack. Their training data would come mostly from papers, PDFs and textbooks rather than code corpora. This is an inference from the labelling pipeline; I found no direct measurement.
- Extension clashes (`.v` for Coq versus Verilog, `.pl` for Prolog versus Perl) can sharply reduce a language's share in a corpus regardless of how much code exists on GitHub. The Stack v1 mapping shows this directly.
- Hosted annotation languages (ACSL in C, JML in Java, Verus in Rust, SPARK in Ada) benefit from the host language's data volume for syntax. Their annotation sublanguage is still rare, and no corpus statistic isolates it.
- Lean's 2026 surge (21,574 new repositories year to date versus 2,909 in all of 2025) coincides with the AI-prover boom shown in Q3. Part of it may be agent-generated or autoformalization output. This is a hypothesis that I did not verify.

### Gaps
- I could not obtain per-language byte or token sizes for The Stack v2 (dataset card and paper on huggingface.co/arxiv.org were unreachable). The StarCoder2 paper (arXiv 2402.19173) appendix and the HF dataset card should be checked for TLA, Isabelle, Lean, Coq, Agda, Alloy, SMT, Dafny and F* rows.
- I could not reach Stack Overflow tag counts (api.stackexchange.com was blocked).
- GitHub Octoverse figures were not retrieved.
- Repository counts are classified by primary language, so repositories that mix several languages are undercounted. The GitHub search index appears not to assign the newer Linguist entries "Lean 4", "B (Formal Method)" and "SysML" yet (0, 0 and 2 repositories). The "Lean" figure likely absorbs Lean 4.

## Q2. Benchmarks that compare LLMs across MULTIPLE specification languages on the same tasks

### Takeaway
Very few benchmarks hold the task fixed and vary the language. Three kinds of evidence exist:
1. Vericoding (Dafny / Verus / Lean): 82% / 44% / 27% success on spec-to-verified-code, per the arXiv abstract.
2. FM-bench / Cao et al. (Coq, Lean4, Dafny, ACSL, TLA+): six tasks, but I could not retrieve its per-language table.
3. PutnamBench (Lean 4 / Isabelle / Rocq): math theorem proving. Lean and Isabelle are now fully solved by some systems and Rocq is barely attempted, so it measures community effort as much as language difficulty.

None of these compares Z, B/Event-B, VDM, Alloy, Promela, SMV, OCL, SysML v2, Gherkin or LTL against the program-verification languages.

### Cited Findings

**Vericoding (Bursuc et al., arXiv 2509.22908, Sept 2025; repo README says "under ICLR review")**
- 12,504 tasks across Dafny, Verus and Lean, with formal specs given.
- The task is to synthesise code plus proof that verifies against the spec ("vericoding").
- 55,397 recorded experiment outcomes across models.
- Specs that do not compile are kept in a separate `issues` folder.
- Source: [vericoding repo README](https://github.com/Beneficial-AI-Foundation/vericoding)
- Headline per-language success rates with off-the-shelf LLMs: Dafny 82.2%, Verus 44.2%, Lean 26.8%. — [arXiv 2509.22908](https://arxiv.org/abs/2509.22908). These figures are as given in the assignment brief and in the abstract. I could not re-fetch arXiv to confirm the per-model breakdown.

**FM-bench / FM-alpaca (Cao et al., "From Informal to Formal – Incorporating and Evaluating LLMs on Natural Language Requirements to Verifiable Formal Proofs", ACL 2025, arXiv 2501.16207)**
- About 18k instruction-response pairs across Coq, Lean4, Dafny, ACSL and TLA+, spanning six formal-verification tasks.
- The pairs were built by distilling gpt-4o and split into 14k fine-tuning pairs (fm-alpaca) and 4k benchmark pairs (fm-bench).
- Ten open-source LLMs were evaluated, including DeepSeek-R1.
- Models did well at writing proof segments when given the code or a detailed description of the proof steps.
- Fine-tuning improved results by up to nearly threefold. Fine-tuned 7–8B models reached performance comparable to DeepSeek-R1-671B (v3 abstract).
- Fine-tuning on formal data also improved maths, reasoning and coding performance.
- Sources: [arXiv 2501.16207v4](https://arxiv.org/html/2501.16207v4), [ACL Anthology 2025.acl-long.1310](https://aclanthology.org/2025.acl-long.1310) (via web-search summary, 2026-12-05).

**PutnamBench (Tsoukalas et al., arXiv 2407.11214)**
- 1,724 formalizations of Putnam problems 1962–2025: Lean 4 672, Isabelle 640, Coq/Rocq 412. — [PutnamBench README](https://github.com/trishullab/PutnamBench)
- Leaderboard results by language (`docs/results.json`, retrieved 2026-12-05; dates are "date-added"). Source: [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)
  - 2024-07-17, GPT-4o pass@10: Isabelle 1, Lean 1, Coq 1. DSP (GPT-4o): Isabelle 4. Sledgehammer: Isabelle 3. CoqHammer: Coq 0.
  - Lean 672/672 (100%), reported by several systems:
    - Humanfia, "GPT-5.6 ... xhigh reasoning in harness", 2026-08-27
    - Aleph Prover (Logical Intelligence), 2026-08-26
    - NEAR AI with DeepSeek V4: mean $0.17 per problem, 2026-09-04
    - Forall (Astrio), "Claude Opus 5 at xhigh reasoning": mean $3.52 per problem, 2026-09-24
    - Midas Prover, in no-answer mode: 2026-09-12
  - Lean, earlier milestones:
    - DeepSeek-Prover-V2: 47 (pass@1024), 2025-06-03
    - Goedel-Prover-V2: 86 (pass@184), 2025-07-22
    - Seed-Prover 1.5: 581, 2025-12-27
    - AxProverBase, "Claude Opus 4.5 in a minimal agent ... capped to 50 tool calls": 365, 2026-04-14
  - Isabelle 640/640 (100%): Varto "Using GPT-5.5 ... All problems solved. 130 requires formalization fixes", 2026-08-01.
  - Rocq: best entry 8/412, "Fable 5.1 Max", 2026-10-05. Very few Rocq submissions exist.

**Verus vs Dafny on the same source problems**
- Verus-Bench has 150 tasks, drawn partly from CloverBench (Dafny), MBPP (Dafny-translated) and Diffy. — [microsoft/verus-proof-synthesis README](https://github.com/microsoft/verus-proof-synthesis)
- Verus-Bench results (proof synthesis): AutoVerus (GPT-4o) 137/150 = 91.3%; few-shot GPT-4o baseline 67/150 = 44.7% (both dated 2024-09-10). — [verus-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json)

### Inferences
- Comparability warning: vericoding is the only source found with the same task type across three program-verification languages at scale. Its Dafny > Verus > Lean ordering is the opposite of the GitHub-volume ordering (Lean ≫ Dafny ≈ Verus-in-Rust annotations). This suggests that SMT-backed auto-active verification (Dafny/Verus) is easier for LLMs than tactic-based proof (Lean) for program-verification tasks, whatever the training volume. This is an inference: vericoding also differs by spec translation quality per language.
- PutnamBench shows that per-language results depend heavily on investment. Lean received dozens of specialised RL-trained provers. Isabelle was solved by one harnessed general model (GPT-5.5). Rocq has barely been attempted. A low Rocq score is therefore not evidence that Rocq is intrinsically harder.
- Maths theorem proving (PutnamBench, miniF2F) is not specification writing. It measures proof search inside an already-correct formal statement and should not be used to rank languages for software specification.

### Gaps
- I could not obtain the per-language numbers for the FM-bench language-variability RQ, AlgoVeri (arXiv 2602.09464), VerifyThisBench, or any 2026 multi-language benchmark (arxiv.org unreachable; web-search budget exhausted).
- I could not obtain the per-model vericoding table. The results CSV path given in the README returned 404 on the main branch.
- I found no benchmark that puts TLA+, Alloy, Z, B/Event-B, VDM, Promela, SMV, OCL, SysML v2, Gherkin or LTL side by side with each other under identical tasks.

## Q3. Single-language benchmarks with numbers

### Takeaway
Numbers exist for Lean (very many), Dafny, Verus and Isabelle. A first agentic TLA+ benchmark exists (SysMoBench, ICLR 2026), but I could not retrieve its scores. Spec-writing success is far lower than proof or code success when generated specs must be proved equivalent to a reference (CLEVER). Verifier-in-the-loop agents raise success dramatically: Verus 44.7% → 91.3%, and later 93.9% on 849 systems tasks.

### Cited Findings

**Lean 4: specification + implementation + proof (CLEVER, NeurIPS 2025, arXiv 2505.13938)**
- 161 HumanEval-derived problems.
- Task 1 generates a spec from natural language. Task 2 proves it equivalent to a hidden reference spec. Tasks 3–4 produce an implementation and its correctness proof.
- Specs are "non-computable" to prevent leaking the implementation.
- Source: [CLEVER README](https://github.com/trishullab/clever)
- Leaderboard, retrieved 2026-12-05 (pass@600-sec). Source: [CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)
  - Few-shot models: specs compile 71–87%, but spec certification is proved for only 0.6–1.2%.
    - GPT-4o-mini: 82.6% compiled / 1.24% proved
    - Claude-3.7: 87.0% / 0.62%
    - GPT-4o: 84.5% / 0.62%
    - DeepSeek-R1: 71.4% / 0.62%
  - End to end, few-shot: 0–0.62%.
  - COPRA-enhanced: Claude-3.7 81.4% / 1.24%; GPT-4o 76.4% / 1.86%; GPT-OSS-20b 78.3% / 1.24%.
  - "Claude Code, agentic proving (compiler-in-the-loop)":
    - spec compiled 100% / proved 41.6%
    - implementation compiled 94.4% / proved 64.6%
    - end-to-end 36.6% (59/161)
  - An alternative generated-spec pipeline reached 154/161 (95.7%), or 154/157 (98.1%) after excluding benchmark issues.

**Lean 4: maths theorem proving**
- DeepSeek-Prover-V2-671B: 88.9% on miniF2F-test; 49/658 PutnamBench problems. — [DeepSeek-Prover-V2 README](https://github.com/deepseek-ai/DeepSeek-Prover-V2)
- Goedel-Prover-V2:
  - 8B: 84.6% miniF2F at pass@32.
  - 32B: 88.0% at pass@32 standard, 90.4% in self-correction mode; 64 PutnamBench problems at pass@64.
  - Source: [Goedel-Prover-V2 README](https://github.com/Goedel-LM/Goedel-Prover-V2)
- Kimina-Prover Preview: 80%+ on miniF2F; 68.85% at pass@32. — [Kimina-Prover-Preview README](https://github.com/MoonshotAI/Kimina-Prover-Preview)
- Seed-Prover 1.5: "88% of the problems in PutnamBench", 11/12 Putnam 2025 problems. — [Seed-Prover README](https://github.com/ByteDance-Seed/Seed-Prover)
- FormalMATH (EMNLP 2026 Findings): 5,560 Lean4 statements. — [FormalMATH README](https://github.com/Sphere-AI-Lab/FormalMATH-Bench)
  - FormalMATH-All, pass@32: DeepSeek-Prover-V2-671B 28.31%, Kimina-Prover-7B 16.46%, Goedel-Prover 13.53%.
  - Pass@3200 (README table that appears to be FormalMATH-Lite): DeepSeek-Prover-V2-671B 61.88%, EvolProver 57.41%.
- PutnamBench Lean: saturated at 672/672 by several systems in Aug–Sep 2026 (see Q2). — [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)

**Dafny**
- DafnyBench (arXiv 2406.08467): 782 programs. The task is to fill in removed verification hints/annotations until Dafny verifies. — [DafnyBench README](https://github.com/sun-wendy/DafnyBench)
- Misu et al. (FSE 2024, arXiv 2402.00247), 178 MBPP problems:
  - GPT-4 produced verified, human-evaluated Dafny methods for 58% of problems with a retrieval-augmented chain-of-thought prompt.
  - It managed 19% with a contextless prompt and 10% with a signature prompt.
  - GPT-4 outperformed PaLM-2.
  - Source: [dafny-synthesis README](https://github.com/Mondego/dafny-synthesis)
- Clover (arXiv 2310.17807), CloverBench Dafny: LLMs are "reasonably successful at automatically generating formal specifications". The consistency checker accepts up to 87% of correct instances with zero false positives. — [Clover README](https://github.com/ChuyueSun/Clover)

**Verus (Rust)**
- Verus-Bench, 150 tasks: AutoVerus with GPT-4o 91.3%; few-shot GPT-4o 44.7% (2024-09-10). — [verus-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json)
- VeruSAGE-Bench: 849 repository-level proof tasks from Anvil, IronKV, NRKernel, ATMO, etc. Source: [verusage-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verusage-bench-results.json); arXiv 2512.18436.
  - VeruSAGE hands-off mode: Opus 4.5 797/849 = 93.9% (2026-01-21); Sonnet 4.5 80.9%; Sonnet 4 64.1%; GPT-5 50.1%; o4-mini 17.0%.
  - Hands-on mode: GPT-5 56.4%; o4-mini 41.1%.
  - AutoVerus baseline with o4-mini: 19.8%.

**TLA+**
- SysMoBench (ICLR 2026) targets TLA+ for 11 real systems: Asterinas spin/mutex/rwmutex, ringbuffer, etcd Raft, Redis Raft, Xline CURP, ZooKeeper and three PGo systems. — [SysMoBench README](https://github.com/specula-org/SysMoBench)
  - Metrics: SANY syntax, TLC runtime, transition validation against real execution traces, and expert invariants.
  - Aggregate weights are 0.15 / 0.15 / 0.35 / 0.35.
  - Live scores are only on sysmobench.com.

**Isabelle**
- PutnamBench Isabelle 640/640 by Varto with GPT-5.5 (2026-08-01). Earlier, 2024: DSP (GPT-4o) 4/640; Sledgehammer 3/640. — [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)

**Rocq/Coq**
- PutnamBench Rocq best 8/412 ("Fable 5.1 Max", 2026-10-05). In 2024, GPT-4o and COPRA (GPT-4o) solved 1 each; CoqHammer and Tactician solved 0. — [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)

**LTL**
- NL2LTL (IBM; ICAPS 2023 demo) translates natural-language utterances to LTLf formulas using GPT-3.x/GPT-4 or Rasa engines, with a filtering step. The README reports no accuracy figures. — [IBM/nl2ltl README](https://github.com/IBM/nl2ltl)

### Inferences
- Within Lean, the gap between "compiles" (~70–100%) and "proved faithful to a reference spec" (~1% few-shot, 42% agentic) on CLEVER is the clearest quantitative evidence that syntactic validity badly overstates spec-generation quality.
- The jumps from adding verifier feedback and agentic loops are large and repeated across languages:
  - Dafny: 10–19% → 58%
  - Verus: 44.7% → 91.3%
  - Lean CLEVER spec certification: ~1% → 41.6%
  The same pattern appears across languages, so the toolchain loop may matter as much as the choice of language. These are different studies and should not be compared numerically.

### Gaps
I could not retrieve numbers for:
- TLA+: arXiv 2606.05792, TLA+-Bench arXiv 2607.23425, SysMoBench scores
- Alloy: repair/generation studies
- nl2spec
- OCL generation; SysML v2 generation
- Event-B, Z, VDM, Promela, SMV
- Gherkin generation
- SMT-LIB generation
- Prolog
- ACSL and JML spec generation (AutoSpec, SpecGen)
- F* (PoPAI dataset)
- Why3, SPARK
- DafnyBench per-model success rates
- VERINA scores (repo reachable but scores only on verina.io and in the paper)

## Q4. Faithfulness: LLM-generated specs that compile but mean something else, and how this is detected

### Takeaway
Every benchmark that checks semantics, not just syntax, finds a large gap. Even human-written benchmark formalizations contain errors, discovered at scale only once strong provers or LLM checkers were applied. Detection methods in use:
- proving equivalence to a reference spec (CLEVER)
- checking consistency among code, docstring and spec (Clover)
- validating against real system traces (SysMoBench)
- multi-LLM semantic review plus human review (FormalMATH)
- "answer-faithfulness review" on leaderboards (PutnamBench)

### Cited Findings
- CLEVER (Lean): few-shot specs compile 71–87%, but at most 1.24% are proved equivalent to the reference. Agentic Claude Code reaches 41.6%. Its authors add an "alternative generated-specification pipeline to account for valid alternative formalizations of ambiguous natural-language tasks", under which 154/161 succeed, and they identify 4 benchmark issues (161 → 157). — [CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)
- Clover (Dafny): consistency checking among code, docstrings and formal annotations, using formal tools plus LLMs. It accepts up to 87% of correct instances with no false positives on CloverBench. — [Clover README](https://github.com/ChuyueSun/Clover)
- PutnamBench:
  - Varto's 640/640 Isabelle result notes that 130 problems required formalization fixes. — [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)
  - The leaderboard asks results to identify "any modified inputs, and the answer-faithfulness review procedure". It added a no-answer variant because 346 of 672 Lean problems contain an answer placeholder that could leak the answer. — [PutnamBench leaderboard page](https://github.com/trishullab/PutnamBench/blob/main/docs/leaderboard.html)
- miniF2F: Kimina-Prover "helps to identify at least 5 problems in the miniF2F-test dataset that were wrongly formalized". — [Kimina-Prover-Preview README](https://github.com/MoonshotAI/Kimina-Prover-Preview)
- The facebookresearch miniF2F fork has "many formal statement fixes". — [facebookresearch/miniF2F README](https://github.com/facebookresearch/miniF2F)
- FormalMATH: statement-generation pipeline of compiler checking, then "semantic verification by multiple LLMs", then logical filtering with a prover, then final human review. — [FormalMATH README](https://github.com/Sphere-AI-Lab/FormalMATH-Bench)
- Vericoding keeps specs that do not compile in a separate `issues` folder and includes "manual inspection reports on the successful runs". — [vericoding README](https://github.com/Beneficial-AI-Foundation/vericoding)
- SysMoBench (TLA+) checks semantic fidelity with transition validation against traces from real executions, weighted 0.35, plus expert-written invariants, weighted 0.35. Syntax and TLC runtime checks are weighted only 0.15 each. — [SysMoBench README](https://github.com/specula-org/SysMoBench)
- ProofNet: 371 Lean 3 autoformalization examples; Lean 4 ports exist. — [ProofNet README](https://github.com/zhangir-azerbayev/ProofNet)

### Inferences
- "Compiles / type-checks / model-checks" is a weak proxy for "means what was intended" in every language where it has been measured. When comparing languages, the check that matters is semantic: equivalence proof, trace conformance, or independent invariants.
- Languages whose toolchains support independent semantic checks can have faithfulness measured mechanically: TLA+ with TLC plus trace validation, Lean/Dafny/Verus with equivalence or implementation proofs, Alloy with instance enumeration. Languages without such checkers depend on human review. This inference follows from the detection methods listed above; I found no study comparing faithfulness across languages.

### Gaps
- I could not retrieve ProofNet# and Lean-GAP specifics (arXiv unreachable).
- I found no faithfulness study for Z, B/Event-B, VDM, Alloy, OCL, SysML v2, Gherkin or LTL in this session.

## Q5. Which properties of a language make LLM generation easier?

### Takeaway
The available quantitative evidence points to four factors:
- training-data volume, which is necessary but not sufficient (Lean has the most data among proof languages yet the lowest vericoding score)
- a high degree of proof automation in the checker (SMT-backed Dafny/Verus outperform tactic-based Lean on program verification)
- tight verifier feedback loops and agentic scaffolds (the largest measured effect)
- ecosystem investment in specialised models (Lean)

No controlled study isolates syntax similarity to mainstream languages.

### Cited Findings
- Volume ordering (GitHub repos, 2026-12-05): Lean 29,040 ≫ Rocq 8,995 ≫ Isabelle 1,543 ≈ TLA 1,605 > Dafny 821 > F* 597. — [GitHub search API](https://api.github.com/search/repositories?q=language:Lean)
- Vericoding performance ordering: Dafny 82.2% > Verus 44.2% > Lean 26.8%. — [arXiv 2509.22908](https://arxiv.org/abs/2509.22908) (numbers as in the assignment brief and abstract).
- Feedback and agentic effect:
  - Verus: 44.7% → 91.3% with AutoVerus generate-refine-repair (GPT-4o). — [verus-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json)
  - Verus systems tasks: o4-mini 17.0% hands-off vs 41.1% hands-on in VeruSAGE. — [verusage-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verusage-bench-results.json)
  - Lean CLEVER spec certification: ~1% few-shot → 41.6% agentic. — [CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)
  - Dafny: 10%/19% → 58% with RAG chain-of-thought. — [dafny-synthesis README](https://github.com/Mondego/dafny-synthesis)
- Fine-tuning on a modest multi-language formal corpus (14k pairs) gave up to nearly 3x improvement, and 7–8B models matched DeepSeek-R1-671B on fm-bench. So a small amount of targeted data can partly compensate for low pre-training volume. — [arXiv 2501.16207v4](https://arxiv.org/html/2501.16207v4)
- Model generation matters more than language in the 2024→2026 window:
  - PutnamBench Lean rose from 1/672 (GPT-4o, 2024) to 672/672 (several systems, 2026).
  - Isabelle rose from 1–4/640 to 640/640.
  - Source: [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)
- The low-resource-language code-generation literature (MultiPL-E / MultiPL-T) treats Racket, OCaml, Lua, R and Julia as low-resource. It builds fine-tuning data by translating Python examples with an LLM and filtering with tests. — [MultiPL-T README](https://github.com/nuprl/MultiPL-T)

**Per-language evidence matrix.** This synthesises the cited items above; cells marked "—" mean no evidence found in this session. Columns are NOT comparable across rows.

| Language | GitHub repos (2026-12-05) | In Stack v1 mapping? | Quantitative LLM evidence found |
|---|---|---|---|
| Python (baseline) | 37.2M | yes | — (baseline) |
| Haskell | 166K | yes | — |
| Prolog | 41K | only .prolog/.yap | — |
| Lean 4 | 29K (as "Lean") | yes | Vericoding 26.8%; CLEVER spec-certified 41.6% (agentic); miniF2F ~89–90%; PutnamBench 672/672 |
| Gherkin | 18K | yes ("Cucumber") | — |
| SPARK (Ada) | Ada 10.7K | Ada yes | — |
| Rocq/Coq | 9.0K | only .coq | PutnamBench 8/412; FM-bench included (numbers not retrieved) |
| Agda | 3.4K | yes | — |
| TLA+ | 1.6K | no | SysMoBench exists (scores not retrieved); FM-bench included |
| Isabelle | 1.5K | yes | PutnamBench 640/640 (GPT-5.5 + harness, 130 formalization fixes) |
| Alloy | 1.4K | yes | — (studies exist; not retrieved) |
| SMT-LIB | 1.4K ("SMT") | yes | — |
| Dafny | 0.8K | no | Vericoding 82.2%; Misu et al. 58%; DafnyBench 782 programs |
| Promela | 0.7K | no | — |
| F* | 0.6K | no | — |
| Verus | (inside Rust) | Rust yes | Vericoding 44.2%; Verus-Bench 91.3%; VeruSAGE 93.9% |
| ACSL / JML | (inside C/Java) | host yes | FM-bench included ACSL (numbers not retrieved) |
| Quint | 52 | no | — |
| SysML v2 | 2 | no | — |
| Z, VDM, B/Event-B, SMV, Why3, OCL, LTL | not a GitHub language | no | NL2LTL tool exists (no numbers) |

### Inferences
- Data volume alone does not predict success: Lean has about 35x more repositories than Dafny but scores about 3x lower on vericoding. Two mechanisms are plausible: (i) degree of automation, where SMT discharges proof obligations in Dafny/Verus so the LLM writes fewer proof steps; and (ii) the kind of Lean data, which is mostly mathlib maths rather than program verification. Neither has been isolated experimentally in the sources I could reach.
- Evidence from the past 18 months suggests that language choice now matters less than harness design (verifier-in-the-loop, agentic repair) and model generation. Pre-2025 per-language numbers are likely obsolete.
- For a software specification language, as opposed to a proof language, the most relevant measured signal is the faithfulness gap (Q4), and that has not been measured comparably across languages.

### Gaps
- I found no controlled study isolating syntax similarity to mainstream languages, or measuring the "auto-active vs. interactive" effect while holding data and tasks fixed.
- I found no study correlating per-language training volume with formal-language LLM accuracy across more than three languages.

## Q6. Industry reports (2024–2026) on using LLMs to write formal specifications or proofs

### Takeaway
The verifiable public industry activity is overwhelmingly on Lean (maths provers from ByteDance, DeepSeek, Mistral, Logical Intelligence, Axiomatic AI, Astrio and others). Microsoft is the most visible industrial user of LLMs for systems-level verification, with Verus (AutoVerus, VeruSAGE). For TLA+, the strongest visible activity is academic/industrial benchmarking on industrial systems (SysMoBench on etcd/Redis Raft/ZooKeeper). I could not verify AWS, Galois, Informal Systems or Lean FRO reports in this session.

### Cited Findings
- Microsoft: the [verus-proof-synthesis](https://github.com/microsoft/verus-proof-synthesis) repo hosts AutoVerus (OOPSLA 2025) and VeruSAGE, an "agentic framework that excels at complex systems verification". It covers 849 tasks from Anvil, IronKV, NRKernel, ATMO, a memory allocator, storage systems and the Vest serialiser. Best reported result: 93.9% with Opus 4.5 (2026-01-21). — [verusage-bench-results.json](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verusage-bench-results.json)
- Commercial Lean proving systems on PutnamBench in 2025–2026 (all Lean except Varto on Isabelle and one Rocq entry). Source: [PutnamBench results.json](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)
  - ByteDance Seed-Prover / Seed-Prover 1.5
  - DeepSeek-Prover-V2
  - Mistral "Leanstral 1.5" (588/672, 2026-07-19) and "Mistral Prover (DeepSeek V4 Pro + Leanstral)" (658/672)
  - Logical Intelligence "Aleph Prover" (672/672)
  - Axiomatic AI "Ax-Prover" / "AxProverBase"
  - Astrio "Forall" (672/672 with Claude Opus 5)
  - Midas Prover; NEAR AI; Varto (Isabelle 640/640 with GPT-5.5)
- Industrial systems used as TLA+ modelling targets in SysMoBench (ICLR 2026): etcd Raft, Redis Raft, Xline CURP, ZooKeeper, Asterinas OS primitives. — [SysMoBench README](https://github.com/specula-org/SysMoBench)
- Seed-Prover 1.0 solved 4/6 IMO 2025 problems in Lean (e.g. P4 with a 4,000-line formal proof). — [Seed-Prover README](https://github.com/ByteDance-Seed/Seed-Prover)

### Inferences
- Industrial LLM-for-formal-methods investment is concentrated in Lean (maths) and in Verus/Dafny-style program verification. Engineering specification languages (TLA+, Alloy, Event-B, VDM, Z, OCL, SysML v2) have little visible, quantified industrial LLM activity in the sources reachable here. This may reflect where benchmarks exist rather than where practice exists.

### Gaps
I could not verify the following in this session (company blogs and arXiv unreachable). These are leads to verify, recalled from model knowledge up to mid-2026, and are NOT findings:
- AWS "Automated Reasoning checks" in Amazon Bedrock Guardrails (natural-language policies translated to logic; GA announced around Aug 2025, with a claimed "up to 99% verification accuracy"), and AWS Kiro's spec-driven development (EARS-style requirements, not formal).
- DeepMind AlphaProof (Lean; Nature paper, about Nov 2025).
- Harmonic Aristotle (Lean; IMO 2025).
- Martin Kleppmann's Dec 2025 blog post predicting that AI will make formal verification mainstream (opinion).
- TLA+ Foundation GenAI challenge (2025).
- DafnyBench best success rate of about 68% (Claude 3 Opus) in arXiv 2406.08467.
- Baldur (Isabelle; FSE 2023, arXiv 2303.04910): 47.9% alone, 65.7% combined with Thor on PISA.
- SpecGen (JML; ICSE 2025, arXiv 2401.08807): verifiable specs for 279 of 385 programs.
- Galois, Informal Systems (Quint), Lean FRO: no report retrieved.

Each of these should be confirmed from its primary URL before use.
