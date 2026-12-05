# 日本における形式・準形式仕様記述言語の産業・公共分野での利用事例 (C6「産業実績（日本含む）」評価用ノート)

Conventions used throughout these notes:
- [V] = read in the primary source during this research session (PDF text extracted, page read, or abstract read; "[V-listing]" = bibliographic record only, read in CiNii / IPSJ repository).
- [S] = search snippet or second-hand mention only (not read in the primary source).
- Year tags: (HIST) = case older than 2015 (historical as of 2026-12-05); (2015-19) = mid-period; (CURRENT) = 2020-2026.
- Source type tags: {PRIMARY} = paper / organisation's own report / government or IPA/JAXA/JST document / vendor press release naming the customer; {BLOG} = company tech blog or personal blog/slides; {SECONDARY} = a survey or guidance citing someone else's case.
- Access note: WebFetch could not resolve ipa.go.jp and several .ac.jp hosts in this environment, so PDFs were fetched with curl through the proxy and read with pdftotext. jmaab.mathworks.jp (HTTP 502) and hitachihyoron.com (returned JavaScript instead of PDF) could not be read; related items stay [S].

## Q1. Which languages have documented use in Japanese industry, and in which domains?

### Takeaway
Japanese industrial use of formal specification is documented mainly for VDM++ (FeliCa IC-chip firmware, securities back office), SPIN/Promela model checking (automotive ECU / OSEK OS, Fujitsu and Toshiba state-transition designs, Hitachi in-vehicle software, JAXA), B/Event-B (railway signalling research at RTRI, NEC server management, TSE trial, security middleware), SPARK (Toyota ITC, DENSO, JTEKT power steering), and NuSMV/UPPAAL/SCADE in a handful of embedded and space cases. TLA+ has a small but growing set of company blog cases (Square Enix, Toreta, NTT DATA, Cybozu, Finatext). Semi-formal notations (SysML, Simulink/JMAAB, OpenAPI) are widespread. Most other listed languages (Z, Alloy, ASM, Quint, P, mCRL2, Dafny, Frama-C, JML, Why3, Verus, Eiffel, Lean, ACL2, PVS, TTCN-3) have no Japanese industrial case found; several have academic-only activity.

### Cited Findings

#### A. Model-based languages

**VDM++ / VDM-SL**
- [V] {PRIMARY} (HIST, 2004-2006) FeliCa Networks, Mobile FeliCa IC-chip firmware (C++). External specification written in VDM++ (plus FSP for part of the design, checked with LTSA), validated with VDMTools (syntax/type check, animation). An in-house test-script language drove both the VDM++ spec and the C++ implementation. Spec-related defects were 18.5% of all defects vs. about 40% under conventional methods; tool improvements cut spec-animation regression-test time by more than 10x. — [IPA「厳密な仕様記述における形式手法成功事例調査報告書」2013-01, case HS01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] {PRIMARY} (HIST, 2008-2012) FeliCa Networks second project (HS02): VDM++ with Japanese identifiers ("labelled conditions"); an in-house decision-table tool extracted equivalence classes and boundary values from VDM++ pre/post conditions to produce test cases run against both spec and implementation. — [IPA 2013-01 report, HS02](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] {PRIMARY} (HIST, reported 2013) FeliCa Networks (Kurita, Nakatsugawa): 677-page external specification in VDM++ (about 100k steps incl. comments), 444 defects found while writing the spec, 383-page protocol manual, about 110k steps of C/C++ implementation, average spec productivity about 1,900 lines/person-month, spec unit tests reached 82% line coverage, 182 change requests handled. — [IPA「先進的な設計・検証技術の適用事例報告書 2013年度版」Part II, A-11](https://www.ipa.go.jp/archive/files/000039240.pdf)
- [V] {PRIMARY} (HIST, 2003-2004) SCSK (formerly 日本フィッツ), TradeOne securities back-office package: two subsystems (マル優, options trading) specified in VDM++, validated with VDMTools animation; Gofo framework bridged spec to C++ design. — [IPA 2013-01 report, HS06](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] {PRIMARY} (HIST, 2011-2012) Tokyo Stock Exchange design documents formalised in VDM++ by one of five teams in the IPA trial (300 pages, 254 person-hours, 31 findings of which 21 rated needing a fix). — [IPA「情報系の実稼働システムを対象とした形式手法適用実験報告書」2012-04](https://www.ipa.go.jp/archive/files/000004620.pdf)
- [V] {SECONDARY} (HIST/undated) MRI guidance lists Hitachi Solutions + MRI + NII applying SPIN plus VDM++ to an entry/exit management system (found a possible waiting-list overflow), and CSK's VDM++ back-office system. — [MRI フォーマルメソッド導入ガイダンス H29 (2017), ch.12](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)
- [V] {PRIMARY} (2015-19, page dated about 2018-01) DENSO / AdaCore / University of Nagasaki Freedom-from-Interference research: the University of Nagasaki used VDM to specify guidelines for safety mechanisms (phase 2 ended October 2017). — [AdaCore press release, DENSO](https://www.adacore.com/press/denso-spark-automotive-research)
- [V] {PRIMARY} (2016) ICFEM 2016 paper "Promotion of Formal Approaches in Japanese Software Industry and a Best Practice of FeliCa's Case" summarises about 20 years of promotion activity in Japan, obstacles cited by companies, and FeliCa as the best practice (abstract read). — [Springer LNCS, ICFEM 2016](https://link.springer.com/chapter/10.1007/978-3-319-47846-3_2)
- [V-listing] {PRIMARY, academic} (CURRENT, 2017-2026) Miyazaki University BWDM tool: automatic test-case generation from VDM++ specifications (boundary value analysis, pairwise, domain analysis, multi-class support in 2026). — [CiNii: BWDM 2022 紀要](https://cir.nii.ac.jp/crid/1050578393578984192); [CiNii: BWDM multi-class 2026](https://cir.nii.ac.jp/crid/1390589518735962112)
- [V-listing] {PRIMARY, academic} (CURRENT, 2020) Miyazaki University: generating VDM++ specifications from natural-language specifications by machine learning (Shigyo & Katayama, IEEE GCCE 2020). — CiNii VDM listing (exact record ID not captured; see Gaps)
- [V-listing] {PRIMARY, academic/industry} (CURRENT, 2023-2024) Tomohiro Oda et al.: "Specification Slicing for VDM-SL" (CoRR 2024) and VDM-SL semantics work (CoRR 2023). — CiNii VDM listing (record IDs not captured; see Gaps)
- [S] (sibling note, not re-verified) The Overture tool project's users list names Komatsu, SCSK, Designers' Den, SRA and NII; the 24th Overture workshop was held 2026-05-18 at NII Tokyo alongside FM 2026. — sibling note in the same directory (no primary URL read in this session)

**Z**
- No Japanese industrial use found in this session. The IPA 2010 overseas survey counts Z at 11.8% of overseas projects, which illustrates that it is a European rather than Japanese practice. — [IPA「形式手法適用調査」2010 summary](https://www.ipa.go.jp/archive/files/000004548.pdf)

**B method / Event-B**
- [V-listing] {PRIMARY} (HIST, 2009-2014; 2015-19 for the 2015 paper) Railway Technical Research Institute (RTRI), Natsuki Terada: B-method modelling and verification of a single-track automatic block device (IEICE tech report 2009; railway symposium 2010); specification-writing methods for signalling devices (IPSJ PRO, 2014-06-10); applying B to numerical computation in Automatic Train Control (IPSJ Journal, 2015-04-15). — [CiNii 2009](https://cir.nii.ac.jp/crid/1520009408858910720); [CiNii 2010](https://cir.nii.ac.jp/crid/1573950399779099136); [CiNii 2014](https://cir.nii.ac.jp/crid/1050845762834626816); [CiNii 2015](https://cir.nii.ac.jp/crid/1050564287859187072)
- [V-listing] {PRIMARY} (HIST, 2008) Takeshi Hori (Hokkaido): B-method introduction for functional-safety embedded software (SSV 2008); 2012 Interface magazine series teaching B on an FM3 microcontroller board. — [CiNii SSV 2008](https://cir.nii.ac.jp/crid/1571980075937907456); [CiNii Interface 2012 part 1](https://cir.nii.ac.jp/crid/1523388080212769664)
- [V-listing] {PRIMARY} (HIST, 2007/2012) Hitachi (來間啓伸) with NII (石川冬樹): B-method tool introduction (Computer Software 2007) and an introduction to formal-spec development centred on B (2012). — [CiNii 2012](https://cir.nii.ac.jp/crid/1390001204738110848); [CiNii 2007](https://cir.nii.ac.jp/crid/1390282679715184512)
- [V] {PRIMARY} (HIST, 2011-2012) TSE trial: three Event-B teams (B1 110 pages/107.5 h/6 findings all needing fix; B2 106 pages/64.5 h/3 findings; B3 49 pages/90 h/1 finding). Follow-up experiment: a 28-page access-right hierarchy became 257 lines of Event-B; all 182 proof obligations proved in 45 person-hours. — [IPA 2012-04 report](https://www.ipa.go.jp/archive/files/000004620.pdf); [detailed volume](https://www.ipa.go.jp/archive/files/000004621.pdf)
- [V] {PRIMARY} (HIST, 2013) Ark Systems Solutions: Event-B/Rodin/ProB for security verification of wireless-communication middleware (home-gateway access control, Common Criteria context). — [IPA 2013年度版 Part III, B-7](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] {PRIMARY} (HIST, 2014) NEC (山崎・向山・橋本): Event-B/Rodin applied at the specification phase of ESMPRO/ServerManager, hiding set notation behind state-transition models; automatic proof rate reached 100% with Alt-Ergo vs about 21% with the Atelier B provers alone. — [IPSJ 76th National Convention 1B-4, 2014](https://ipsj.ixsq.nii.ac.jp/record/104367/files/IPSJ-Z76-1B-4.pdf)
- [V] {PRIMARY} (CURRENT, 2023) JAXA (Tsutomu Kobayashi) with NII (Bondu, Ishikawa): Event-B refinement of the safety architecture of a responsibility-aware autonomous vehicle (GA-RSS + Simplex), FM 2023. — [arXiv 2401.04875](https://arxiv.org/abs/2401.04875)
- [V-listing] {PRIMARY, academic} (2015-19) Kobayashi, Ishikawa, Honiden: refactoring of Event-B refinement structures (Formal Aspects of Computing 2019). — CiNii Event-B listing (record ID not captured)

**Alloy**
- No Japanese industrial case found. Only books/translations (around 2011) and academic mentions were seen in search; no primary industrial report. (See Gaps.)

**ASM (Abstract State Machines)**
- No Japanese case found.

**CafeOBJ**
- [V-listing] {PRIMARY, academic} (CURRENT, 2020-2026) JAIST (Futatsugi, Ogata) proof-score work, and Toyama Prefectural University (Masaki Nakamura) OTS/CafeOBJ verification of autonomous-vehicle group-control algorithms with real-time constraints (2021) and translation of timed OTS/CafeOBJ to UPPAAL (2020). — [CiNii: OTS/CafeOBJ 自動運転車群制御 2021](https://cir.nii.ac.jp/crid/1520290884910415488); [CiNii: Simulation-based invariant verification, IEEE Access 2021](https://cir.nii.ac.jp/crid/1871709542572747136); [CiNii: timed OTS/CafeOBJ to UPPAAL 2020](https://cir.nii.ac.jp/crid/1391694356242413440)
- No industrial CafeOBJ case found (a JAIST master's thesis on blocking systems was seen only as a snippet). [S]

#### B. Behavioural / temporal languages

**TLA+ / PlusCal**
- [V] {PRIMARY, company conference slides} (2015-19, 2018) Square Enix, FINAL FANTASY XV POCKET EDITION: TLA+ used to check core server logic implemented on DynamoDB without transactions (including cheat-style access patterns); the server implementation was then tested for the properties checked in TLA+. — [AWS Summit Tokyo 2018 customer session slides](https://d1.awsstatic.com/events/jp/2018/summit/tokyo/customer/37.pdf)
- [V] {BLOG} (CURRENT, 2021-12-04) Toreta: TLA+ adopted for distributed-system design after retry/timeout incidents. — [note.com/hden](https://note.com/hden/n/nf7098496da0f)
- [V] {BLOG} (CURRENT, 2025-07-16) NTT DATA, Innovation technology department: TLA+/PlusCal for design review of a message-queue + DB offset-commit design (Proof Summit 2025 report). — [Zenn, nttdata_tech](https://zenn.dev/nttdata_tech/articles/8d1a28e41b1177)
- [V] {BLOG} (CURRENT, 2025-10-01) Cybozu cloud platform division: TLA+ refinement proof that an immutable object-storage abstraction is implemented on top of mutable object storage. — [Cybozu Inside Out](https://blog.cybozu.io/entry/2025/10/01/080000)
- [V] {BLOG} (CURRENT, 2026, publishedAt 2026-06-24 per page metadata) Finatext Enabling Team "Automated Reasoning" series (Gobra first, then TLA+). — [Zenn, finatext](https://zenn.dev/finatext/articles/52a31182887493)
- [V] {BLOG/slides} (CURRENT, 2020-02-13) Developers Summit 2020 slides on formal methods list the FFXV PE TLA+ case. — [Speaker Deck ytaka23](https://speakerdeck.com/ytaka23/developers-summit-2020)
- [V-listing] {PRIMARY, academic} (CURRENT, 2023) TLA+ verification of a low-rate DoS attack (産業応用工学会). — [CiNii](https://cir.nii.ac.jp/crid/1390579134186079872)
- [S] {BLOG} (CURRENT, 2025-04-18) TLA+ combined with "vibe coding" (personal blog lead only). — [Zenn miketako3](https://zenn.dev/miketako3/articles/4829f0e171de4b)

**Quint**
- [S] {BLOG} (CURRENT, 2026-09-24) A Zenn article on Quint ("TAKT"); no company case. — [Zenn nrs](https://zenn.dev/nrs/articles/10a331bae98bc4)

**P language**
- No Japanese case found.

**Promela / SPIN**
- [V] {PRIMARY} (HIST, 2013) Toshiba Software Technology Center: state-transition tables translated to Promela and checked with SPIN; average test-phase cost reduced by about 30% per project. — [IPA 2013年度版 Part III, B-10](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] {PRIMARY} (HIST, 2013) JAXA software IV&V: SpecTRM-RL completeness/determinism analysis plus SPIN model checking plus checklist review. — [IPA 2013年度版 Part III, B-1](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] {PRIMARY} (2015-19, 2015) Fujitsu: SPIN applied to communication-control state-transition tables (tens of thousands of state x event pairs); about +10% bugs found in basic design, about 10-20% fewer in integration test, about 50% fewer after release; two people spent about two months building support tools. — [IPA 2015年度版 15-B-2](https://www.ipa.go.jp/archive/files/000049400.pdf)
- [V] {PRIMARY} (2015-19, 2015) JAIST (Toshiaki Aoki) with Denso, Renesas and Waseda: verification of the OSEK/VDX OS "RELOS" using a Promela design model (about 2,800 lines); 786 environments generated in 81.4 s; 742,748 test cases generated from the model with expected values from the design model as oracle; executed on a simulator over about three months (estimated 4,535 hours). Collaboration with Denso since 2006, Renesas since 2009. — [IPA 2015年度版 15-B-13](https://www.ipa.go.jp/archive/files/000049411.pdf)
- [V] {PRIMARY} (CURRENT, 2020) Hitachi Automotive Systems (Matsubara) and Osaka University (Tsuchiya): SPIN with in-house boundary-adjustable program slicing and semi-automatic conversion of C to Promela; used in practice for several years including on software above 400 KLOC. — [IEICE Trans. Inf. & Syst. E103-D(8), 2020-08](https://www.jstage.jst.go.jp/article/transinf/E103.D/8/E103.D_2019FOP0002/_article/-char/en)
- [S] {PRIMARY, not readable here} (HIST, 2014) Hitachi Review article on model checking integrated into vehicle-software development products. — [Hitachi Review 2014](https://www.hitachihyoron.com/rev/pdf/2014/r2014_02_112.pdf)
- [V] {SECONDARY} (undated, cited in 2017 guidance) Hitachi Solutions: SPIN on Blu-ray disc control middleware (200 kLOC C, about 20% abstracted), deadlocks found. — [MRI guidance H29 ch.12](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)
- [V] {PRIMARY} (HIST, 2011-2012) TSE trial SPIN team: 109 pages, 44.5 person-hours, 14/20 findings (8/12 needing fix). — [IPA 2012-04 report](https://www.ipa.go.jp/archive/files/000004620.pdf)
- [V] {PRIMARY} (CURRENT, invited talk 2026-05) Toshiaki Aoki (JAIST), FM 2026/ABZ invited talk: joint research with more than 10 automotive companies; OSEK/AUTOSAR OS verification for more than 10 years covering two commercial OSes; ISO 26262 support for a commercial electric power steering system; verification of MCAL modules; Simulink MBD coverage support released as the commercial tool PROMPT; JST CREST project on Autoware. — [FM 2026 ABZ invited talk page](https://conf.researchr.org/details/fm-2026/fm-2026-abz-2026/21/Practical-Applications-of-Formal-Methods-to-Automotive-Systems-From-In-Vehicle-Syste)

**SMV / NuSMV**
- [V] {PRIMARY} (HIST, 2012-2013) Formaltech for IPA: NuSMV applied to a distribution-automation system (high-voltage line switch) with cost evaluation of third-party verification for IEC 61508 SIL3 (formal specification) and SIL4 (formal verification), using the model-checking application process promoted by Formaltech and AIST; Formaltech reports more than 40 real-product applications. — [IPA「独立検証機関による形式手法を用いた第三者検証のコスト評価」2013-02](https://www.ipa.go.jp/archive/files/000026857.pdf)
- [V-listing] {PRIMARY} (2015-19 / CURRENT, 2019-2020) JAXA: model checking of a space-use FPGA external interface circuit (2019 workshop) and model checking + GSN to verify out-of-specification robustness of spacecraft-onboard FPGA designs (SES 2020). The tool is not named in the abstract. — [CiNii 2019](https://cir.nii.ac.jp/crid/1050855522065775872); [IPSJ SES 2020](https://ipsj.ixsq.nii.ac.jp/records/206733)

**UPPAAL**
- [V] {SECONDARY} (HIST, 2003) JAXA (formerly NASDA): UPPAAL for attitude-control software of the SELENE and WINDS satellites (source: Ishihama et al. 2003, as cited by MRI). — [MRI guidance H29 ch.12](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)
- [V-listing] {PRIMARY, academic} (CURRENT, 2019-2024) Toyama Prefectural University (Nakamura et al.): UPPAAL / UPPAAL SMC verification of autonomous-vehicle intersection control; Sakata, Fujita, Sawada et al.: UPPAAL model verification of fallback control under cyberattacks (Advanced Robotics 2022); Yoshiura: TTCAN protocol (2018). Affiliations other than Nakamura's not verified. — [CiNii 2024](https://cir.nii.ac.jp/crid/1870027543707024640); [CiNii 2022](https://cir.nii.ac.jp/crid/1360018295855408128); [CiNii 2018](https://cir.nii.ac.jp/crid/1010282256882790656)

**CSP / FDR**
- [V] {PRIMARY} (2015-19, 2015) SES 2015 (高瀬ほか): CSP model checking of a 3D measurement system for fish fillets developed in industry-government joint research (multithreading and shared memory). Affiliations not verified. — [IPSJ SES 2015](https://ipsj.ixsq.nii.ac.jp/records/144918)
- The IPA 2013-01 report's FeliCa case used FSP/LTSA (a CSP-like process algebra), not CSP/FDR. — [IPA 2013-01 report, HS01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)

**mCRL2**
- No Japanese case found.

**Maude**
- [V-listing] {PRIMARY, academic} (CURRENT, 2022-2024) JAIST (Canh Minh Do, Kazuhiro Ogata): symbolic model checking of quantum circuits in Maude (PeerJ CS 2024), Parallel Maude-NPA (2022). No industrial case. — [CiNii 2024](https://cir.nii.ac.jp/crid/1360306904421514752)

**SCADE (not in the list but relevant to the C6 comparison)**
- [V] {SECONDARY} (HIST, 2009-2010) Fuji Heavy Industries (Subaru): SCADE for the application layer of a motor-control ECU (source: Kurihara 2009/2010, cited by MRI). — [MRI guidance H29 ch.12](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)

#### C. Verification-aware / contract languages

**SPARK / Ada**
- [V] {PRIMARY, vendor press release} (HIST, 2013-04-23) Toyota ITC Japan selected SPARK Pro for a research project to prove one vehicle component free of run-time errors. — [AdaCore press release](https://www.adacore.com/press/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliabilit)
- [V] {PRIMARY, vendor press release} (2015-19, about 2018-01) DENSO: Freedom-from-Interference research with AdaCore and the University of Nagasaki using SPARK. — [AdaCore press release](https://www.adacore.com/press/denso-spark-automotive-research)
- [V] {PRIMARY, vendor press release} (CURRENT, about 2020-06, date inferred from page metadata) JTEKT: SPARK Pro and CCG (C code generator) for ASIL-D electric power steering software. — [AdaCore press release](https://www.adacore.com/press/jtekt-spark-pro-automotive)

**Frama-C / ACSL**
- No Japanese industrial case found.

**JML**
- [V-listing] {PRIMARY} (HIST, 2012) Toshiba (Sakai, Maruchi, Imai): "Model-Checking C Programs against JML-like Specification Language", APSEC 2012. — [CiNii](https://cir.nii.ac.jp/crid/1870865117505126528)
- Academic OCL-to-JML work (Okano) was seen only as snippets. [S]

**Dafny**
- [V-listing] {PRIMARY, academic} (CURRENT, year not shown in record) Minamide group (affiliation not verified this session): implementation and verification of a memoised regex-matching algorithm in Dafny. No industrial case. — [CiNii](https://cir.nii.ac.jp/crid/2120027652852771200)

**Why3, Verus, Eiffel**
- No Japanese case found for any of these.

#### D. Proof assistants

**Coq / Rocq**
- [S] {PRIMARY per sibling note, not re-read} (HIST, FY2010-2012) AIST and Lepidum: Coq-verified TLS implementation (about 15,000 lines), NICT-commissioned research. — [NICT commissioned research summary H24](https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf)

**Isabelle/HOL**
- [V-listing] {PRIMARY, academic} (CURRENT, 2023-2025) Minamide, Hirata, Sato: probabilistic programs, Lévy-Prokhorov metric and differential privacy formalised in Isabelle/HOL. No industrial case. — [CiNii CPP 2025](https://cir.nii.ac.jp/crid/1360869855591609216); [CiNii ITP 2023](https://cir.nii.ac.jp/crid/1870025020899159808)

**Agda**
- [V-listing] {PRIMARY, academic} (CURRENT, 2020-2024) Shinji Kono (affiliation not verified this session): Zorn's lemma, automata, Galois theory, Gears Agda red-black tree verification (Programming Symposium). No industrial case. — [CiNii 2023](https://cir.nii.ac.jp/crid/1050299086500989184); [CiNii 2024](https://cir.nii.ac.jp/crid/1050299086500987264)

**Lean, ACL2, PVS**
- No Japanese industrial case found. Lean 4 activity seen was education/community only. [S]

#### E. Semi-formal / standards

**SysML (v1 and v2)**
- [V] {PRIMARY} (2015-19, 2015) Nissan with Keio University: SysML MBSE for a power back door. — [IPA 2015年度版 15-A-14](https://www.ipa.go.jp/archive/files/000049371.pdf)
- [V] {PRIMARY} (2015-19, 2015) JAXA (Taguchi): model-based reliability evaluation of a rocket engine using SysML. — [IPA 2015年度版 15-A-18](https://www.ipa.go.jp/archive/files/000049396.pdf)
- [V] {PRIMARY} (CURRENT, 2026-09) IPA システムズエンジニアリング動向調査報告書 2026: modelling practice is moving to SysML v2; cites Arima et al. (INCOSE IS 2026 Yokohama) on LLM+ontology generation of SysML requirement diagrams from Japanese documents; a tailored SE competency framework was trialled at Toyota, Nissan, Yamaha, Astemo and Fujitsu (28 people; 66% satisfied, 83% applicable). — [IPA SE report 2026](https://www.ipa.go.jp/digital/software-survey/systems_engineering/rqr7mi000000kvjb-att/systems_engineering_report2026.pdf)

**UML / OCL**
- [S] (HIST, 2013) Denso in-house MDD product line (OCL mentioned); Toshiba Information Systems in-vehicle ECU (Simulink/SysML, VDM++ mentioned). Only keyword hits were seen, not full reading. — [IPA 2013年度版 Part II (A-12, A-13)](https://www.ipa.go.jp/archive/files/000039240.pdf)

**EARS**
- [V] {PRIMARY} (2015-19, 2017-07-12) JASA safety WG (Rentacoach): intent-description language SSQL using EARS-pattern syntax, presented at ET West 2017. — [JASA ETWest2017 slides](https://www.jasa.or.jp/wp-content/uploads/2020/02/ETWest2017_JASA4.pdf)
- [S] Kiro's spec mode writes requirements.md in EARS format (relevant to Japanese Kiro users below). No URL retained; see Gaps.

**Gherkin / BDD**
- Only blog-level leads (Classmethod Playwright x Cucumber; a FIT2015 paper on acceptance-test automation across 4 projects). No verified industrial primary case. [S] (URLs not retained; see Gaps)

**Simulink / Stateflow (JMAAB)**
- [S] (2015-19, 2018-03-30) JMAAB Control Algorithm Modeling Guidelines v5.1 (Japanese automotive MBD style guidelines). — [MathWorks-hosted JMAAB v5.1 PDF](https://la.mathworks.com/content/dam/mathworks/mathworks-dot-com/solutions/automotive/standards/docs/jmaab-v5-1-guidelines.pdf)
- [V] {PRIMARY} (2015-19, 2015) Alps Electric: Simulink MBD plus Polyspace on automotive embedded software. — [IPA 2015年度版 15-B-14](https://www.ipa.go.jp/archive/files/000049412.pdf)
- [V] {PRIMARY} (HIST, 2013) Toyota / Fujitsu Ten: next-generation SILS on Simulink (about 15% slower than the old SILS); MBD, not formal verification. — [IPA 2013年度版 Part III, B-11](https://www.ipa.go.jp/archive/files/000039241.pdf)

**Modelica**
- [S] (HIST, 2012/2014) Toyota (Hirano et al.) Modelica Conference papers on vehicle modelling. — [Modelica 2012 proceedings PDF](https://2012.international.conference.modelica.org/proceedings/html/pdf/ecp12076579_Hirano.pdf)

**TTCN-3**
- No Japan-specific case found. The only TTCN-3 case in the IPA 2016 casebook is a MetaCase (Finland) DSM case, not Japanese. [V] (casebook read locally; page URL not retained)

**OpenAPI**
- [V] {PRIMARY, government} (CURRENT, 2024-09-30) Digital Agency「APIテクニカルガイドブック」(DS-464-2): recommends documenting APIs with the OpenAPI Specification and publishing Swagger UI on API portals; includes a section on development with OAS. — [Digital Agency PDF](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf)
- [V] {PRIMARY, government} (CURRENT, 2025-03-26) IPA「API標準設計ガイド・基礎編」: OAS overview; states adoption is progressing in Japanese organisations. — [IPA PDF](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf)

#### F. Per-language coverage summary (Japan)

| Language | Japanese evidence level | Best Japanese evidence (year) | Period |
|---|---|---|---|
| VDM++/VDM-SL | Industrial, primary, multiple | FeliCa (2004-2012), TradeOne (2003-04), TSE trial (2012); BWDM academic (2017-2026) | mostly HIST |
| Z | None found | - | - |
| B / Event-B | Industrial R&D + public research, primary | RTRI (2009-2015), NEC (2014), Ark (2013), TSE (2012), JAXA/NII (2023) | mostly HIST, one CURRENT |
| Alloy | None found (books only) | - | - |
| ASM | None found | - | - |
| CafeOBJ | Academic only | JAIST, Toyama Pref. Univ. (2020-2026) | CURRENT academic |
| TLA+ / PlusCal | Industrial, mostly blogs + one conference deck | Square Enix (2018), Toreta (2021), NTT DATA (2025), Cybozu (2025), Finatext (2026) | CURRENT |
| Quint | Blog only | Zenn (2026) | CURRENT |
| P | None found | - | - |
| Promela/SPIN | Industrial, primary, strongest | Toshiba (2013), Fujitsu (2015), JAIST+Denso/Renesas (2015), Hitachi Astemo (2020), JAXA (2013) | spans HIST to CURRENT |
| SMV/NuSMV | Industrial (third-party verification), primary | Formaltech/IPA (2013); JAXA FPGA model checking (2019-20, tool unnamed) | HIST, CURRENT unclear |
| UPPAAL | Space (secondary) + academic | JAXA SELENE/WINDS (2003); Toyama (2019-24) | HIST industrial |
| CSP/FDR | One joint-research case | SES 2015 fish-fillet measurement | 2015 |
| mCRL2 | None found | - | - |
| Maude | Academic only | JAIST (2022-24) | CURRENT academic |
| Dafny | Academic only | Minamide group | academic |
| SPARK/Ada | Industrial, vendor press releases | Toyota ITC (2013), DENSO (2017-18), JTEKT (2020) | HIST to CURRENT |
| Frama-C/ACSL | None found | - | - |
| JML | Industrial R&D (one) | Toshiba APSEC 2012 | HIST |
| Why3, Verus, Eiffel | None found | - | - |
| Coq/Rocq | Public research (one) | AIST/Lepidum TLS (2010-2012) [S] | HIST |
| Isabelle | Academic only | Minamide/Hirata (2023-25) | academic |
| Lean | Education/community only [S] | - | - |
| Agda | Academic only | Kono (2020-24) | academic |
| ACL2, PVS | None found | - | - |
| SysML | Industrial + government guidance | Nissan, JAXA (2015); IPA SE report (2026) | CURRENT |
| UML/OCL | Industrial (keyword-level only) | Denso (2013) [S] | HIST |
| EARS | Industry association + via Kiro | JASA SSQL (2017) | 2015-19 / CURRENT |
| Gherkin/BDD | Blogs only [S] | - | - |
| Simulink/Stateflow | Industrial, widespread | JMAAB (2018) [S], Alps (2015), Toyota SILS (2013) | all periods |
| Modelica | Industrial [S] | Toyota (2012, 2014) | HIST |
| TTCN-3 | None Japan-specific | - | - |
| OpenAPI | Government guidance, primary | Digital Agency (2024), IPA (2025) | CURRENT |

Sources for each row are the cited findings above.

### Inferences
- For a C6 "Japan" sub-score, the strongest Japanese industrial evidence (primary sources, named companies, quantitative results) exists for VDM++ (FeliCa) and SPIN/Promela (Toshiba, Fujitsu, Denso/Renesas, Hitachi Astemo). B/Event-B, SPARK and NuSMV form a second tier with named organisations but fewer or older outcome numbers. TLA+ has the most current activity among formal languages but almost all evidence is from company blogs, not peer-reviewed or official reports.
- Domain pattern: automotive embedded (SPIN, SPARK, Simulink, SCADE), IC-card/finance (VDM++), railway signalling (B method), space (SPIN, UPPAAL, SpecTRM, Event-B), securities/stock exchange (VDM++/Event-B/SPIN trial), and cloud/web back ends (TLA+) in the 2018-2026 period.
- Many listed languages (Z, Alloy, ASM, P, mCRL2, Frama-C, Why3, Verus, Eiffel, ACL2, PVS, TTCN-3) have no documented Japanese industrial use; for these, C6 should rely on overseas track record only.
- The JR East case in the IPA 2013 casebook (A-1「アシュアランス技術を用いた鉄道信号の革新」) is about autonomous-decentralised assurance technology, not a formal specification language, and should not be counted as formal-method evidence (read in [IPA 2013年度版 Part II](https://www.ipa.go.jp/archive/files/000039240.pdf)).

### Gaps
- Alloy: no Japanese industrial primary source found; only books/translations (around 2011) seen in searches.
- Z: a 1995 academic Z tool (GILO/Z, Nakajima) was mentioned in a snippet but no URL was captured; no industrial use found.
- Miyazaki University's 2020 natural-language-to-VDM++ ML paper: the CiNii record was seen in a listing but the exact crid was not isolated; no link is given. Treat the existence of the paper as [V-listing].
- Oda (SRA/ViennaTalk) VDM-SL works and the Overture users list (Komatsu, SCSK, Designers' Den, SRA, NII) come from a sibling note / listing; affiliation and industrial use were not re-verified.
- Hitachi Review 2014 (model checking in vehicle software) could not be fetched (returned JavaScript); it stays [S].
- JMAAB site (jmaab.mathworks.jp) returned 502; JMAAB guideline adoption figures were not obtained.
- Kiro's use of EARS, Gherkin/BDD Japanese cases, Spec Kit Japanese articles: snippet-level only, URLs not retained.
- No Japanese P, Quint (beyond a blog), mCRL2, ASM, Frama-C, Why3, Verus, Eiffel, ACL2, PVS or TTCN-3 industrial case found despite searching CiNii, IPSJ and the web.
- An RTRI 2019 relay-interlocking automatic-verification paper (関根) was seen in a snippet but not found in CiNii by title; not cited.

## Q2. Which Japanese cases are current (2020-2026) and which are historical (before 2015)?

### Takeaway
The quantitatively documented Japanese formal-method cases (FeliCa VDM++, TradeOne, the TSE trial, IPA 2013 casebook, Formaltech NuSMV, NEC Event-B, Toyota ITC SPARK, RTRI B method) are almost all historical (before 2015). Current (2020-2026) evidence is thinner and of a different kind: Hitachi Astemo SPIN (2020), JTEKT SPARK (2020), JAXA FPGA model checking and Event-B (2020-2023), NII/JST automated-driving formalisation (2022-2024), JAIST automotive work (2026 talk), TLA+ company blogs (2021-2026), generative-AI-assisted specification research (2024-2026), and government OpenAPI/SysML guidance (2024-2026).

### Cited Findings

**Current (2020-2026)**
- (2020-08) Hitachi Automotive Systems / Osaka Univ.: SPIN with program slicing; used for several years, above 400 KLOC. [V] — [IEICE E103-D(8)](https://www.jstage.jst.go.jp/article/transinf/E103.D/8/E103.D_2019FOP0002/_article/-char/en)
- (about 2020-06) JTEKT: SPARK Pro + CCG for ASIL-D EPS. [V] — [AdaCore](https://www.adacore.com/press/jtekt-spark-pro-automotive)
- (2020-09) JAXA: model checking + GSN for spacecraft FPGA robustness. [V] — [IPSJ SES 2020](https://ipsj.ixsq.nii.ac.jp/records/206733)
- (2021-12) Toreta TLA+. [V, BLOG] — [note.com](https://note.com/hden/n/nf7098496da0f)
- (2022-07-07) NII/JST ERATO MMSD (Hasuo): GA-RSS program logic for safety proofs of automated driving. [V] — [JST press release 2022-07-07](https://www.jst.go.jp/pr/announce/20220707-3/index.html)
- (2023) JAXA/NII Event-B autonomous-vehicle safety architecture (FM 2023). [V] — [arXiv 2401.04875](https://arxiv.org/abs/2401.04875)
- (2024-04-10) NII/JST: ISO 34502 critical scenarios formalised in Signal Temporal Logic (STL), with Mitsubishi Electric's Information Technology R&D Center collaborating. [V] — [JST press release 2024-04-10](https://www.jst.go.jp/pr/announce/20240410/index.html)
- (2024-09-30) Digital Agency API Technical Guidebook recommends OpenAPI. [V] — [Digital Agency](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf)
- (2025-03-26) IPA API standard design guide (OAS). [V] — [IPA](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf)
- (2025-07) NTT DATA TLA+/PlusCal design review. [V, BLOG] — [Zenn](https://zenn.dev/nttdata_tech/articles/8d1a28e41b1177)
- (2025-10) Cybozu TLA+ refinement. [V, BLOG] — [Cybozu blog](https://blog.cybozu.io/entry/2025/10/01/080000)
- (2026) Finatext TLA+/Gobra series. [V, BLOG] — [Zenn](https://zenn.dev/finatext/articles/52a31182887493)
- (2026-05) Aoki (JAIST) FM 2026 invited talk: more than 10 automotive companies, two commercial OSes verified, EPS ISO 26262 support, MCAL, PROMPT tool, Autoware CREST. [V] — [FM 2026](https://conf.researchr.org/details/fm-2026/fm-2026-abz-2026/21/Practical-Applications-of-Formal-Methods-to-Automotive-Systems-From-In-Vehicle-Syste)
- (2026-05) FM 2026 was held in Tokyo; its Industry Day programme had no talks from Japanese companies, though Naoto Sato (Hitachi) was a co-chair. [V] — [FM 2026 Industry Day](https://conf.researchr.org/track/fm-2026/fm-2026-industry-day)
- (2026-09) IPA SE report: move to SysML v2. [V] — [IPA SE report 2026](https://www.ipa.go.jp/digital/software-survey/systems_engineering/rqr7mi000000kvjb-att/systems_engineering_report2026.pdf)
- (2024-2026) LLM + formal specification papers by Hitachi, NTT, Waseda and others (detailed in Q5). [V]

**Mid period (2015-2019), neither current nor historical**
- (2015) Fujitsu SPIN; JAIST/Denso/Renesas OSEK test generation; Nissan SysML; JAXA SysML; Alps Simulink+Polyspace. [V] — [IPA 15-B-2](https://www.ipa.go.jp/archive/files/000049400.pdf); [IPA 15-B-13](https://www.ipa.go.jp/archive/files/000049411.pdf); [IPA 15-A-14](https://www.ipa.go.jp/archive/files/000049371.pdf); [IPA 15-A-18](https://www.ipa.go.jp/archive/files/000049396.pdf); [IPA 15-B-14](https://www.ipa.go.jp/archive/files/000049412.pdf)
- (2015-04) RTRI B method for ATC numerical computation. [V-listing] — [CiNii](https://cir.nii.ac.jp/crid/1050564287859187072)
- (2015) CSP fish-fillet measurement system. [V] — [IPSJ](https://ipsj.ixsq.nii.ac.jp/records/144918)
- (2016) ICFEM paper on promotion in Japan / FeliCa. [V] — [Springer](https://link.springer.com/chapter/10.1007/978-3-319-47846-3_2)
- (2017) MRI formal-method introduction guidance; JASA EARS-based SSQL. [V] — [MRI](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf); [JASA](https://www.jasa.or.jp/wp-content/uploads/2020/02/ETWest2017_JASA4.pdf)
- (2017-2018) DENSO SPARK + Nagasaki VDM. [V] — [AdaCore](https://www.adacore.com/press/denso-spark-automotive-research)
- (2018) Square Enix TLA+ (FFXV PE). [V] — [AWS Summit Tokyo 2018](https://d1.awsstatic.com/events/jp/2018/summit/tokyo/customer/37.pdf)
- (2018) SES formal-methods session call notes that industrial spread is progressing but is often limited to elementary techniques. [V] — [IPSJ SES 2018](https://ipsj.ixsq.nii.ac.jp/records/191097)

**Historical (before 2015), flagged HIST**
- (2003, HIST) JAXA/NASDA UPPAAL on SELENE/WINDS attitude control. [V, SECONDARY] — [MRI](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)
- (2003-2004, HIST) SCSK TradeOne VDM++. (2004-2006 and 2008-2012, HIST) FeliCa VDM++. [V] — [IPA 2013-01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- (2005, HIST) IEICE paper on modelling railway interlocking for formal verification (川村・藤井・土田). [V-listing] — [CiNii](https://cir.nii.ac.jp/crid/1520290882339375488)
- (2009-2014, HIST) RTRI B method on block devices and signalling. [V-listing] — [CiNii 2009](https://cir.nii.ac.jp/crid/1520009408858910720)
- (2009-2010, HIST) Subaru SCADE. [V, SECONDARY] — [MRI](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)
- (2010-2012, HIST) AIST/Lepidum Coq TLS. [S] — [NICT](https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf)
- (2011-2012, HIST) TSE formal-method trial (Event-B x3, SPIN, VDM++). [V] — [IPA 2012-04](https://www.ipa.go.jp/archive/files/000004620.pdf)
- (2012, HIST) Toshiba JML-like C model checking. [V-listing] — [CiNii](https://cir.nii.ac.jp/crid/1870865117505126528)
- (2012-2013, HIST) Formaltech NuSMV third-party verification. [V] — [IPA 2013-02](https://www.ipa.go.jp/archive/files/000026857.pdf)
- (2013, HIST) IPA casebook: JAXA SpecTRM+SPIN, Ark Event-B, Toshiba SPIN, FeliCa VDM++ oracle. [V] — [IPA 2013 Part III](https://www.ipa.go.jp/archive/files/000039241.pdf)
- (2013, HIST) Toyota ITC SPARK. [V] — [AdaCore](https://www.adacore.com/press/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliabilit)
- (2014, HIST) NEC Event-B (ESMPRO). [V] — [IPSJ Z76](https://ipsj.ixsq.nii.ac.jp/record/104367/files/IPSJ-Z76-1B-4.pdf)

### Inferences
- The peak of documented Japanese industrial formal-specification case reporting was 2010-2015, driven by IPA/SEC projects. After IPA's formal-method pages were archived (they now sit under `/archive/`), current evidence comes from individual companies' blogs, vendor press releases and academic-industry papers rather than from government casebooks.
- For "current" status, only SPIN/Promela (automotive, via Hitachi Astemo and JAIST partners), SPARK (JTEKT), TLA+ (web/cloud companies), Event-B/STL (NII/JAXA automated-driving research) and OpenAPI/SysML (government guidance) show 2020-2026 activity. VDM++'s best Japanese cases are historical; its current Japanese activity is mainly academic (BWDM, Overture workshop, LLM-to-VDM++ trials).

### Gaps
- Whether FeliCa Networks still uses VDM++ today was not confirmed by any 2020-2026 source.
- No 2020-2026 update was found for RTRI's B-method work, NEC's Event-B or Toshiba's SPIN process.
- Hitachi Solutions' SPIN/VDM++ cases (via MRI) have no original year captured.

## Q3. What did IPA/SEC, JAXA, AIST, NII (TOPSE), JASA and Japanese standards publish on formal-method adoption, including survey results?

### Takeaway
IPA/SEC published the main body of Japanese formal-method material in 2010-2016 (an overseas adoption survey, a success-case survey, the TSE application trial, third-party verification cost evaluation, practitioner guides and annual casebooks), but no domestic adoption-rate survey was found. JAXA publishes IV&V and model-checking work; AIST co-developed a model-checking application process and safety-case work; NII runs TOPSE (21st cohort in 2026, more than 850 graduates) and automated-driving formalisation research; JASA published EARS-based requirements work; the Digital Agency and IPA recommend OpenAPI for government APIs.

### Cited Findings

**IPA / SEC**
- [V] (HIST, 2010-07-29) 「形式手法適用調査」: based on 104 overseas projects (Europe-centric), 12 studied in detail. Notation share (read from pie-chart labels; possible minor misreading): B 26.4%, SCADE 20.0%, VDM 11.8%, Z 11.8%, SPARK 9.1%, CSP 5.5%, Promela 3.6%, other 11.8%. Industry share: aerospace 33.3%, railway 26.7%, finance/security 10.0%, nuclear 7.8%, medical 4.4%, public 4.4%, military 3.3%, other 10.0%. Notes TradeOne and the FeliCa chip as Japanese VDM cases. — [IPA summary](https://www.ipa.go.jp/archive/files/000004548.pdf); [IPA report](https://www.ipa.go.jp/archive/files/000004547.pdf)
- [V] (HIST, 2012-04) TSE application trial. Five teams (Event-B x3, SPIN, VDM++).

  | Team | Pages | Person-hours | Findings (needing fix) |
  |---|---|---|---|
  | B1 (Event-B) | 110 | 107.5 | 6 (6) |
  | B2 (Event-B) | 106 | 64.5 | 3 (0) |
  | B3 (Event-B) | 49 | 90 | 1 (0) |
  | S (SPIN) | 109 | 44.5 | 14/20 (8/12) |
  | V (VDM++) | 300 | 254 | 31 (21) |

  In total 55 findings, 22 needing a fix and 13 desirable (64%). On timing: 20 matched issues found before operation, 0 after operation, 10 unknown. Q&A with the system owner ran to 91 items. A later experiment rediscovered issues that had been found only after operation. — [IPA 2012-04 report](https://www.ipa.go.jp/archive/files/000004620.pdf); [detailed volume](https://www.ipa.go.jp/archive/files/000004621.pdf)
- [V] (HIST, 2012-04-20) NTT DATA press release on the same trial: 716 pages of design documents examined; work efficiency was comparable to conventional review; the DSF (Dependable Software Forum)「形式手法活用ガイド」(first published 2011-07-21) gives application procedures and an idiom collection for VDM++, SPIN and Event-B, of which 34 idioms were used. — [NTT DATA press release](https://www.nttdata.com/jp/ja/news/release/2012/042001-01.html)
- [V] (HIST, 2013-01) Success-case survey (by SRA, FY2011): 11 cases (3 domestic: FeliCa x2, TradeOne; 8 overseas: BPS1000, SHOLIS, iFACTS, Dutch military message analysis, CAVA, MULTOS CA, Tokeneer, Dutch flower auction). — [IPA 2013-01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] (HIST, 2013-02) Third-party verification cost evaluation (Formaltech, NuSMV, IEC 61508 SIL3/SIL4). — [IPA 2013-02](https://www.ipa.go.jp/archive/files/000026857.pdf)
- [V] (HIST, 2013-03) IPA「実務家のための形式手法」page: notes IEC 61508 and ISO 26262 recommend formal methods; lists introductory materials. — [IPA archive page](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/keishikisyuho.html)
- [V] (HIST, 2013; 2015-19, 2015) 「先進的な設計・検証技術の適用事例報告書」2013年度版 and 2015年度版: casebooks containing the FeliCa, JAXA, Ark, Toshiba, Fujitsu and JAIST/Denso cases listed in Q1. In the 2016 and 2017 editions read locally, no new Japanese formal-specification-language case was found (Toshiba "SPINEX" in 2017 is an IoT platform, not SPIN; the 2016 TTCN-3 case is MetaCase, Finland). — [2013 Part II](https://www.ipa.go.jp/archive/files/000039240.pdf); [2013 Part III](https://www.ipa.go.jp/archive/files/000039241.pdf); [2015 15-B-13](https://www.ipa.go.jp/archive/files/000049411.pdf)
- [V] (CURRENT, 2026-09) IPA システムズエンジニアリング動向調査報告書 2026: SysML v2 transition; INCOSE IS 2026 Yokohama LLM-to-SysML requirement-diagram result (F1 about 74% on English translation, about 62% on Japanese original); SE competency framework trial at Toyota, Nissan, Yamaha, Astemo and Fujitsu (28 people; 66% satisfied, 83% applicable). — [IPA SE report 2026](https://www.ipa.go.jp/digital/software-survey/systems_engineering/rqr7mi000000kvjb-att/systems_engineering_report2026.pdf)
- [V] (CURRENT, 2025-03-26) IPA API standard design guide (OAS). — [IPA](https://www.ipa.go.jp/digital/data/jod03a000000a82y-att/api_standard_design_guide.pdf)

**JAXA**
- [V] (HIST, 2013) JAXA IV&V: SpecTRM-RL analysis, SPIN model checking, checklist review. — [IPA 2013 Part III, B-1](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] (2015-19, 2015) JAXA SysML model-based reliability evaluation of a rocket engine. — [IPA 15-A-18](https://www.ipa.go.jp/archive/files/000049396.pdf)
- [V] (CURRENT, 2019-2020) JAXA FPGA model checking with GSN. — [IPSJ SES 2020](https://ipsj.ixsq.nii.ac.jp/records/206733); [CiNii 2019](https://cir.nii.ac.jp/crid/1050855522065775872)
- [V] (CURRENT, 2023) JAXA/NII Event-B autonomous-vehicle safety architecture. — [arXiv](https://arxiv.org/abs/2401.04875)
- [V, SECONDARY] (HIST, 2003) NASDA/JAXA UPPAAL on satellites. — [MRI](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)

**AIST**
- [V] (HIST, 2013) AIST and Formaltech promote a 「モデル検査の適用プロセス」(model-checking application process). — [IPA 2013-02](https://www.ipa.go.jp/archive/files/000026857.pdf)
- [V] (HIST, 2013) AIST with JR West: GSN safety case for railway RAMS (assurance, not a specification language). — [IPA 2013 Part III, B-2](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [S] (HIST, FY2010-2012) AIST/Lepidum Coq TLS. — [NICT](https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf)

**NII (TOPSE and research)**
- [V] (CURRENT, 2026) TOPSE is in its 21st cohort; about 60 students per year; more than 850 graduates; lecture areas include requirements, architecture, testing, formal methods, agile and LLMs. — [TOPSE homepage](https://www.topse.jp/ja/)
- [S] Earlier TOPSE formal-method courses included 「形式仕様記述」 and 「設計モデル検証」; Ishikawa's VDM++ textbook (2011). Seen in NII open-house PDFs/snippets only.
- [V] (CURRENT, 2022/2024) NII/JST ERATO MMSD: GA-RSS (2022) and ISO 34502 scenarios formalised in STL with Mitsubishi Electric (2024). — [JST 2022](https://www.jst.go.jp/pr/announce/20220707-3/index.html); [JST 2024](https://www.jst.go.jp/pr/announce/20240410/index.html)
- [V-listing] (CURRENT) KAKEN project 「形式手法と生成AIの連携・融合による保証付き設計エンジニアリング」 (石川冬樹 NII, 小林努, 鄭顕志). — [CiNii (KAKEN)](https://cir.nii.ac.jp/crid/1040026425750017536)

**JASA**
- [V] (2015-19, 2017) JASA safety WG: SSQL intent-description language with EARS-pattern syntax. — [JASA ETWest 2017](https://www.jasa.or.jp/wp-content/uploads/2020/02/ETWest2017_JASA4.pdf)

**Academic societies / community**
- [V] (HIST/2015-19) IPSJ SES formal-methods sessions (横川・早水) called for industrial case reports in 2014, 2015 and 2018; the 2018 call notes industrial spread is progressing but often limited to elementary techniques. — [SES 2014](https://ipsj.ixsq.nii.ac.jp/records/102888); [SES 2015](https://ipsj.ixsq.nii.ac.jp/records/144928); [SES 2018](https://ipsj.ixsq.nii.ac.jp/records/191097)
- [V] (CURRENT, 2026-05) FM 2026 held in Tokyo. — [FM 2026 Industry Day](https://conf.researchr.org/track/fm-2026/fm-2026-industry-day)

**MRI (government-commissioned guidance)**
- [V] (2015-19, 2017) MRI フォーマルメソッド導入ガイダンス (H29) chapter 12 compiles domestic and overseas cases (Subaru SCADE, JAXA UPPAAL, Hitachi Solutions SPIN and SPIN+VDM++, CSK VDM++). — [MRI guidance ch.12](https://formal.mri.co.jp/items/docs/4_12_%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%AB%E3%83%A1%E3%82%BD%E3%83%83%E3%83%89%E5%B0%8E%E5%85%A5%E3%82%AC%E3%82%A4%E3%83%80%E3%83%B3%E3%82%B9R29_4.pdf)

**Government (non-formal but machine-readable specification)**
- [V] (CURRENT, 2024-09-30) Digital Agency recommends OpenAPI for government APIs. — [Digital Agency](https://www.digital.go.jp/assets/contents/node/basic_page/field_ref_resources/fe5f0631-c978-42db-8416-6759cfa7e53a/f6ca1b7b/20241001_policies_development_management_outline_04.pdf)

### Inferences
- The only quantitative "survey" of formal-method adoption that IPA published is of overseas projects (2010). Japanese adoption data come from case reports (IPA casebooks, TSE trial), not from a representative domestic survey. A C6 rating for Japan therefore rests on named cases rather than prevalence statistics.
- IPA's formal-method material is now in its archive section, and current IPA output (SE report 2026, API guide 2025) has shifted to SysML v2, MBSE and OpenAPI. This suggests that, for public-sector guidance, semi-formal languages have more current institutional backing in Japan than VDM/B/TLA+.
- Safety standards (IEC 61508, ISO 26262) are the explicit motivation in IPA's material and in the Formaltech, JTEKT and Aoki automotive cases.

### Gaps
- No domestic Japanese adoption-rate survey for formal methods (percentage of companies using them) was found from IPA, JASA, JISA or JUAS.
- JIS versions of IEC 61508 / ISO 26262 / EN 50128 (IEC 62279) and their formal-method recommendation tables were not read in the primary source this session. A sibling note says NITE railway accreditation includes IEC 62279; not re-verified.
- The IPA SEC journal 2015 article (PDF 000065876) had broken fonts and could not be read; its contents (including an overseas Bosch Event-B figure) remain unverified.
- The TOPSE lecture list (dynamic page) could not be extracted; the current names of formal-method courses are unverified.
- KAKEN project details (period, funding, outputs) for the two generative-AI x formal-methods grants were not retrieved.
- AIST's current (2020-2026) formal-method activity was not found beyond older items.

## Q4. Are there Japanese cases of testing an implementation against a specification (model-based testing, trace validation, test generation from a formal spec)?

### Takeaway
Yes. The strongest cases are FeliCa Networks (one test-script language executing both the VDM++ spec and the C++ firmware; VDM++ spec reused as expected-output and internal-state oracle for random testing over about 1.8x10^19 input combinations), JAIST with Denso/Renesas (742,748 test cases generated from a Promela design model of an OSEK OS, with model-derived expected values), and Square Enix (server implementation tested for properties checked in TLA+). Code-level checking against specifications appears in Hitachi Astemo (C-to-Promela slicing), Toshiba (C vs JML-like spec) and SPARK users. No Japanese runtime trace-validation case (checking implementation logs against a TLA+/formal model) was found.

### Cited Findings
- [V] (HIST, 2004-2006) FeliCa HS01: an in-house test-script language drove both the VDM++ specification (via VDMTools animation) and the C++ implementation, giving differential testing of implementation against spec; regression on spec animation more than 10x faster after tool improvements. — [IPA 2013-01, HS01](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] (HIST, 2008-2012) FeliCa HS02: decision-table tool extracting equivalence classes and boundary values from VDM++ pre/post conditions, generating test cases executed against spec and implementation. — [IPA 2013-01, HS02](https://www.ipa.go.jp/archive/digital/iot-en-ci/keishikisyuho/hjuojm000000m6wx-att/000026875.pdf)
- [V] (HIST, 2013) FeliCa B-8: the VDM++ specification reused as the internal-state generator and the expected-output generator for random testing of the firmware; input space about 1.8x10^19 combinations; avoided building two separate generators; some defects found. — [IPA 2013年度版 Part III, B-8](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] (HIST, 2013) FeliCa A-11: unit tests of the VDM++ spec reached 82% line coverage. — [IPA 2013年度版 Part II, A-11](https://www.ipa.go.jp/archive/files/000039240.pdf)
- [V] (2015-19, 2015) JAIST/Denso/Renesas/Waseda OSEK OS (RELOS): Promela design model (about 2,800 lines); 786 environments generated in 81.4 s; 742,748 test cases generated from the model with expected values from the model as test oracle; automated simulator execution over about three months (estimated 4,535 hours). — [IPA 15-B-13](https://www.ipa.go.jp/archive/files/000049411.pdf)
- [V] (2015-19, 2018) Square Enix: after checking core server logic in TLA+, the server implementation was tested for the properties checked in TLA+. — [AWS Summit Tokyo 2018 slides](https://d1.awsstatic.com/events/jp/2018/summit/tokyo/customer/37.pdf)
- [V] (CURRENT, 2020) Hitachi Automotive Systems: model extracted from C source (program slicing, semi-automatic Promela conversion) and checked with SPIN on software above 400 KLOC (implementation-level model checking rather than test generation). — [IEICE E103-D(8)](https://www.jstage.jst.go.jp/article/transinf/E103.D/8/E103.D_2019FOP0002/_article/-char/en)
- [V-listing] (HIST, 2012) Toshiba: model checking C programs against a JML-like specification language. — [CiNii APSEC 2012](https://cir.nii.ac.jp/crid/1870865117505126528)
- [V] (CURRENT, about 2020) JTEKT: SPARK Pro proof of ASIL-D EPS code against SPARK contracts. — [AdaCore](https://www.adacore.com/press/jtekt-spark-pro-automotive)
- [V] (CURRENT, 2026 talk) Aoki (JAIST): Simulink MBD coverage support commercialised as PROMPT; MCAL module verification. — [FM 2026 talk](https://conf.researchr.org/details/fm-2026/fm-2026-abz-2026/21/Practical-Applications-of-Formal-Methods-to-Automotive-Systems-From-In-Vehicle-Syste)
- [V] (HIST, 2013) Toshiba: SPIN on state-transition tables reduced average test-phase cost by about 30% per project (upstream verification reducing downstream testing, not spec-based test generation). — [IPA 2013 Part III, B-10](https://www.ipa.go.jp/archive/files/000039241.pdf)
- [V] (2015-19, 2015) Fujitsu: SPIN on state tables gave about 10-20% fewer bugs in integration test and about 50% fewer after release. — [IPA 15-B-2](https://www.ipa.go.jp/archive/files/000049400.pdf)
- [V-listing] (CURRENT academic, 2017-2026) Miyazaki University BWDM: automatic test-case generation from VDM++ specifications. — [CiNii 2026](https://cir.nii.ac.jp/crid/1390589518735962112)
- [V] (CURRENT, 2024) NII/JST: ISO 34502 automated-driving critical scenarios formalised in STL (a formal basis for scenario-based safety evaluation; Mitsubishi Electric collaborated). — [JST 2024-04-10](https://www.jst.go.jp/pr/announce/20240410/index.html)

### Inferences
- Japan has unusually strong evidence for "spec as test oracle" (FeliCa) and "test generation from a formal model" (OSEK/Promela). Both are directly relevant to a criterion about machine-testable specifications. Both are, however, 2004-2015 cases from a small number of organisations.
- The FeliCa pattern (one executable spec + one test-script language run against both spec and implementation) is a Japanese precedent for differential testing of an executable formal spec; it favours languages with executable/animatable subsets (VDM++, and by analogy TLA+/Quint simulation, P, Dafny).
- No Japanese case of TLA+ trace validation, P-style runtime monitoring, or property-based testing driven by a formal spec in production was found; the Square Enix case is the closest.

### Gaps
- No Japanese trace-validation case (checking production or test logs against a TLA+/Quint/P model) was found.
- No Japanese case was found of test generation from Event-B/B, Alloy or Z specifications in industry.
- No quantitative result (defects found, coverage) was found for the Square Enix TLA+-based testing.
- TTCN-3 conformance testing by Japanese telecom vendors was not documented in any Japan-specific source found.

## Q5. Are there Japanese cases of using LLMs or generative AI to write formal specifications (2023-2026)?

### Takeaway
Yes, but nearly all are research or trial-level (2024-2026): Hitachi R&D generating VDM++ with an LLM (minor syntax errors; the generated spec found missing requirements), NTT CS Labs turning cryptographic-protocol specs into formal descriptions with an LLM chatbot, work by 長谷川, 鵜林, 鷲崎 on GPT-4o repair of Promela models (68.1% verification pass), LLM-assisted spec-driven development studies (SES 2026, DICOMO 2026), LLM-to-SysML generation (INCOSE IS 2026 Yokohama, per IPA), and two KAKEN projects. On the AI-tool side, AWS Japan published two Japanese Kiro spec-driven development cases (S2I, Summit supermarkets); no Japanese enterprise Spec Kit case was found.

### Cited Findings
- [V] (CURRENT, 2024) Hitachi R&D Group (新原敦介, 小川秀人), SES 2024 poster 「LLMを用いた形式仕様記述による検証の試行評価」: an LLM generated VDM++ specifications containing minor syntax errors; verification using the generated VDM++ detected missing specifications. — [IPSJ SES 2024](https://ipsj.ixsq.nii.ac.jp/records/239279)
- [V] (CURRENT, 2024) NTT CS Labs (櫻田英樹) and Kyushu University (櫻井幸一), CSS 2024: an LLM chatbot to convert cryptographic-protocol specifications into formal descriptions. — [IPSJ CSS 2024](https://ipsj.ixsq.nii.ac.jp/records/240779)
- [V] (CURRENT, 2025) 長谷川, 鵜林, 鷲崎 (SES 2025): GPT-4o counterexample-guided repair of Promela models. Repaired models passed verification 68.1% of the time overall and 88.9% when the defect was localised exactly; localisation was correct 38.0% of the time (16.0% exact, 22.0% partial). — [IPSJ SES 2025](https://ipsj.ixsq.nii.ac.jp/records/2004379)
- [V] (CURRENT, 2026) 小野謙二 (SES 2026): adjudication load in LLM-assisted spec-driven development; 127 findings grouped into 122 adjudication issues, compared across 7 LLM judges and a human judge. — [IPSJ SES 2026](https://ipsj.ixsq.nii.ac.jp/records/2011758)
- [V] (CURRENT, 2026) 松井高宏 (DICOMO 2026), BSDD: across 20 cases, the median volume of specification that a human writes or checks fell 84.5%; in 8 real cases, specification-writing effort fell about 75% and time to implementation about 25%. — [IPSJ DICOMO 2026](https://ipsj.ixsq.nii.ac.jp/records/2011486)
- [V] (CURRENT, 2026) Arima et al. (INCOSE IS 2026 Yokohama, cited by IPA): LLM plus ontology generating SysML requirement diagrams from Japanese documents; F1 about 74% on the English translation and about 62% on the Japanese original. — [IPA SE report 2026](https://www.ipa.go.jp/digital/software-survey/systems_engineering/rqr7mi000000kvjb-att/systems_engineering_report2026.pdf)
- [V-listing] (CURRENT) KAKEN 「形式手法と生成AIの連携・融合による保証付き設計エンジニアリング」 (石川冬樹, 小林努, 鄭顕志). — [CiNii](https://cir.nii.ac.jp/crid/1040026425750017536)
- [V-listing] (CURRENT) KAKEN 「形式手法と生成ＡＩの協調でゲーム開発の生産性を高める生成・検証サイクルの構築」 (横川智教, 天嵜聡介, 阿萬裕久). — [CiNii](https://cir.nii.ac.jp/crid/1040026425754713984)
- [V-listing] (CURRENT, 2020; pre-LLM ML) Miyazaki University: generating VDM++ specifications from natural-language specifications by machine learning (GCCE 2020). — CiNii VDM listing (exact record not isolated; see Q1 Gaps)
- [V] {PRIMARY, vendor blog naming customer} (CURRENT, 2025-12-09) AWS Japan blog: エスツーアイ (Aichi) built a business-trip expense system in 10 days using Kiro's Spec mode (requirements / design / tasks) and Vibe mode. — [AWS Japan blog](https://aws.amazon.com/jp/blogs/news/genai-case-study-s2i)
- [V] {PRIMARY, vendor blog naming customer} (CURRENT, 2026-03-13) AWS Japan blog: サミット株式会社 (125 supermarkets) built a PoC dashboard in about 12 hours plus 5 hours of feedback using spec-driven development with Kiro. — [AWS Japan blog](https://aws.amazon.com/jp/blogs/news/summit-kiro-case-study)
- [S] {BLOG} (CURRENT, 2025-04-18) Personal blog combining TLA+ with vibe coding. — [Zenn](https://zenn.dev/miketako3/articles/4829f0e171de4b)
- [V] (CURRENT, 2026) TOPSE's curriculum areas now include LLMs alongside formal methods. — [TOPSE](https://www.topse.jp/ja/)

### Inferences
- Japanese LLM + formal-spec work in 2024-2026 targets VDM++, Promela/SPIN, cryptographic-protocol formalisms and SysML, which are the languages with existing Japanese communities. No Japanese LLM-to-TLA+, LLM-to-Dafny or LLM-to-Lean industrial study was found, so the Japanese evidence does not distinguish among those for C6.
- The Hitachi VDM++ result (minor syntax errors; generated spec still found omissions) and the GPT-4o Promela repair rate (68.1%) are early, small-scale data points that support "LLM writes, tool checks" workflows. They are not production deployments.
- The Kiro cases show spec-driven development reaching Japanese non-IT companies (a regional SI firm and a supermarket chain), but the "spec" there is natural-language/EARS-style Markdown, not a formal language. These cases are evidence for semi-formal requirement formats, not for formal-spec C6.

### Gaps
- No Japanese enterprise case of GitHub Spec Kit adoption was found; only intro/how-to articles (Classmethod, Serverworks, FIXER) were seen as snippets, URLs not retained.
- Zenrin DataCom and NTT Docomo internal Kiro rollouts were mentioned at an AWS meetup (snippet only); not verified.
- Kiro's EARS-format requirements.md is from snippets; Kiro documentation was not read in this session.
- KAKEN project outputs, periods and funding for the two generative-AI x formal-methods grants were not retrieved (the KAKEN search via curl returned nothing).
- No Japanese company report of LLM-generated TLA+, Dafny, Lean, Coq or Event-B used in production was found.
- An Interface magazine 2026 article on "AI x model checking" (藤倉) was seen only in a snippet.
