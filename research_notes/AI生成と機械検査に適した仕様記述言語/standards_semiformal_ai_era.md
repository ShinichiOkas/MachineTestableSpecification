# Standardised modelling languages, semi-formal / structured-NL requirement languages, interface & behaviour description languages, and AI-era spec formats — evaluated as candidates for an AI-generatable, machine-checkable specification language (research as of 2026-12-05)

Evidence tags used below: **[F]** = page fetched and read in this session (2026-12-05); **[S]** = only a search-engine summary/snippet was seen, so the full text was NOT read and numbers should be checked against the original. Dates in parentheses are the source's publication date. For arXiv papers the date comes from the arXiv ID (YYMM). Criteria: C1 generality/expressiveness, C2 features suited to specification, C3 LLM training presence and generation performance, C4 machine-checking tools/maturity/licence/maintenance, C5 testing real implementations against the spec, C6 industrial track record, C7 human readability/learning cost.

Session limitations (these affect every section): arxiv.org, kiro.dev and cs.stanford.edu could not be fetched (blocked by network policy), so arXiv/Kiro/Stanford facts are [S]. The shared WebSearch budget ran out partway through, so **Japanese industrial cases were not researched at all** (see Gaps).

---

## Key Question 1 — Which candidates are genuinely general-purpose specification languages, and which are domain- or aspect-limited? (Per-candidate evaluation C1–C7)

### Takeaway
No candidate in this group combines all three of: target-unrestricted generality, rich specification constructs (quantifiers, sets/relations, contracts, temporal behaviour) and mature conformance testing of real implementations. **General in target and in expressiveness:** only SysML v2/KerML (FOL-grounded kernel, but young and with weak LLM generation), UML+OCL (no native temporal logic), Attempto Controlled English (FOL-expressive but practically dormant), and unconstrained Markdown/NL formats (EARS, Gherkin, AI-era spec files, which are general only because they are natural language). **General in target but limited in aspect:** TTCN-3 (test behaviour), Gherkin and Robot Framework (examples and tests), FRETish (temporal properties over signals, with no data structures), statecharts/SCXML (reactive control), DMN/FEEL (decisions), BPMN (processes). **Limited in both domain and aspect:** AADL/AGREE (embedded real-time), Simulink/Stateflow and Modelica (cyber-physical/physical), and the interface/data languages (OpenAPI, AsyncAPI, TypeSpec, Smithy, CUE, ASN.1, JSON Schema), which specify structure but not input/output relations or state.

### Cited Findings

#### 1. SysML v2 (textual notation) / KerML
- **Standard status:** OMG approved SysML v2.0, KerML 1.0 and the Systems Modeling API & Services 1.0 for final adoption ([OMG press release, 2025-07-21](https://www.omg.org/news/releases/pr2025/07-21-25.htm) [S]). The release repo says "As of 30 June 2025, these specifications have been formally adopted by OMG" and the formal specs were "updated editorially in March 2026 for submission to … ISO" ([systems-modeling/sysml-v2-release, accessed 2026-12-05](https://github.com/systems-modeling/sysml-v2-release) [F]). OMG spec pages give September 2025 as the publication date ([OMG SysML](https://www.omg.org/spec/SysML); [OMG KerML](https://www.omg.org/spec/KerML) [S]). *Conflict:* adoption date given as 30 June 2025 (repo) vs 21 July 2025 (press-release date). The repo date is the formal-adoption date.
- **C1/C2 – requirements as constraints:** In SysML v2 a `requirement def` specialises `ConstraintDefinition`, adding text, subject and requirement semantics on top of a Boolean constraint ([Ran Wei SysML v2 tutorial, Module 5](https://wrwei.github.io/tutorials/sysml/SysMLv2_Module5_Requirements_EN.html) [S]). Constraints can be `require`, `assume` or `assert` ([arXiv 2604.19390, Apr 2026](https://arxiv.org/pdf/2604.19390) [S]). A secondary paper quotes the OMG spec: "The effective constraint for the requirement is then a logical implication: if all the assumption constraints are true, all the required constraints must be true" (spec §7.21.2 / §8.4.17.1, quoted via a 2025 arXiv paper [S]). In other words, assume-guarantee contracts are built into the language.
- **C2 – formal semantics:** SysML v2 "has a formal semantics based on first-order logic" through the KerML Core layer, which defines the semantics of modelling elements as FOL axioms ([FBK, MODEVVA 2024](https://es-static.fbk.eu/tools/saws2/papers/MODEVVA2024/pdf/MODEVVA2024.pdf) [S]).
- **C4 – tools:**
  - The OMG pilot implementation (Jupyter kernel and Eclipse editors) is EPL-2.0 ([sysml-v2-release](https://github.com/systems-modeling/sysml-v2-release) [F]).
  - Eclipse SysON is a web-based SysML v2 tool from Obeo and CEA under EPL-2.0/LGPL-3.0 with 368 stars. Its README says it "will support the SysML v2 textual specifications as an exchange format", which suggests full textual round-trip was still partial at capture ([eclipse-syson/syson, accessed 2026-12-05](https://github.com/eclipse-syson/syson) [F]).
  - Sensmetry's SysIDE Editor is a "free and open source" VS Code extension for the textual notation. SysIDE Modeler is a paid product ([INCOSE resource page](https://www.incose.org/resource/sensmetry-syside-editor/) [S]; [MODELS 2024 Industry Day talk](https://conf.researchr.org/details/models-2024/models-2024-industry-day/21/SysIDE-SysML-v2-tool-enabling-the-System-as-Code-paradigm-overview-and-applicatio) [S]).
  - Commercial vendors: Dassault (CATIA SysML v2, vendor-claimed "full compliance") ([CATIA Magic 2026x docs](https://docs.nomagic.com/SYSML2P/2026x/catia-sysml-v2-solution-272740940.html) [S]) and Siemens (System Modeler) ([Siemens press release](https://news.siemens.com/en-us/siemens-system-modeler-for-sysml/) [S]). OMG's tool list is "for information only" and the SMC is building a conformance test suite ([OMG SysML v2 tools](https://www.omg.org/sysml/sysmlv2/sysml-tool/) [S]).
- **C3 – LLM generation:**
  - *SysMBench* has 151 human-curated scenarios and was used to evaluate 17 LLMs (10 general, 7 code) with zero-shot, few-shot, CoT and grammar prompting. The best results were BLEU 4% and SysMEval-F1 62%, and LLMs "perform poorly" overall ([arXiv 2508.03215, Aug 2025](https://arxiv.org/html/2508.03215v1) [S]). Most samples are vehicle/traffic scenarios (108) ([alphaXiv listing](https://alphaxiv.org/benchmarks/wuhan-university/sysmbench) [S]).
  - Direct prompting "often yields output that looks plausible but fails syntactic validation", with hallucinated SysML v1 syntax and non-existent v2 keywords (Cibrián et al. 2025, summarised in [arXiv 2606.23395, Jun 2026](https://arxiv.org/pdf/2606.23395) [S]).
  - Template-based multi-agent generation (SysTemp) ([arXiv 2506.21608, Jun 2025](https://arxiv.org/html/2506.21608v1) [S]) and conformance-driven iterative repair ([arXiv 2607.14162, Jul 2026](https://arxiv.org/pdf/2607.14162) [S]) are proposed to improve parser-level validity. No numbers were seen.
  - NPS explored LLM generation, modification and querying of SysML v2 using RAG ([NPS SYM-AM-24-048, 2024](https://dair.nps.edu/bitstream/123456789/5113/1/SYM-AM-24-048.pdf) [S]).
  - A separate comprehension benchmark, sysml-bench (132 tasks, Nomograph, 2026), also exists ([PyPI sysml-bench](https://pypi.org/project/sysml-bench/) [S]).
- **C6:** ESA presentations track SysML v2 "approaching industrial use" ([ESA indico presentation](https://indico.esa.int/event/386/contributions/6223/attachments/4266/6445/1015%20-%20SysML%20Version%202%20Approaching%20Industrial%20Use.pdf) [S]). No named production deployments of *v2* were found.
- **C5:** No source was found on testing real implementations against SysML v2 models (for example, executing `verification def` against a system under test).

#### 2. UML + OCL
- **C3 – LLM generation:**
  - Codex study (Abukhalaf, Hamdaqa, Khomh): adding UML model information to the prompt improves the validity of generated OCL ([arXiv 2303.16244, Mar 2023](https://arxiv.org/abs/2303.16244) [S]).
  - PathOCL (GPT-4): path-based prompt augmentation produces more valid and correct OCL than giving the whole class model. The authors' earlier finding was that "relying solely on English specifications in the prompt is insufficient" ([arXiv 2405.12450, May 2024](https://arxiv.org/html/2405.12450v1) [S]).
  - A fine-tuned model reportedly beats GPT-4 Turbo and Gemini 1.5 Pro on semantic similarity for OCL ([TUM mediaTUM thesis/paper](https://mediatum.ub.tum.de/doc/1760400/1760400.pdf) [S]; attribution to "Pan et al." is from the search summary and was not verified).
  - GPT-4o, GPT-4o-mini, DeepSeek-coder and Llama 3.1 were evaluated on OCL and Alloy versus Python ([arXiv 2603.05278, Mar 2026](https://arxiv.org/html/2603.05278v1) [S]).
  - A failure analysis finds LLM-generated OCL is "often syntactically valid, but … violate[s] the structural relationships defined in the UML model" ([arXiv 2609.26122, Sep 2026](https://arxiv.org/pdf/2609.26122) [S]).
- **C4:** Eclipse OCL is EPL-2.0 with 9,230 commits but only 6 GitHub stars, so the GitHub mirror shows a small community ([eclipse-ocl/org.eclipse.ocl, accessed 2026-12-05](https://github.com/eclipse-ocl/org.eclipse.ocl) [F]).
- No sources were found in this session for OCL/UML version numbers, runtime OCL checking tools (USE, Dresden OCL) or industrial OCL use (see Gaps).

#### 3. AADL + AGREE
- **C1/C2:**
  - AGREE is an assume-guarantee compositional verification annex for AADL. Its contracts use Lustre-like syntax and are translated to Lustre for model checking. It was developed by Rockwell Collins with the University of Minnesota and the University of Iowa under NASA funding, and is open source ([Rockwell Collins/UMN, arXiv 1502.03343, 2015](https://arxiv.org/pdf/1502.03343) [S]).
  - Limitation: contracts of leaf (lowest-level) components "are assumed to be true" and must be verified outside AADL/AGREE ([arXiv 1603.02130, 2016](https://arxiv.org/pdf/1603.02130) [S]).
- **C4:** AGREE is described as "a compositional, assume-guarantee-style model checker for AADL models", integrated into OSATE and using k-induction. It is BSD-3-Clause, with 641 commits, 25 stars, GitHub Actions CI, and a version that must match the OSATE version ([loonwerks/AGREE, accessed 2026-12-05](https://github.com/loonwerks/AGREE) [F]).
- **C6:** Rockwell Collins slides list a Boeing Unmanned Little Bird (DARPA HACMS) application ([NDIA 2016 slides, Whalen/Rockwell Collins](https://ndia.dtic.mil/wp-content/uploads/2016/systems/18869_Whalen_Rockwell_Collins_NDIA_Analytic_Composition_20161003_.pdf) [S]). A 2021 paper with Collins Aerospace authors formalised a human-machine-team architecture in AADL/AGREE ([arXiv 2110.12591, 2021](https://ar5iv.labs.arxiv.org/html/2110.12591) [S]). *Outdated flag:* most AGREE industrial evidence is from 2012–2016, and its current status at Collins was not confirmed.
- **C3:** No LLM studies of AADL or AGREE were found.

#### 4. Harel statecharts / SCXML
- **C1/C2:** SCXML has been a W3C Recommendation since 2015 ([W3C news, 2015](https://www.w3.org/news/2015/state-chart-xml-scxml-state-machine-notation-for-control-abstraction-is-a-w3c-recommendation) [S]). The spec calls itself "a generic state-machine based execution environment based on CCXML and Harel State Tables" ([W3C SCXML](https://www.w3.org/TR/scxml/) [S]). An implementation report and test suite exist ([W3C call for implementations, 2014](https://www.w3.org/news/2014/w3c-invites-implementations-of-state-chart-xml-scxml-state-machine-notation-for-control-abstraction) [S]).
- **C4/C5:** XState (MIT, 30.6k stars, v6 in beta) is "Inspired by the SCXML specification" and its core package includes "graph traversal and model-based testing utilities" ([statelyai/xstate, accessed 2026-12-05](https://github.com/statelyai/xstate) [F]). The README does not say XState implements the SCXML algorithm exactly.
- **C3:** No LLM studies of SCXML or statechart generation were found.

#### 5. Simulink / Stateflow
- **C3:**
  - SLGPT (GPT-2 transfer learning, EASE 2021) generated Simulink model files and found toolchain bugs ([arXiv 2105.07465, 2021](https://arxiv.org/abs/2105.07465) [S]; *outdated: pre-modern-LLM*).
  - In 2026, eight LLMs generated 38,400 Simulink-Stateflow mutants, up to 13× faster than a hand-engineered mutation approach ([arXiv 2602.04066, Feb 2026](https://arxiv.org/html/2602.04066v1) [S]).
  - SimuAgent is an LLM agent for Simulink modelling that comes with a benchmark, SimuBench ([arXiv 2601.05187, Jan 2026](https://arxiv.org/html/2601.05187) [S]).
- **C5/C6:** NASA analysed the ten Lockheed Martin Cyber-Physical Challenge problems end-to-end, from FRET requirements to model checking against Simulink models via CoCoSim ([Mavridou et al., RE 2020, NTRS 20205000433](https://ntrs.nasa.gov/citations/20205000433) [S]).
- No sources were fetched for MathWorks products (Simulink Requirements, Requirements Table, Design Verifier, Simulink Test) or for licensing (see Gaps).

#### 6. Modelica
- **C3:**
  - Building-control modules (Wan et al.): success rates reached 83%, and failures needed 1–8 hours of human repair. Claude-Sonnet-4 reached 100% compilation on basic logic blocks, while GPT-4o "consistently failed" zero-shot ([arXiv 2509.14623, Sep 2025](https://arxiv.org/pdf/2509.14623) [S]).
  - ModiGen (pass@1, partial table): DeepSeek-Coder-7B scored about 74% load, about 14% simulate and about 9% functional. LLaMA-3.1-8B scored about 61% load and about 10% simulate ([arXiv 2503.18460, Mar 2025](https://arxiv.org/pdf/2503.18460) [S]).
  - A 2026 fluid-systems benchmark concludes that executable Modelica generation "remains challenging", and that domain familiarity matters more than model size ([arXiv 2607.29389, Jul 2026](https://arxiv.org/pdf/2607.29389) [S]).
- **C4:** OpenModelica is licensed OSMC-PL, has 1.5k stars and 40,826 commits, provides nightly builds, and is backed by the non-profit Open Source Modelica Consortium ([OpenModelica/OpenModelica, accessed 2026-12-05](https://github.com/OpenModelica/OpenModelica) [F]).

#### 7. TTCN-3 (ETSI)
- **C4:** ETSI publishes conformance test suites for TTCN-3 *tools*. TS 102 950 (2024) covers the core language ES 201 873-1 ([ETSI TTCN-3 conformance test suites](https://ttcn-3.etsi.org/index.php/downloads/standards/conformance-test-suites) [S]). ETSI Testing Task Force T023 maintains the ES 201 873 series plus eight extension packages, including ES 203 790 (object-oriented features). New versions may follow change requests from 3GPP, OMA and others ([ETSI TTF T023](https://portal.etsi.org/STF/STFs/STFHomepages/T023) [S]). Eclipse TITAN is an open-source TTCN-3 toolset. Its reference guide is v10.0.0 from November 2023 ([Eclipse TITAN Reference Guide](https://download.eclipse.org/titan/ReferenceGuide.pdf) [S]; *possibly outdated*). The GitHub URL `eclipse-titan/titan.core` returned 404 on 2026-12-05 [F], so the repository has likely moved, probably to Eclipse GitLab (not verified).
- **C1/C5/C6:** Eclipse IoT-Testware uses TTCN-3 for conformance, performance and security testing of IoT protocols ([ETSI TTF T023](https://portal.etsi.org/STF/STFs/STFHomepages/T023) [S]). TTCN-3 is used for conformance, interoperability, regression and system testing ([Eclipse TITAN course part I](https://mirror.cs.odu.edu/eclipse/titan/TTCN3_Course_PartI_EclipseLicensed.pdf) [S]).
- **C3:** No LLM studies of TTCN-3 generation were found.

#### 8. DMN / FEEL
- **C4/C5:** The DMN TCK is a "community-led, vendor-neutral" Technology Compatibility Kit. It provides test cases, expected results and runners, aims at conformance level 3, ships runner profiles for Camunda, Drools and jDMN, and is Apache-2.0 ([dmn-tck/tck, accessed 2026-12-05](https://github.com/dmn-tck/tck) [F]).
- **C3:** One 2025 study checked LLM-generated DMN tables with test cases on the Camunda DMN engine and found out-of-the-box generation "erroneous in approximately 4.5% of cases". Failure modes were hallucinated closing tags, invented FEEL functions and misaligned table columns ([Ukrainian CSIT journal, 2025](https://csitjournal.khmnu.edu.ua/index.php/csit/article/download/486/317/1583) [S]; non-English and not peer-verified here). ChatGPT was also used to extract BPMN and DMN from examination regulations ([ENASE 2025](https://scitepress.org/publishedPapers/2025/134816/pdf/index.html) [S]).

#### 9. BPMN
- **C3:**
  - BEF4LLM benchmarks LLM-generated BPMN on four quality dimensions with 39 metrics. Generating valid BPMN-XML is flagged as a major weakness ([arXiv 2601.21787, Jan 2026](https://arxiv.org/html/2601.21787v1) [S]).
  - Five LLM-based BPMN tools were compared on clarity, correctness and completeness ([Drakopoulos et al., *Computation* 14(1), Jan 2026](https://www.mdpi.com/2079-3197/14/1/10) [S]).
  - Instruction-tuned open-weight models were evaluated on 180 descriptions across 15 domains ([arXiv 2512.12063, Dec 2025](https://arxiv.org/html/2512.12063v1) [S]).

#### 10. NASA FRET / FRETish
- **C1/C2/C4:**
  - FRET is Apache-2.0 at release v3.1.0. Requirements are written in restricted English and shown as natural language, formal logic and diagrams. The tool exports to formal analysis tools, generates requirement-based test cases with a coverage metric, and checks consistency between requirements ([NASA-SW-VnV/fret, accessed 2026-12-05](https://github.com/NASA-SW-VnV/fret) [F]).
  - For each requirement FRET produces both future-time and past-time metric LTL ([NASA NTRS 20200002241, "Bridging the Gap Between Requirements and Model Analysis"](https://ntrs.nasa.gov/citations/20200002241) [S]).
- **C5 – runtime monitors:**
  - FRET → Ogma → Copilot generates hard real-time C99 monitors ([Perez et al., TACAS 2022](https://link.springer.com/content/pdf/10.1007/978-3-030-99524-9_21) [S]; [ROS 2 monitoring, arXiv 2209.14030, 2022](https://arxiv.org/pdf/2209.14030.pdf) [S]). Monitors generated this way ran in flight inside ICAROUS ([arXiv 2012.03745, 2020](https://arxiv.org/pdf/2012.03745) [S]).
  - Ogma is Apache-2.0 with 595 stars. It outputs Copilot monitors, NASA cFS apps, ROS 2 packages and F′ components (ROS and F′ are marked "preliminary"). It accepts state-machine diagrams and SMV/literal properties, and its current README does not mention FRET ([nasa/ogma, accessed 2026-12-05](https://github.com/nasa/ogma) [F]).
  - Copilot is a stream-based runtime-verification language hosted in Haskell. It generates constant-time, constant-memory C99, has 842 stars, is maintained by Goodloe and Perez, and is NASA-funded ([Copilot-Language/copilot, accessed 2026-12-05](https://github.com/Copilot-Language/copilot) [F]).
  - A 2023 NASA talk lists three Ogma output modes (standalone, cFS, ROS 2) and an X-Plane demo ([NTRS 20230010722](https://ntrs.nasa.gov/citations/20230010722) [S]).
- **C6:** The ten Lockheed Martin CPS challenges were formalised in FRET with compact formalisations. The work exposed requirement ambiguities, undefined model parts and checker bugs ([RE 2020, NTRS 20205000433](https://ntrs.nasa.gov/citations/20205000433) [S]). FRET was also applied to a UTRC (Ireland) aircraft-engine controller, the "first … industrial use case … written by researchers that have not been involved [in] FRET's development" ([arXiv 2112.04251, Dec 2021](https://arxiv.org/pdf/2112.04251.pdf) [S]).
- **C3:**
  - ARTEMIS (ICSE 2026) uses FRETish as the intermediate representation for LLM translation. It reports 1.57× higher translation accuracy and up to 10.83× less manual validation effort than state-of-the-art baselines, on five safety-critical datasets ([ICSE 2026 PDF](https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf) [S]). *Authorship conflict:* the file name says "mendoza" while the search summary says "Katis and Trippel". This needs checking.
  - SpecVerify names manual translation into FRETish as a barrier to automation, and found that Claude, ChatGPT and Llama "occasionally misinterpret" specifications ([arXiv 2507.04857, Jul 2025](https://arxiv.org/html/2507.04857v1) [S]).
  - Going through FRETish first "significantly improved" accuracy compared with direct translation to temporal logic ([arXiv 2512.15788, Dec 2025](https://arxiv.org/pdf/2512.15788) [S]).

#### 11. EARS (Easy Approach to Requirements Syntax)
- **Origin:** EARS was introduced by Mavin, Wilkinson, Harwood and Novak (2009) ([cited in *Design Science* article on LLMs in RE](https://www.cambridge.org/core/journals/design-science/article/challenges-in-applying-large-language-models-to-requirements-engineering-tasks/1FC7666F0A0B4E7091D2D4B2D46321B5) [S]).
- **C3:**
  - LLM conversion of free-form requirements into MASTeR/EARS-style templates was rated similar to human rephrasing, especially for short requirements ([KIT publication](https://publikationen.bibliothek.kit.edu/1000194588/183886163) [S]).
  - A MoDRE 2026 paper tests LLMs filling RESPECT template placeholders and notes most placeholders are still completed manually ([MoDRE 2026](https://www.modre2026.ece.mcgill.ca/proceedings/MoDRE2026_4.pdf) [S]).
- **C5/C6:**
  - A study of EARS-based PLC testing in industrial settings exists ([Mälardalen University publication](https://www.es.mdu.se/pdf_publications/7171.pdf) [S]; details not read).
  - Kiro writes acceptance criteria in EARS ("WHEN … THE SYSTEM SHALL …") and extracts properties from them for property-based testing ([Kiro docs – correctness](https://kiro.dev/docs/specs/correctness/) [S]; [AWS Builder Center](https://builder.aws.com/content/3J3xvomwP3iF4K7U0mFkYLyRTF5/kiro-doesnt-just-write-tests-it-proves-properties) [S]).

#### 12. Attempto Controlled English (ACE)
- **C1/C2:** ACE is a restricted English that APE translates unambiguously into Discourse Representation Structures, a variant of first-order logic. It was "specifically designed for requirements specifications and knowledge representation" and maps to OWL/SWRL ([Attempto REWERSE paper](https://attempto.ifi.uzh.ch/site/pubs/papers/decoi2009rewerse.pdf) [S]).
- **C4:** APE outputs DRS, FOL, prenex normal form, TPTP, OWL and RuleML. It has 129 commits, 232 stars, a copyright range of 2008–2013, and sample version "6.7-131003" ([Attempto/APE, accessed 2026-12-05](https://github.com/Attempto/APE) [F]). *Outdated flag: no evidence of active development after about 2013.*
- **C3:** A 2025 ICAIL paper says parsing approaches such as ACE "faced complexity" and used Logical English with LLMs instead ([ICAIL 2025, Univ. Bologna repository](https://cris.unibo.it/retrieve/handle/11585/1052397/02652bcc-7fcc-4d5c-af0d-3eb068486a83/3769126.3769254.pdf) [S]). No evaluation of LLMs generating ACE was found.

#### 13. Gherkin / Cucumber
- **C3:**
  - GPT-3.5 and GPT-4 generated "error-free BDD acceptance tests" in a preliminary study that also covered Llama-2-13B and PaLM-2 ([arXiv 2403.14965, Mar 2024](https://arxiv.org/abs/2403.14965) [S]).
  - Seven LLMs were compared on Gherkin generation ([SBES 2025](https://sol.sbc.org.br/index.php/sbes/article/view/36996) [S]).
  - GPT-4 scored highest on text/semantic similarity metrics, while Claude 3 was rated highest by human experts and LLM judges ([arXiv 2603.04729, Mar 2026](https://arxiv.org/abs/2603.04729) [S]).
  - AutoUAT (GPT-4 Turbo, automotive industry partner): 95% of generated acceptance scenarios passed evaluation ([arXiv 2504.07244, Apr 2025](https://arxiv.org/html/2504.07244v1) [S]).
  - An LLM-as-judge study for Gherkin covered 20 model configurations including GPT-5 and 100 expert-annotated scripts ([arXiv 2512.01232, Dec 2025](https://arxiv.org/html/2512.01232v1) [S]).
  - Generating tests in two steps via Gherkin beat direct test generation ([arXiv 2506.06509, Jun 2025](https://arxiv.org/html/2506.06509v2) [S]).
- **C4:** The Gherkin parser is MIT-licensed with 11 implementations (.NET, Java, JS, Ruby, Go, Python, C, Perl, PHP, Dart, C++). Keywords are "translated into multiple languages" ([cucumber/gherkin, accessed 2026-12-05](https://github.com/cucumber/gherkin) [F]). Japanese support could not be confirmed because the language file was truncated when fetched.

#### 14. Robot Framework
- **C4/C5:** Robot Framework is Apache-2.0 with 12.0k stars and uses a plain-text, keyword-driven syntax. It targets acceptance testing, ATDD and RPA, and is "operating system and application independent". The non-profit Robot Framework Foundation sponsors development and owns the trademark ([robotframework/robotframework, accessed 2026-12-05](https://github.com/robotframework/robotframework) [F]).
- **C3:** No LLM studies of Robot Framework were found.

#### 15. OpenAPI (with AsyncAPI, TypeSpec, Smithy below)
- **C4/C6:** The OpenAPI Specification is "a community-driven open specification within the OpenAPI Initiative, a Linux Foundation Collaborative Project". It is Apache-2.0, has 31.4k stars and is run by a Technical Steering Committee ([OAI/OpenAPI-Specification, accessed 2026-12-05](https://github.com/OAI/OpenAPI-Specification) [F]).
- **C5:**
  - Schemathesis (ICSE 2022) found 755 bugs, of which 111 were HTTP 500s, 436 unexpected status codes, 52 non-conforming responses and 152 wrong or missing content. It found 1.4×–4.5× more unique defects than the second-best fuzzer for each target ([arXiv 2112.10328](https://arxiv.org/abs/2112.10328) [S]). *Conflict:* one summary says "14 of 16 targets", another says "16 services".
  - Schemathesis today is MIT-licensed with about 3.9k stars. It tests OpenAPI, GraphQL and gRPC and checks for server errors, schema conformance, validation bypass, stateful bugs via schema links, and broken object-level authorisation. Named users are Spotify, WordPress, JetBrains and Red Hat ([schemathesis/schemathesis, accessed 2026-12-05](https://github.com/schemathesis/schemathesis) [F]).
- **C3:**
  - SpeCrawler generated OpenAPI from API documentation, and Code Llama produced the highest proportion of valid specs (checked with a jsonschema validator) ([arXiv 2402.11625, Feb 2024](https://arxiv.org/pdf/2402.11625) [S]).
  - LRASGen generates OpenAPI from source code ([arXiv 2504.16833, Apr 2025](https://arxiv.org/html/2504.16833v1) [S]). RESTSpecIT infers OpenAPI specs black-box with LLMs ([arXiv 2402.05102](https://arxiv.org/html/2402.05102v2) [S]).
  - LLMs "often hallucinate endpoint URLs and parameter names" in API-usage code ([Maninger et al., TOSEM 2026, arXiv 2509.20172](https://arxiv.org/pdf/2509.20172v6) [S]).

#### 16. AsyncAPI
- The Linux Foundation has hosted AsyncAPI since March 2021 (Apache 2.0) and claimed production adoption tripled from 2019 to 2020 ([LF press release, 2021](https://www.linuxfoundation.org/press/press-release/linux-foundation-will-host-asyncapi-to-support-growth-and-collaboration-for-industrys-fastest-growing-api-spec) [S]; *outdated, vendor-reported*). AsyncAPI 3.0 was released in December 2023 and decoupled operations from channels ([IBM community blog, 2024-03-21](https://community.ibm.com/community/user/blogs/dale-lane1/2024/03/21/asyncapi-3) [S]). eBay adopted AsyncAPI ([InfoQ, May 2021](https://www.infoq.com/news/2021/05/ebay-adopts-asyncapi/) [S]).

#### 17. TypeSpec (Microsoft)
- TypeSpec 1.0 reached GA, with stable compiler, http and openapi packages and stable openapi3 and json-schema emitters ([TypeSpec 1.0 GA blog](https://typespec.io/blog/typespec-1-0-GA-release/) [S]; [release notes 2025-05-06](https://typespec.io/docs/release-notes/release-2025-05-06) [S]). It "can describe any API, not just Azure APIs", and client/server code generation is still in preview ([Microsoft Learn TypeSpec overview](https://learn.microsoft.com/en-us/azure/developer/typespec/overview) [S]). Many Azure service specs are authored in TypeSpec ([Azure SDK specs list](https://azure.github.io/azure-sdk/releases/latest/specs.html) [S]). The repo is MIT with 6.0k stars, and its sample models use `@minValue`, `@maxValue` and `@minLength` ([microsoft/typespec, accessed 2026-12-05](https://github.com/microsoft/typespec) [F]).

#### 18. Smithy (AWS)
- Smithy is a "protocol-agnostic interface definition language" under Apache 2.0. Models define "a service as a collection of resources, operations, and shapes", with resource lifecycle bindings such as read and list. Modules include smithy-linters, smithy-validation-model, smithy-diff and smithy-aws-protocol-tests. IDL 2.1 has been released ([smithy-lang/smithy, accessed 2026-12-05](https://github.com/smithy-lang/smithy) [F]). smithy-aws-traits is described as providing "traits and validators that are used by most AWS services" ([socket.dev package page](https://socket.dev/maven/package/software.amazon.smithy:smithy-aws-traits) [S]). IDL 2.0 added default values for structure members ([AWS Developer Tools blog](https://aws.amazon.com/blogs/developer/introducing-smithy-idl-2-0) [S]).

#### 19. CUE
- CUE places types and values in a single lattice, and unification is the greatest lower bound. Its roots are in Google's GCL, and it is described as "an open-source data validation language and inference engine with its roots in logic programming" ([cuelang.org About](https://cuelang.org/docs/about/) [S]; [The logic of CUE](https://cuelang.org/docs/concept/the-logic-of-cue) [S]; [CUE implementation notes](https://cue.googlesource.com/cue/+/HEAD/doc/ref/impl.md) [S]). The repo is Apache-2.0 with 6.4k stars and interoperates with JSON, YAML, TOML, XML, OpenAPI, Protobuf and JSON Schema ([cue-lang/cue, accessed 2026-12-05](https://github.com/cue-lang/cue) [F]). Whether v1.0 has shipped, and who the named adopters are, was not found.

#### 20. ASN.1
- **C3/C6:** A LoRA-fine-tuned LLaMA-class model was trained on 3GPP RRC messages linearised to keep their ASN.1 structure. It was evaluated on ASN.1 conformance, field-level coverage and uplink→downlink state-machine conformance, and accepted to IEEE JSAC in 2026 ([arXiv 2505.16821](https://arxiv.org/html/2505.16821v5) [S]; [White Rose eprint](https://eprints.whiterose.ac.uk/id/eprint/239458/1/Ziming%20Liu_JSAC_main.pdf) [S]). This is indirect evidence that ASN.1 is the data language of 3GPP RRC and that general LLMs needed fine-tuning for it.

#### 21. JSON Schema
- The json-schema-spec repository holds work in progress on the next IETF Internet-Drafts and carries an "Active" status. It is dual-licensed BSD-3/AFL-3.0 with 5.2k stars ([json-schema-org/json-schema-spec, accessed 2026-12-05](https://github.com/json-schema-org/json-schema-spec) [F]).
- JSONSchemaBench (ICML 2025) has about 10K real-world schemas in 10 datasets and was used with the official JSON Schema Test Suite. It evaluated six constrained-decoding frameworks: Guidance, Outlines, llama.cpp, XGrammar, OpenAI and Gemini. The benchmark is "a significant challenge for both LLMs and constrained decoding frameworks", and Guidance performed best ([arXiv 2501.10868, Jan 2025](https://arxiv.org/html/2501.10868v3) [S]; [ICML 2025 page](https://icml.cc/virtual/2025/51849) [S]).

#### 22. AI-era spec formats (Kiro, Spec Kit, Tessl, OpenSpec, BMAD)
Evidence for these is in Key Question 3.

### Inferences
*(Everything below is analyst judgement built on the cited findings above. It is not itself sourced fact.)*

**Generality verdict per candidate (C1):**
- **SysML v2 / KerML: General (with caveats).** KerML's FOL-grounded kernel and the requirement/constraint/state/action constructs do not restrict the target to hardware, so software systems can be modelled. The idioms and tooling are aimed at systems engineering, though, and there are no native LTL-style temporal operators in the evidence gathered. *More general than commonly assumed:* yes, because the assume/require implication semantics make it a contract language and not just a diagramming notation.
- **UML + OCL: General for structure and data contracts.** It covers invariants, pre/post-conditions and collection quantifiers. Temporal behaviour relies on UML state machines, which are only semi-formal.
- **AADL + AGREE: Domain-limited** to embedded real-time architectures with synchronous dataflow contracts.
- **Statecharts / SCXML: Aspect-limited** to reactive control behaviour. It is executable (a "how" model) and the SCXML algorithm is deterministic, so it underspecifies poorly.
- **Simulink / Stateflow: Domain-limited** to control and signal-processing CPS, and proprietary.
- **Modelica: Domain-limited** to physical/hybrid systems. It is not a requirements language.
- **TTCN-3: Target-general, aspect-limited.** It can test any system with message- or procedure-based interfaces (telecom, IoT and others per ETSI T023), but what it specifies is test behaviour, not the system. *More general than commonly assumed:* yes. It is not telecom-only, and template matching gives partial/underspecified expectations of responses.
- **DMN / FEEL: Aspect-limited** to decision logic with no state or temporal behaviour. FEEL may be a more general side-effect-free expression language than assumed, but this was not verified here.
- **BPMN: Aspect-limited** to process orchestration.
- **FRET / FRETish: Aspect-limited** to temporal properties over a component's variables, with no data structures, sets or relations. It is target-agnostic within reactive systems (aircraft, engine controller, ROS 2 robots). *More general than commonly assumed:* it is not NASA-only, as the UTRC engine controller and ROS 2 cases show.
- **EARS: Target-general because it is natural language**, but not formal. Its generality is the generality of English.
- **ACE: General in expressiveness (FOL)**, but practically dormant.
- **Gherkin: Target-general, aspect-limited.** It expresses examples, not universal properties.
- **Robot Framework: Target-general test language, aspect-limited.** It does not specify systems.
- **OpenAPI, AsyncAPI, TypeSpec, Smithy: Aspect-limited** to the interface surface (shapes, operations, status codes). They do not relate inputs to outputs or describe state transitions. Smithy's resource-lifecycle modelling is somewhat more than shapes.
- **CUE: Aspect-limited** to data and configuration constraints. Lattice unification makes it more expressive than JSON Schema.
- **ASN.1: Aspect-limited** to message and data structures and encodings.
- **JSON Schema: Aspect-limited** to data shapes.
- **AI-era Markdown spec formats: Target-general** because they are natural language. Machine checking is mostly structural (see Key Question 3).

**Summary rating table.** Legend: ◎ strong, ○ adequate, △ weak or partial, × absent or unsuitable. Ratings are analyst judgement based on the findings above. C3 ratings mix evidence of training presence (mostly a weak proxy, such as GitHub popularity) with measured generation performance where it exists.

| Candidate | C1 Generality | C2 Spec features | C3 LLM | C4 Checking tools | C5 Test impl. | C6 Industry | C7 Readability | One-line justification |
|---|---|---|---|---|---|---|---|---|
| SysML v2 / KerML | ○ | ○ | △ | ○ | △ | △ | ○ | FOL-grounded contracts and requirements, but best LLM F1 was 62% / BLEU 4%, v2 was adopted only in 2025, and no implementation-testing path was evidenced |
| UML + OCL | ○ | ○ | △ | △ | △ | ○ | ○ | Invariants, pre/post-conditions and quantifiers, but LLM output is often syntactically valid yet structurally wrong; small tool community |
| AADL + AGREE | △ | ○ | × | ○ | △ | ○ | △ | Strong assume-guarantee checking, but limited to embedded architectures; industrial evidence dates from 2015–16 |
| Statecharts / SCXML | △ | △ | △ | ○ | ○ | ○ | ○ | Executable W3C standard plus XState model-based testing, but covers reactive control only |
| Simulink / Stateflow | △ | ○ | △ | ○ | ◎ | ◎ | ○ | Dominant in CPS (LM challenge cited), proprietary, LLM generation immature |
| Modelica | × / △ | △ | △ | ○ | △ | ○ | △ | Physical modelling; LLMs reach roughly 14% simulate success in one benchmark |
| TTCN-3 | ○ (target) / △ (aspect) | △ | × | ○ | ◎ | ◎ | △ | Executes tests against real SUTs with an ETSI standard and conformance suites; no LLM evidence |
| DMN / FEEL | △ | ○ | △ | ○ | ○ | ○ | ○ | TCK and engines; about 4.5% LLM error in a single non-verified study |
| BPMN | △ | △ | △ | ○ | △ | ◎ | ◎ | Process-only; generating valid BPMN-XML is an LLM weakness |
| FRET / FRETish | △ | ◎ (temporal) | △ | ○ | ◎ | ○ | ◎ | NL→pmLTL/ftLTL plus C99 runtime monitors; no data structures |
| EARS | ○ | △ | ○ | △ | △ | ○ | ◎ | Readable templates without formal semantics; now Kiro's default |
| Attempto CE | ○ | ○ | × | △ | × | × | ○ | FOL-expressive CNL; tooling dormant since about 2013 |
| Gherkin / Cucumber | ○ | △ | ◎ | ○ | ◎ | ◎ (inferred) | ◎ | LLMs produce it well and it executes, but only examples |
| Robot Framework | ○ | × | △ | ○ | ◎ | ○ | ○ | Test automation language, not a specification language |
| OpenAPI | △ | △ | ◎ | ◎ | ◎ | ◎ | ○ | Schemathesis finds real bugs; interface surface only |
| AsyncAPI | △ | △ | ○ | ○ | △ | ○ | ○ | Event-API surface; little conformance-testing evidence |
| TypeSpec | △ | △ | △ | ○ | △ | ○ | ○ | Compact API DSL (GA in 2025) emitting OpenAPI and JSON Schema |
| Smithy | △ | △ / ○ | △ | ○ | △ | ◎ | ○ | Resources and lifecycle; used by most AWS services (per package description) |
| CUE | △ | ○ (data) | △ | ○ | ○ | △ | ○ | Lattice-based data constraints; adoption unverified |
| ASN.1 | △ | △ | △ | ○ | ○ | ◎ | △ | Telecom data notation; fine-tuning was needed in the RRC study |
| JSON Schema | △ | △ | ◎ | ◎ | ○ | ◎ | ○ | Native to LLM structured output; data shapes only |
| Kiro specs (EARS + PBT) | ◎ (NL) | △ | ◎ | △ | ○ | △ | ◎ | EARS criteria turned into property-based tests; proprietary IDE feature |
| GitHub Spec Kit | ◎ (NL) | × / △ | ◎ | △ | △ | △ | ◎ | Markdown templates; consistency analysis is agent-driven |
| Tessl | ◎ (NL) | △ | ◎ | △ | ○ | △ | ◎ | `[@test]` links from requirements to tests; scripts check link validity |
| OpenSpec | ◎ (NL) | △ | ◎ | △ | △ | △ | ◎ | SHALL + WHEN/THEN deltas in Markdown |

### Gaps
- **Japanese industrial cases (C6) were not researched for any candidate** because the search budget ran out. These are hypotheses to verify, not findings: JMAAB/MAB modelling guidelines and Simulink MBD in Japanese automotive; Modelica use at Japanese OEMs; JAXA's MBSE/SysML activities; TTCN-3 in Japanese telecom/ITS conformance testing; EARS adoption in Japanese automotive or embedded RE; OpenAPI in Japanese Digital Agency API guidance; Kiro/Spec Kit adoption by Japanese SIers; Gherkin's Japanese keywords.
- **Facts not sourced in this session** (well-known but not verified; check before use): UML 2.5.1 and OCL 2.4 versions and dates; AADL SAE AS5506 revision; BPMN ISO/IEC 19510 status; DMN current version (1.5/1.6); ASN.1 ITU-T X.680 edition; JSON Schema 2020-12 as current release; OpenAPI 3.1/3.2 versions; MathWorks Simulink Requirements, Requirements Table and Design Verifier capabilities; FEEL quantifiers and higher-order functions; KerML library functions (`forAll`, `exists`) and time slices/snapshots; TTCN-3 adaptation layers (SUT adapter, codecs); EARS's Rolls-Royce origin and industrial adopters.
- **SysML v2 executable semantics:** no source was found on whether the pilot implementation or any tool executes SysML v2 behaviour, or on running SysML v2 verification cases against a real implementation.
- **No LLM generation studies found** for AADL/AGREE, SCXML/statecharts, TTCN-3, Robot Framework, AsyncAPI, TypeSpec, Smithy, CUE or ACE.
- **Exact numbers missing:** OCL syntactic-validity percentages (Codex and PathOCL), nl2spec accuracy, NL2LTL accuracy, SysMBench per-model syntax-validity rates. All were in papers that could not be fetched (arxiv.org blocked).
- **Current versions and release dates** were not visible for FRET (v3.1.0, date unknown), Ogma, Copilot, CUE (v1.0?), Schemathesis, AGREE and TITAN. Where Eclipse TITAN is hosted now is unknown (the GitHub URL returns 404).
- **The 2025 TTCN-3 V4.17.1 / new-major-release information** appeared only on a page with a suspicious URL and was excluded.

---

## Key Question 2 — Do any candidates combine high LLM familiarity with formal, machine-checkable semantics?

### Takeaway
No candidate scores high on both axes. Languages with demonstrated LLM generation quality (Gherkin, OpenAPI, JSON Schema, EARS-style Markdown) have shallow or example-only semantics. Those with formal semantics (SysML v2/KerML, OCL, FRETish→LTL, AGREE/Lustre, ACE→FOL) show weak or unmeasured LLM generation. The most promising pattern in the 2025–2026 literature is to use **a structured-NL intermediate layer that is then compiled to formal logic**: FRETish as an intermediate representation for LLM translation, and Kiro's EARS→property-based tests. Generating the formal language directly performs worse.

### Cited Findings
- **Formal modelling languages:**
  - SysML v2: best SysMEval-F1 was 62% and best BLEU 4% across 17 LLMs ([arXiv 2508.03215](https://arxiv.org/html/2508.03215v1) [S]). Hallucinated SysML v1 syntax and non-existent v2 keywords are typical ([arXiv 2606.23395](https://arxiv.org/pdf/2606.23395) [S]).
  - OCL: English-only prompts are "insufficient for generating reliable OCL" ([arXiv 2405.12450](https://arxiv.org/html/2405.12450v1) [S]), and outputs are "often syntactically valid" but violate model structure ([arXiv 2609.26122](https://arxiv.org/pdf/2609.26122) [S]).
  - Modelica: about 74% load vs about 14% simulate vs about 9% functional for DeepSeek-Coder-7B ([arXiv 2503.18460](https://arxiv.org/pdf/2503.18460) [S]).
- **NL → temporal logic:**
  - nl2spec (CAV 2023) used Codex and Bloom with an interactive web interface, evaluated on an expert user-study benchmark ([arXiv 2303.04864](https://arxiv.org/abs/2303.04864) [S]; [Springer CAV 2023](https://link.springer.com/10.1007/978-3-031-37703-7_18) [S]). *Outdated: Codex has been retired.*
  - NL2LTL (IBM, AAAI 2023 demo; MIT licence; GPT-3.x/GPT-4 and Rasa engines; 107 stars) ([IBM/nl2ltl, accessed 2026-12-05](https://github.com/IBM/nl2ltl) [F]; [AAAI 2023](https://ojs.aaai.org/index.php/AAAI/article/view/27068) [S]).
  - A 2025 benchmark argues that reported NL→LTL accuracies (often >90%) ignore grounding of atomic propositions and that accuracy drops sharply once grounding is required. It evaluated nl2spec, NL2TL and NL2LTL ([VLTL-Bench, arXiv 2507.00877, Jul 2025](https://arxiv.org/html/2507.00877v1) [S]).
  - A 2026 paper finds LLMs often fail to reveal logical structure when translating English to LTL ([arXiv 2604.07321, Apr 2026](https://arxiv.org/html/2604.07321v1) [S]).
  - Using FRETish as the intermediate representation gives 1.57× accuracy and up to 10.83× less validation effort ([ARTEMIS, ICSE 2026](https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf) [S]). A FRETish-first two-step translation beat direct translation ([arXiv 2512.15788](https://arxiv.org/pdf/2512.15788) [S]). A short survey identifies translation accuracy as the key concern and recommends iterative refinement ([arXiv 2506.11874, Jun 2025](https://arxiv.org/pdf/2506.11874) [S]).
- **Semi-formal and structured languages:**
  - Gherkin: GPT-4 produced "error-free" BDD tests ([arXiv 2403.14965](https://arxiv.org/abs/2403.14965) [S]). 95% of AutoUAT scenarios passed in an automotive setting ([arXiv 2504.07244](https://arxiv.org/html/2504.07244v1) [S]).
  - EARS-like templates: LLM conversions were rated on a par with human rephrasings ([KIT](https://publikationen.bibliothek.kit.edu/1000194588/183886163) [S]).
  - DMN: about 4.5% error rate ([CSIT 2025](https://csitjournal.khmnu.edu.ua/index.php/csit/article/download/486/317/1583) [S]). BPMN: valid BPMN-XML generation is a major weakness ([arXiv 2601.21787](https://arxiv.org/html/2601.21787v1) [S]).
- **Data and interface languages:** JSON Schema is the target format of constrained decoding across six frameworks, yet still challenging ([JSONSchemaBench](https://arxiv.org/html/2501.10868v3) [S]). For OpenAPI, Code Llama produced the most valid specs in SpeCrawler ([arXiv 2402.11625](https://arxiv.org/pdf/2402.11625) [S]), while LLMs hallucinate endpoints when *using* APIs ([arXiv 2509.20172](https://arxiv.org/pdf/2509.20172v6) [S]). ASN.1/RRC needed LoRA fine-tuning ([arXiv 2505.16821](https://arxiv.org/html/2505.16821v5) [S]).
- **Popularity proxies** (GitHub stars, accessed 2026-12-05; *not* a measure of training-data share): Spec Kit 153.9k ([F](https://github.com/github/spec-kit)), OpenSpec 76.5k ([F](https://github.com/Fission-AI/OpenSpec)), OpenAPI spec 31.4k ([F](https://github.com/OAI/OpenAPI-Specification)), XState 30.6k ([F](https://github.com/statelyai/xstate)), Robot Framework 12.0k ([F](https://github.com/robotframework/robotframework)), CUE 6.4k ([F](https://github.com/cue-lang/cue)), TypeSpec 6.0k ([F](https://github.com/microsoft/typespec)), JSON Schema spec 5.2k ([F](https://github.com/json-schema-org/json-schema-spec)), Kiro issue tracker 4.5k ([F](https://github.com/kirodotdev/Kiro)), Schemathesis 3.9k ([F](https://github.com/schemathesis/schemathesis)), Smithy 2.4k ([F](https://github.com/smithy-lang/smithy)), OpenModelica 1.5k ([F](https://github.com/OpenModelica/OpenModelica)), Copilot 842 ([F](https://github.com/Copilot-Language/copilot)), Ogma 595 ([F](https://github.com/nasa/ogma)), Gherkin parser 430 ([F](https://github.com/cucumber/gherkin)), SysON 368 ([F](https://github.com/eclipse-syson/syson)), APE 232 ([F](https://github.com/Attempto/APE)), NL2LTL 107 ([F](https://github.com/IBM/nl2ltl)), AGREE 25 ([F](https://github.com/loonwerks/AGREE)), Eclipse OCL 6 ([F](https://github.com/eclipse-ocl/org.eclipse.ocl)).

### Inferences
- **A pattern recurs:** LLMs do well on languages that look like natural language or JSON/YAML (Gherkin, EARS, OpenAPI, JSON Schema) and poorly on languages that need precise reference to a metamodel or model context (SysML v2, OCL, Modelica simulation semantics, BPMN-XML). Syntax validity is consistently a weak proxy for semantic correctness (OCL, Modelica, VLTL-Bench).
- **A layered architecture fits the evidence:** structured NL (FRETish- or EARS-like) that the LLM writes well, compiled deterministically into a formal target (pmLTL, PBT properties). Both ARTEMIS and the FRETish-first study support this.
- **Partial exceptions:** OpenAPI + JSON Schema come closest to "high LLM familiarity plus mechanically checkable plus testable against implementations" (Schemathesis), but only for the interface surface. The semantics checked are shape and status code, not functional behaviour.
- **SysML v2 is the only standardised general language here with FOL semantics and assume/require contracts,** but its LLM-familiarity gap is large and documented. Training presence is probably low because v2 has only been public since 2023 (beta) and 2025 (formal).

### Gaps
- No quantitative measure of each language's share in LLM pre-training corpora was found. Star counts are only a proxy.
- No head-to-head benchmark across these languages using the same requirements and the same models exists in what was found.
- The 2025–2026 frontier models (for example GPT-5 or Claude 4.x) were not evaluated in most of the SysML v2, OCL and FRETish studies found, apart from Claude-Sonnet-4 in the Modelica study and GPT-5 in the Gherkin-judge study.
- No direct measurement of LLM accuracy writing FRETish itself was found (as opposed to using it as an intermediate representation).

---

## Key Question 3 — What do 2025–2026 AI-native spec-driven development tools use, and is any of it machine-checkable beyond structure?

### Takeaway
Every major AI-native SDD tool uses **Markdown with light structured-NL conventions**: Kiro uses EARS ("WHEN … THE SYSTEM SHALL"), OpenSpec and Tessl use SHALL/MUST requirements with WHEN/THEN scenarios, and Spec Kit uses spec/plan/tasks templates plus a "constitution". Machine checking is mostly **structural** (required sections, links to tests, consistency analysis performed by an LLM agent). The clearest beyond-structure checking is **Kiro's "correctness" feature**, which derives executable properties from EARS criteria and runs property-based tests against the code. Its spec itself is still not a formal language. Tessl links each requirement to a test file (`[@test]`), so conformance is delegated to ordinary tests.

### Cited Findings
- **Kiro (AWS):**
  - Specs produce `requirements.md` (user stories plus EARS acceptance criteria), `design.md` (architecture, sequence diagrams) and `tasks.md` ([AWS Builder Center: Kiro specs](https://builder.aws.com/content/3DWagLjqsjIIIJ9evVne8P4ZbD6/kiro-specs-stop-improvising-and-start-planning-features-with-ai) [S]; [Kiro docs – specs](https://kiro.dev/docs/specs/) [S]).
  - The "correctness" feature extracts properties from EARS requirements, and test tasks link back to requirement numbers. Kiro's own docs say "not every requirement maps cleanly to a property", and requirements that depend on external services or non-deterministic behaviour may suit example-based tests better. The docs list this feature as IDE-only ([Kiro docs – correctness](https://kiro.dev/docs/specs/correctness/) [S]; [AWS Builder Center: "Kiro doesn't just write tests, it proves properties"](https://builder.aws.com/content/3J3xvomwP3iF4K7U0mFkYLyRTF5/kiro-doesnt-just-write-tests-it-proves-properties) [S]).
  - The public tracker describes Kiro as spanning IDE, CLI, Web, Mobile and "Crew". Requirements Analysis "finds contradictions, ambiguities, and gaps before coding", and correctness turns "requirements into executable properties". The repo is an issue tracker with 4.5k stars and the product source is not public ([kirodotdev/Kiro, accessed 2026-12-05](https://github.com/kirodotdev/Kiro) [F]).
  - *Possible conflict:* the docs say correctness is IDE-only, while the tracker lists many surfaces. Availability may have changed over time.
  - New spec types were added for bug-fix and design-first workflows ([Kiro blog](https://kiro.dev/blog/specs-bugfix-and-design-first/) [S]).
- **GitHub Spec Kit:**
  - MIT licence, 153.9k stars, with slash commands `/speckit-constitution`, `/speckit-specify`, `/speckit-plan`, `/speckit-tasks`, `/speckit-implement` and `/speckit-converge`. Outcomes are recorded as verdicts (`Converged`; `verified`/`partial`/`failed` for bug fixes; `go`/`needs-clarification`/`kill` for assessments). The README mentions "consistency analysis" and checklists, and says artifacts are "Markdown artifacts" built from reusable templates ([github/spec-kit, accessed 2026-12-05](https://github.com/github/spec-kit) [F]).
  - Announced on 2025-09-15 ([Microsoft developer blog](https://developer.microsoft.com/blog/spec-driven-development-spec-kit) [S]).
  - `constitution.md` lives at `.specify/memory/`. `spec.md` is technology-neutral and `plan.md` holds the technical decisions ([Microsoft Learn module](https://learn.microsoft.com/en-us/training/modules/spec-driven-development-github-spec-kit-enterprise-developers/3-examine-github-spec-kit) [S]).
- **Tessl:**
  - `.spec.md` files have YAML frontmatter (name, description, targets) and optional API-contract code blocks. `[@test]` links to test files sit inline next to the requirement they verify ([Tessl spec-format](https://tessl.io/registry/tessl-labs/spec-driven-development/files/spec-format.md) [S]; [spec-format compliance rule](https://tessl.io/registry/tessl-labs/spec-driven-development/files/rules/spec-format-compliance.md) [S]).
  - The "spec-as-source" variant builds on OpenSpec. Requirements use SHALL/MUST followed by "**Verified by**: [@test]". An implementation is "not complete until every file referenced by a [@test] annotation exists on disk", and bundled scripts check link validity and target ownership ([Tessl spec-as-source rules](https://tessl.io/registry/spec-driven-development/spec-as-source/3.1.1/files/rules/spec-as-source.md) [S]).
- **OpenSpec (Fission-AI):** MIT licence, 76.5k stars. Requirements use "SHALL", scenarios use **WHEN**/**THEN**, and changes are written as "## ADDED Requirements" deltas. It works with "30+ AI assistants via skills" ([Fission-AI/OpenSpec, accessed 2026-12-05](https://github.com/Fission-AI/OpenSpec) [F]). Thoughtworks Radar highlights its focus on spec deltas rather than complete upfront specs ([Thoughtworks Radar – OpenSpec](https://www.thoughtworks.com/radar/tools/openspec) [S]). Version reports conflict (v1.8.x in one January 2026 paper versus v1.3.1 in April 2026) ([agentic-ai readthedocs](https://agentic-ai.readthedocs.io/en/latest/Standards/openspec/) [S]; [SDD frameworks comparison](https://davidedaniel.github.io/research/papers/sdd-frameworks/frameworks-comparison.html) [S]).
- **BMAD Method:** It simulates an agile team (Analyst → PM (PRD) → Architect → Scrum Master (stories) → Dev → QA) and produces PRDs, architecture documents and stories. No precise file-format specification was found ([DEV Community comparison, 2026](https://dev.to/willtorber/spec-kit-vs-bmad-vs-openspec-choosing-an-sdd-framework-in-2026-d3j) [S]; [Medium: Spec Kit, BMAD and Agent OS](https://medium.com/@tim_wang/spec-kit-bmad-and-agent-os-e8536f6bf8a4) [S]). *Low-authority sources.*
- **Independent assessments:**
  - Birgitta Böckeler (martinfowler.com) notes the definition of SDD is unsettled and identifies three levels: spec-first, spec-anchored and spec-as-source ([martinfowler.com: Understanding Spec-Driven-Development: Kiro, spec-kit, and Tessl](https://www.martinfowler.com/articles/exploring-gen-ai/sdd-3-tools.html) [S]; [InfoWorld](https://infoworld.com/article/4171332/four-cutting-edge-tools-for-spec-driven-development.html) [S]).
  - Thoughtworks Radar placed SDD in **Assess** (November 2025), calling the workflows "elaborate and opinionated" and noting some spec files are hard to review ([Thoughtworks Radar – SDD](https://www.thoughtworks.com/radar/techniques/spec-driven-development) [S]). It placed GitHub Spec Kit in **Assess** (April 2026), citing "instruction bloat" and "context rot" ([Thoughtworks Radar – GitHub Spec Kit](https://www.thoughtworks.com/en-de/radar/languages-and-frameworks/github-spec-kit) [S]).
  - An arXiv paper on SDD exists ([arXiv 2602.00180, Feb 2026](https://arxiv.org/html/2602.00180) [S]); its content was not read.

### Inferences
- **Two kinds of checking:**
  - Checking the **spec itself**: Tessl link validation, Spec Kit consistency analysis and checklists, Kiro Requirements Analysis. Apart from link and file-existence checks, these are LLM-performed and non-deterministic.
  - Checking the **implementation against the spec**: Kiro PBT, and Tessl/OpenSpec via linked tests. Here conformance lives in generated test *code*, not in the spec language, so the formal content is the PBT property code and the Markdown is only the anchor.
- **The structured-NL conventions converge on EARS/SHALL + WHEN/THEN.** That suggests a deterministic parser could check these files (for example, every requirement matches an EARS pattern and every requirement has a linked test or property). None of the tools document such a parser as standard. This is an opportunity, and it matches FRETish's design, which is EARS-like structured English with a formal compiler.
- **Generality:** the AI-era formats put no limit on the target (◎ C1), but they gain that generality by giving up formal semantics. That is the opposite trade-off to SysML v2/KerML.

### Gaps
- Which property-based testing libraries Kiro uses (for example Hypothesis or fast-check), and how it maps EARS patterns to properties, is undocumented in the sources reachable here (kiro.dev was blocked).
- No empirical study (accuracy, defect detection, cost) comparing Kiro, Spec Kit, Tessl, OpenSpec and BMAD was found, apart from practitioner commentary and Radar notes. No peer-reviewed numbers were found on how often EARS acceptance criteria can be turned into PBT properties.
- Tessl's current product status (public vs private beta) as of December 2026 was not confirmed. One secondary source said "private beta" at some point in 2025.
- Japanese enterprise adoption of Kiro, Spec Kit or OpenSpec was not researched (search budget exhausted).
- **Consolidated list of evidence gaps:**
  1. Japanese industrial cases for every candidate.
  2. Primary-source verification of all arXiv-derived numbers (arxiv.org was blocked, so all are [S]).
  3. Corpus-share data for LLM training presence.
  4. LLM studies for AADL, SCXML, TTCN-3, Robot Framework, AsyncAPI, TypeSpec, Smithy, CUE and ACE.
  5. SysML v2 executable semantics and implementation-testing workflow.
  6. Current versions and maintenance dates for several tools (FRET, Ogma, CUE, TITAN, AGREE).
  7. Standard version facts listed under Key Question 1's Gaps that were not verified in this session.
  8. Exact OCL, nl2spec and NL2LTL accuracy figures.
  9. Kiro PBT internals.
  10. Independent evaluations of the AI-era SDD tools.
