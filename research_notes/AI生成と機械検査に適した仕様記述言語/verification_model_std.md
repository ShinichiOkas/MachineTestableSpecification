# 一次資料による事実確認: モデル規範型・論理/実行可能仕様・標準/半形式・AI時代ツールに関する記述

- 対象: `reports/AI生成と機械検査に適した仕様記述言語.md`（報告書は編集していない）
- 確認日: 2026-12-05。arXiv全文（PDF→テキスト化）、出版社ページ、ベンダー文書、OMG、GitHub（git clone・raw・検索API）を直接読んだ。
- 範囲: VDM、Z、B/Event-B、Alloy（SysMoBench以外）、ASM/ASMETA、CafeOBJ、CASL、SMT-LIB、FOL/TPTP、Prolog、Datalog、ASP、MiniZinc、K、Haskell/QuickCheck、PBT、OCL/UML、SysML v2、EARS、Gherkin、FRETish、Simulink/Modelica、TTCN-3、OpenAPI/Schemathesis、JSON Schema、AI時代の仕様ツール（Kiro、Spec Kit、OpenSpec、Tessl）。TLA+、Dafny、Lean、Quint、Pは対象外とした。
- 判定の意味:
  - **確認済み**: 一次資料と一致する。
  - **修正要**: おおむね正しいが、数値の条件、範囲、日付、出典に補足か修正が必要。
  - **誤り**: 一次資料と矛盾する、または引用元に該当する記述がない。
  - **確認不能**: 一次資料に当たれなかった、または資料が判断材料を含まない。
- 行番号の「L」は報告書の行を指す。「ノートのみ」は報告書の本文になく、調査ノートと依頼文にだけある主張を指す。

## 1. 主張ごとの判定表

| 報告書の節 | 報告書の記述 | 判定 | 正しい値・表現 | 一次資料URL | 備考 |
|---|---|---|---|---|---|
| LLMの学習量…（L7） | VDM・Z・Event-B・Why3・OCLはLinguistに言語として登録されていない | 確認済み | 同左 | https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/languages.yml | 869言語を照合した。**SysML（別名sysmlv2）・KerML**、"B (Formal Method)"（.mchのみ）、Gherkin、Prolog、MiniZinc、Modelica、SMTは登録済みで、報告書はこれに触れていない。 |
| 同（L7） | The Stack v2にVDM・Event-B・Z・B・ASMのラベルはない | 確認済み | 同左。Alloy・TLA・Dafny・SMT・Prolog・Gherkin・Modelica・Isabelleのラベルはある | https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv | ラベルは1,295行。"asm"はAssemblyを指し、Abstract State Machinesではない。 |
| 同（L9） | 要求からEvent-Bモデルを合成する課題の要求充足率は**0.40から0.94へ**上がった（EventB_Agent artifact） | **誤り** | 論文のTable 3ではRF（要求充足率）が、ベースライン「LLM + auto provers」0.6896、Cursor 0.6886、PAT-Agent 0.7578に対し、Event-B Agentは**0.9379**。アブレーション「None enabled」（検証結果を返すが、詳細化計画と修復ガイドはない）は0.7701。正しくは「**0.69から0.94へ**」 | https://arxiv.org/abs/2605.17475 （PACMSE 3, FSE, Article FSE211, 2026） | 0.4026という値はartifactの`data_analysis/processed_data/RQ1.xlsx`にだけあり、そこでは"LLM Synthesis + SMT proof fixing"の行として記録されている。公開論文の値と食い違っており、論文を優先すべきである。 |
| 同・表（L17） | Alloy 6のリポジトリ数は1,384 | 確認済み | 1,384（2026-12-05時点） | https://api.github.com/search/repositories?q=language:Alloy | |
| 同・表（L17） | AlloyはLinguist・Stack v1/v2に登録 | 確認済み | 同左 | languages.yml（Alloy, language_id 13）、[Stack v1の言語表](https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json)、Stack v2 labels.csv | |
| 同・表（L17, L24） | 欠陥仕様の修復率はGPT-4oで63〜74%。著者らの実験データから算出した | **修正要** | 値そのものは論文Table 5・7と一致する（ARepairベンチマーク38件で、GPT-4oは63.2/71.1/73.4%）。ただし対象は38件だけ。**Alloy4Funの357件サブセットではGPT-4oが49.2〜56.3%**、GPT-3.5-Turboは全1,936件で7.6〜14.3%。実験データから算出するまでもなく、論文本文に表として載っている | https://arxiv.org/abs/2404.11050 （v2。Empirical Software Engineering, 2025, DOI 10.1007/s10664-025-10687-1） | artifactのREADMEが論文として示すarXiv 2405.20455は**別の論文（DepsRAG）**である。出典は論文に差し替えるべき。使われたモデルは2024年世代。 |
| 同・表（L20） | Event-B: 言語として未登録、XMLで保存、Stack v2にラベル無し | 確認済み | 同左。Rodinは`.buc`/`.bum`のXMLで保存する | [Rossi README](https://github.com/eventb-rossi/rossi) | 古典的Bは"B (Formal Method)"として2026-01-08に登録された（PR #7651）。ただし`language:"B (Formal Method)"`の検索結果は0件。2026年のRossiはテキスト形式`.eventb`を提供している。 |
| 同・表（L20） | GPT-5エージェントで要求充足93.8% | 確認済み | RF 0.9379、PDR 0.9786。GPT-5（推論mediumの設定、2025-08-07版）、27システム、平均182.41 PO | https://arxiv.org/abs/2605.17475 | |
| 同・表（L20） | （ツールなしの合成では40%） | **誤り** | 論文に「ツールなし」のベースラインはない。最も弱いベースライン「LLM + auto provers」もRodinの自動証明器とSMTを使っており、RFは69.0% | 同上 | 上のL9と同じ食い違い。 |
| 同・表（L21）、結論部（L3, L112） | VDMはLLMについて「研究なし」「証拠が一つもない」 | **誤り** | Aichernig & Havelund「Correct-ish by Design: From Upfront Verification to Continuous Monitoring of LLM Generated Code」（LNCS『Bridging the Gap Between AI and Reality』、2025-10）がある。LLMがVDM仕様（NASA SAFER）からPythonを生成し、PBTと、独立に生成した2実装の相互実行時監視で検査している。一方、**VDMを生成させる定量ベンチマーク**は見つからない | https://doi.org/10.1007/978-3-032-01377-4_1 （メタデータは https://api.crossref.org/works/10.1007/978-3-032-01377-4_1 ） | 「仕様から実装を作らせ、PBTで突き合わせる」というユーザーの用途にそのまま当たる事例である。第24回Overture WorkshopのCFPはAI/LLMの論文を募集したが、プログラムにLLMの発表はなかった（ノートの記述どおり）。 |
| 同（L26） | GPT-4oは低頻度のAPI呼び出しを38.58%しか正しく書けない | 確認済み | 38.58%。ドキュメントで補強した生成（DAG）では47.94%に上がるが、高頻度APIでは39.02ポイント下がる | https://arxiv.org/abs/2407.09726 | 依頼文にある38.58→47.94%も確認できた。 |
| 同（L26） | Python上の論理プログラミング記法Pykeは、Logic-LMが使う**三つの**ソルバー記法の中でLLMにとって最も扱いにくかった | 修正要 | Logic-LMのソルバーはPyke・Prover9・python-constraint・Z3の**四つ**で、ALTA論文はそのうちZ3・Pyke・Prover9の三つを比べた。「Prover9が最も易しく、次にZ3、最後にPyke」という結果は確認できた | https://aclanthology.org/2024.alta-1.4.pdf （arXiv 2406.00284）、https://arxiv.org/abs/2305.12295 | 著者らはPykeの難しさを、**構文の制約**（排他的論理和や存在量化子がなく、FOLIOを解けない）と実行可能率の低さで説明している。さらにZ3は「Pythonに近い構文が利点」と書いている。Pykeの規則はPython構文ではなく独自の.krb構文である。したがって、報告書の推論（ホスト言語の構文を借りても意味の学習量は借りられない）は論文の結論ではない。 |
| 汎用性と仕様向き要素…・表（L37） | Haskell/OCaml/Erlang＋QuickCheckは「実装テストの実績は最強級」 | 確認済み | Volvo、Klarna、Dropboxの一次資料と整合する（下の各行を参照） | 下記 | |
| 同・表（L40） | Maude・FizzBee・CafeOBJ・CASL・Z・ASMETAは「LLM評価がない」 | 修正要 | 正しくは「**定量的な**LLM評価がない」。ASMETAには2026年の概念実証論文がある（Bombardaら、LLMエージェントがAsmetaのモデル検査器のフィードバックで時相性質を作る）。ZにもIBMの事例研究があり、AIにZのインタフェースを提案させている | https://arxiv.org/abs/2603.15375 、https://arxiv.org/abs/2609.07365 | どちらも数値評価のない事例研究。CafeOBJ・CASL・MaudeについてのLLM研究は見つからなかった。 |
| 同・表（L40） | 「ツールが停滞しているか、一つの研究室に依存」 | 確認済み（補足あり） | 最終コミットはCZT 2024-11-28、Hets（CASL）2025-10-07、CafeOBJ 2024-11-19。ASMETAは2026-12-04で活発だが、ベルガモの一つのグループが開発している | git clone（下記のCZT・CafeOBJの行）、https://github.com/spechub/Hets 、https://github.com/asmeta/asmeta | |
| 同・表（L41） | SMT-LIB・TPTP・Prolog・Datalog・ASP・MiniZinc・Kは「ソルバー間の交換形式で人が読む仕様に向かないか、特定領域向け」 | 修正要（判断） | SMT-LIBとTPTPは交換形式に、Datalog・ASP・MiniZincは特定領域向けに当てはまる。しかし**Prolog**は汎用言語で（GitHubに40,964リポジトリ、LinguistとStack v2に登録済み）、**K**は言語意味論のフレームワーク（BSD-3、v7.1.337、2026-06）なので、この理由は当てはまらない | https://api.github.com/search/repositories?q=language:Prolog 、https://github.com/runtimeverification/k | PrologとKを除くなら、C2（集合や量化子を仕様として書く慣用がないなど）を理由にすべき。 |
| 同・表（L43）と本文（L49） | SysML v2は17のLLMで評価して最高でもF1 62%・BLEU 4% | 確認済み（補足あり） | 要旨どおり（SysMEval-F1 62%はQwen3-32B、BLEU 4.0%はDeepSeek R1）。SysMEvalはGPT-4.1を使った**LLM採点の指標**。評価されたモデルはgpt-4.1・Claude 3 Opus・DeepSeek R1までで、2026年の最先端モデルは含まない。文法を与えるプロンプトではBLEUが10.2%（Claude 3）まで上がる | https://arxiv.org/abs/2508.03215 | BLEUは正しさの指標ではない。 |
| 同（L49） | OCLはGPT-5やClaude Sonnet 4.5でも誤りが多い（ESEM 2026） | 修正要 | 数値を添えるべき。PathOCLの115仕様をUSEツールのテスト事例で採点すると、GPT-5は**80/115（70%）**正解（グラフ型プロンプトでは**91/115＝79%**）、Claude Sonnet 4.5は82/115（71%）。誤りは2〜3割 | https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf （arXiv 2609.26122） | 報告書がTLA+について挙げる意味的な正答率（8.6〜28%）よりずっと高い。「標準モデリング言語ではLLM生成の弱さが目立つ」という比較の言い方は、OCLには当てはまらない。 |
| 同（L49） | Kiroは「EARS形式の受け入れ基準から性質を抜き出してPBTを回す段階にとどまり」 | **誤り（古い）** | Kiroには**Requirements Analysis**もある（ブログ2026-05-12、文書の更新2026-11-17）。LLMが要求を形式論理へ自動で形式化し、**SMTソルバー**が要求全体の矛盾・曖昧さ・欠落を検査する。PBTの機能はIDE版だけで、既定では任意 | https://kiro.dev/blog/deep-spec-analysis/ 、https://kiro.dev/docs/specs/analyze-requirements/ 、https://kiro.dev/docs/specs/correctness/ | AWSのAutomated Reasoning Groupが開発した。「構造化NL→隠れた形式論理→SMT」という構成がすでに製品に入っており、報告書の提案（EARS→TLA+）と比べて検討すべき対象である。 |
| 同（L49） | 公式文書自身が「すべての要求がきれいに性質へ対応するわけではない」と認める | 確認済み | 原文は "Not every requirement maps cleanly to a property." | https://kiro.dev/docs/specs/correctness/ | 同じページで "It provides evidence of correctness, not a proof." とも書いている。 |
| 同（L49） | Thoughtworks Radarも仕様駆動開発を「Assess」に置く | 修正要 | SDDのブリップは**2025年11月**にAssessで掲載され、**現行版（Vol.35、2026年11月）には載っていない**。GitHub Spec Kitは2026年4月にAssess。**OpenSpecは2026年4月のAssessから2026年11月にTrialへ**上がった | https://www.thoughtworks.com/radar/techniques/spec-driven-development 、https://www.thoughtworks.com/radar/languages-and-frameworks/github-spec-kit 、https://www.thoughtworks.com/radar/tools/openspec | Tesslは2025年9月時点でprivate betaだった（SDDブリップの記述）。 |
| 同（L49） | OpenAPIはSchemathesisで755件のバグを見つけた（ICSE 2022） | 確認済み（補足あり） | all-checksモードで16対象中14対象から計755件（HTTP 500が111、想定外のステータスが436、スキーマに合わない応答が52、Content-Typeの誤りや欠落が152）。2位のファザーの1.4〜4.5倍。掲載先は**ICSE 2022 Companion Proceedings**で、本会議のResearch Trackではない | https://arxiv.org/abs/2112.10328 、DOI 10.1145/3510454.3528637 | 「インタフェースの表面だけ」は判断だが、Schemathesisはスキーマのlinksを使った状態遷移テストもできる（ノートの記述）。 |
| 同（L49） | ZはCZTの最終更新が2024年11月で、保守が止まりつつある | 修正要 | CZTの最終コミットは2024-11-28で確認できた。ただし**ProBはZに対応しており、2026-12-04まで開発が続いている**。Spiveyのfuzzも2025-04に更新された | git clone https://github.com/community-z-users/czt 、[ProB2-UI README](https://github.com/hhu-stups/prob2_ui)（"ProB also supports Event-B, CSP-M, TLA+, and Z"）、https://github.com/Spivoxity/fuzz | 保守が止まっているのはCZTであり、Zのツール全体ではない。 |
| 同（L49） | CafeOBJは**最新版が2020年の1.6.0** | **誤り** | **v1.6.2が2024-11-16にタグ付け**されている（コミット "Prepare for release 1.6.2"）。v1.6.1は2021-08-06、最終コミットは2024-11-19。READMEだけが1.6.0のままになっている | https://github.com/CafeOBJ/cafeobj （git tag） | 2024年11月以降コミットはなく、保守が細っているという判断自体は成り立つ。 |
| 同・表（L46） | AI時代の仕様駆動開発は「機械検査は構造とリンクの確認にとどまる」 | **誤り** | KiroはLLMで形式化した要求をSMTで検査し（2026年5月〜）、EARSから導いた性質でPBTを実装に対して回す | 上記のKiro文書 | Spec Kit・OpenSpec・Tesslについては、構造とリンクの検査が中心という評価で差し支えない。 |
| 同・表（L44） | 半形式・テスト記述（EARS・Gherkin・FRETish・Attempto CE・TTCN-3・Robot Framework）の外れた理由の一つ「ツールが休眠している」 | 修正要 | この理由が当てはまるのはAttempto（APEの最終タグ6.7.180715は2018年、最終コミットは2024-04）。**TTCN-3のEclipse Titanは活発**で、11.2.1が2026-08、最新コミットは2026-12-03 | https://gitlab.eclipse.org/eclipse/titan/titan.core 、https://github.com/Attempto/APE | TTCN-3を外す理由は「テスト記述言語でありシステム仕様ではない」とすべき。 |
| 同（L51） | VDMは集合・列・写像、データ型の不変条件、暗黙的な事前・事後条件を持ち、VDM++で並行性を扱う | 確認済み | 同左 | https://github.com/overturetool/overturetool.github.io/blob/master/method/index.md | |
| 同（L51） | VDM-RTで実時間を扱うが、時相論理はない | 修正要（出典不備） | 引用元のmethodページにはVDM-RTも時相論理も出てこない。VDM-RTという方言の存在はVDMJ READMEで確認できる。「時相論理はない」は不在の主張で、引用元では裏づけられない（一般的な理解とは矛盾しない） | https://github.com/nickbattle/vdmj | |
| 同（L51） | Event-Bは集合論・詳細化・証明が中核で、活性には追加の証明規則が要る | 確認済み（二次資料） | awesome-event-bはHoang & Abrialの活性の証明規則を挙げている | https://github.com/eventb-rossi/awesome-event-b | |
| 同（L51） | Alloy 6は可変シグネチャと過去演算子付きLTLを持ち、解析は有界で、仕様は実行できない | 確認済み（補足あり） | NuSMV/nuXmvを使えば時間について**非有界の完全モデル検査**（`1.. steps`）もできる。ただしデータはスコープで有界のまま | https://github.com/AlloyTools/alloytools.github.io/blob/master/alloy6.md | 「実行できない」は判断。 |
| 実装テスト…（L65） | VolvoのAUTOSAR仕様3,000ページ超をErlangのQuickCheckモデルにし、複数ベンダーの実装から200件超の問題 | 確認済み | 原文は "translated over 3000 pages of textual specifications into QuickCheck models … exposed over 200 issues"。ICSTW 2015、DOI 10.1109/ICSTW.2015.7107466 | https://research.chalmers.se/en/publication/219899 | Quviq QuickCheckがErlang版であることはHughes 2016で確認した（https://research.chalmers.se/en/publication/232550 ）。 |
| 同（L65） | CardanoのAgdaの台帳仕様はHaskellへ変換してQuickCheckで本番実装と突き合わせているのに、仕様と本番実装が**食い違っていった**（FMBC 2024） | **誤り** | 引用元は、AgdaをMAlonzoでHaskellへコンパイルし、ランダム入力による適合性テストを本番の自動テストに組み込んだと述べている。**QuickCheckという語も、仕様と実装が乖離したという記述もない**。注意点として書かれているのは、本番実装が性能上の理由で別のデータ構造を使うため、変換関数と等価性の定義が要ることだけ | https://drops.dagstuhl.de/storage/01oasics/oasics-vol118-fmbc2024/OASIcs.FMBC.2024.2/OASIcs.FMBC.2024.2.pdf | 結論部（L116）の「Cardanoで起きた仕様と実装の乖離を防げる」も根拠を失う。 |
| 同（L69） | VDMJのインタプリタは実行可能なテストオラクルになり、組合せテスト生成・JUnit連携・Javaコード生成を持つ | 確認済み | VDMJは組合せテスト、JUnit（VDMJUnit）、外部ライブラリとリモート制御を持つ。Javaコード生成はVDM-VSCode（とOvertureのIDE）の機能 | https://github.com/nickbattle/vdmj 、https://github.com/overturetool/vdm-vscode | VDMJの開発ブランチの最終コミットは2026-12-03。 |
| 同（L69） | B/Event-Bは証明したモデルからC・Ada・Rustなどのコードを生成するのが主な路線で、独立した実装をテストする道具ではない | 確認済み（補足あり） | PR #7651の原文は ".imp … can be transpiled into … C, ADA, or Rust"。マージされたのは.mchだけ | https://github.com/github-linguist/linguist/pull/7651 | ProBはMC/DCテスト生成とトレース再生を持つので、独立した実装のテストに使う道もある。 |
| 同（L69） | Alloyの実装テスト研究（TestEra、Korat）はおおむね2009〜2015年のもの | 確認済み | Alloyサイトの一覧の"Testing"節は2009〜2015年の項目だけ。TestEraとKoratの原論文は2001〜2002年でさらに古い | https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md | |
| 産業実績…（L81） | CLEARSYのSIL4対応プラットフォームはBによる証明で単体テストと結合テストを置き換える | 確認済み | 原文は "Mathematical proof ensures that the software complies with its specification … while avoiding unit testing and integration testing"。SIL4に対応するのはCore Module | https://github.com/CLEARSY/CSSP-Programming-Handbook | ハンドブックは第2版（2020年2月）。 |
| 同（L81）と最終表（L125） | BはEN 50128/IEC 62279の附属書に記載され、後継のEN 50716でも残る。これを鉄道でB/Event-Bを選ぶ根拠にしている | **修正要** | EN 50716:2023の附属書D.28（形式手法）とD.29（形式証明）は例として "**CSP, CCS, HOL, LOTOS, OBJ, Temporal Logic, VDM, Z Method, B Method and Model Checking**" を並べており、Bはその一つにすぎない。形式手法はSIL1〜4でHR（強く推奨）。EN 50128:2011のD.28.9がEvent Bを説明するという点は、二次資料（awesome-event-b）でしか確認できなかった | https://www.nek.no/wp-content/uploads/2025/03/nek-en-50716_2023_en_001.pdf | 規格の附属書は、BをVDM・Z、さらに時相論理とモデル検査（つまりTLA+）と区別する根拠にならない。Bの鉄道での強みは、CLEARSYやMétéorといった実績に置くべき。 |
| 同（L81） | Alloyの事例一覧は教育と研究が中心 | 確認済み（判断） | 同左 | case-studies.md | |
| 国内で製品名の出る事例…（L85） | モバイルFeliCa ICチップのファームウェア開発にVDM++を適用した報告がFM 2008にある（本文は未確認） | 確認済み | 要旨は「形式仕様言語を採用し、成功を収め、有効性を確認した」。著者の所属はFeliCa Networks（栗田）とSony（千葉、中津川） | https://link.springer.com/chapter/10.1007/978-3-540-68237-0_31 | 詳しい数値はWoodcockら（2009）にある（下の(b)を参照）。 |
| 同（L85） | 栗田氏は2009年と2015年（招待講演）にOverture Workshopで続報を発表した | 確認済み | **どちらも招待講演**である（第7回、2009-11-02、Invited Speaker。第13回、2015-06、Invited Talk） | [7th](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/7th-Overture-Workshop.md)、[13th](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/13th-Overture-Workshop.md)、overtureweb.bib（Kurita15） | |
| 同（L85） | Overtureの利用者一覧に小松製作所・SCSK・Designers' Den・SRA・NIIが載る（掲載時期は不明） | 確認済み | 同左。git履歴では、一覧は**2014-07-07のリポジトリ取り込み時から変わっていない** | https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md | 少なくとも12年前の情報であると明記すべき。 |
| 同（L85） | CSK/SCSKが開発したVDMToolsはGPLv3で公開されている | 修正要 | GPLv3は確認できた。Overtureのページは、VDMToolsを「以前は**CSK Systemsが所有・販売していた**」ツールとしている（もとはデンマークのIFADが開発し、Overtureの議事録に"IFAD era"とある）。最終コミットは2022-03-30 | https://github.com/overturetool/overturetool.github.io/blob/master/publications/books/vdmtools.md 、https://github.com/vdmtools/vdmtools | 「開発した」は「所有・販売し、オープンソース化した」と改めるべき。 |
| 同（L85） | ViennaTalkは2026年12月時点でも更新が続く | 確認済み | devブランチの最終コミットは2026-12-03 | https://github.com/tomooda/ViennaTalk | |
| 同（L85） | 2026年5月に第24回Overture WorkshopがNII（東京）で開かれた | 確認済み | 2026-05-18、FM 2026と併催 | https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md | |
| 同（L87） | IPAの報告書がEvent-B/Rodinの国内利用を記録しているとされる（原本未読） | 修正要 | 原本は「情報系の実稼働システムを対象とした形式手法適用実験報告書」（IPA、平成24年＝2012年4月）。WGが**実験として**、実在する情報システムの設計書にEvent-B（3チーム）、SPIN、VDM++を適用した。指摘事項数はEvent-Bが6・3・1件、SPINが14〜20件、VDM++が31件（うち要修正・修正推奨21件）。IPA自身が手法の優劣比較は妥当でないと明記している | https://www.ipa.go.jp/archive/files/000004620.pdf | 産業での採用事例ではない。同じ報告書にVDM++の国内適用データも含まれる。 |
| 同（L91） | VDMJは日本語の文字やdocx形式のソースに対応する | 確認済み | 原文は "Supports plain text, LaTeX, MS doc, docx or ODF source files"、"international character sets … Japanese" | https://github.com/nickbattle/vdmj | |
| TLA+を主言語とし…（L110） | **TLA+は×を持たない唯一の候補** | **誤り**（報告書の表と矛盾） | 報告書自身の表（L105）でB/Event-Bの行も ○・○・△・◎・○・◎（△）・△ で×がない。上のVDMのC3を△に直せば、VDMにも×がなくなる | 報告書L97〜106 | B/Event-Bに関わる主張なので範囲内として扱った。 |
| 同（L112） | VDMはLLMに関する研究が一件もなく、主要な学習コーパスに言語ラベルすらない | 前半は誤り／後半は確認済み | 前半はAichernig & Havelund（2025）を参照。後半はLinguistとStack v2で確認できた | 上記 | |
| 同（L112） | Event-Bのツール込みのループでのLLM合成は要求充足93.8%だが、単一の研究で、公開コーパスはほとんどない | 確認済み | 同左 | arXiv 2605.17475、Linguist PR #7651の原文（"not commonly checked into public github repositories"） | |
| 同（L116） | 構造化された自然言語（FRETish）を中間表現にすると、時相論理への翻訳精度が1.57倍になった（ARTEMIS、ICSE 2026） | 修正要 | 1.57倍は**gemini-2.5-flash**を使ったとき、5つのベンチマーク全体で最良のベースラインと比べた値。**gpt-4.1では1.43倍**。中間表現は4つのベンチマークでFRETish、ThalesだけPSP。翻訳先は、構造化NLから決定的に対応づけられるLTL。著者はMendoza・Mavridou・Katis・Trippel | https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf （DOI 10.1145/3744916.3787815） | EARSからTLA+への決定的な対応づけは存在しないので、この結果を「EARS→TLA+」へそのまま移すのは推論にすぎない。 |
| 同・境界表（L124） | 国内の産業実績を優先するならVDM（FeliCa、活発なOSSツール） | 確認済み | 下の(b)にあるFeliCaの数値で裏づけを強められる | 上記 | |
| （ノートのみ） | Klarna: dets/mnesiaで競合状態を5件見つけた | 確認済み | dets（mnesiaの部品）で5件の競合状態を見つけ、うち2件が本番で起きていた障害の原因かもしれない（Erlang Workshop 2011）。Klarnaとの関係はHughes 2016の要旨で確認した | https://research.chalmers.se/en/publication/150540 、https://research.chalmers.se/en/publication/232550 | 「約2か月に1回の障害」という数値は一次資料の要旨では確認できなかった。 |
| （ノートのみ） | Dropbox: 新規作成したファイルを一時的に消すなどの挙動を見つけた | 確認済み | 原文は "Dropbox can (briefly) delete a newly created file"。ownCloudでも予想外の挙動を見つけた。Dropboxの技術者がプログラムで再現したと回答している | https://www.cis.upenn.edu/~bcpierce/papers/mysteriesofdropbox.pdf | ICST 2016。 |
| （ノートのみ） | AWS Zelkovaは1日に約10億回のSMTクエリを処理する | 確認済み | 原文は "from a thousand SMT invocations daily to an unprecedented billion SMT calls in a span of five years" | https://link.springer.com/chapter/10.1007/978-3-031-13185-1_1 | CAV 2022。 |
| （ノートのみ） | CP-Bench: Python系65%、MiniZinc 50% | 確認済み（v1の値）／修正要 | v1（2025-06）の値は正しい。**v3（DCP-Bench-Open、2026-01）**では、gpt-5.1のベースラインがMiniZinc 37.8%、CPMpy 70.1%。反復サンプリングと自己検証を加えるとMiniZinc 73.2%、CPMpy 90.2% | https://arxiv.org/abs/2506.06052 （v1, v3） | 検査ループでDSLとの差が縮む（MiniZincは約35ポイント上昇）。報告書の中心的な主張を補強する。 |
| （ノートのみ） | Prologはインタプリタのフィードバックで0.298→0.673 | 確認済み（条件付き） | 推論時のフィードバックではなく、**インタプリタ実行を報酬にしたGRPOの学習**による。Qwen2.5-Coder-7B、GSM-Symbolic p2、zero-shotのpass@4。TPLP 2026 | https://arxiv.org/abs/2506.11027 | |
| （ノートのみ） | NL→FOLは構文93%、意味52〜68% | 修正要 | FOLIOのTable 5で、構文的妥当性93%台は**few-shotのとき**（zero-shotはGPT-3.5が68.4%、GPT-4が86.1%）。実行正答率は50.4〜63.8%。2025年のBrunelloらは、評価方法を改めるとLLMのNL→FOL能力は高いと主張している | https://arxiv.org/abs/2209.00840 、https://arxiv.org/abs/2511.11816 | |
| （ノートのみ） | SysML v2はOMGが2025-06-30に採択 | 確認済み | 原文は "As of 30 June 2025, these specifications have been formally adopted by OMG"。2026年3月にISO提出用の編集改訂。OMGのプレスリリースは2025-07-21 | https://github.com/Systems-Modeling/SysML-v2-Release 、https://www.omg.org/news/releases/pr2025/07-21-25.htm | LinguistにはSysMLとKerMLが登録済み（`language:SysML`は2リポジトリ）。 |
| （ノートのみ） | Modelicaはロード74%、シミュレーション14% | 修正要 | これは**DeepSeek-Coder-7Bだけ**の値（pass@1）。GPT-4oは**ロード95.6%、シミュレーション27.4%、機能24.4%**、Claude-3.5は88.4/26.3/23.6% | https://arxiv.org/abs/2503.18460 （MODELS 2026） | |
| （ノートのみ） | Gherkin: GPT-3.5/GPT-4が誤りのないBDD受け入れテストを生成 | 確認済み | 要旨どおり。予備的な研究 | https://arxiv.org/abs/2403.14965 | |
| （ノートのみ） | Hypothesisを使うエージェントが100のPythonパッケージでバグを見つけた | 確認済み | 100パッケージ・933モジュールから984件の報告。人手で確認すると56%が有効（95%信頼区間42〜70%）、32%が報告する価値あり。報告した5件のうち3件のパッチがマージ。有効なバグ1件あたり約9.93ドル | https://arxiv.org/abs/2510.09907 | ノートの「誤報が少ない」は、有効率56%から見て言い過ぎ。 |
| （ノートのみ） | Spec Kitは153.9kスター、OpenSpecは76.5kスター | 確認済み | 2026-12-05時点で同値。どちらもMIT | https://github.com/github/spec-kit 、https://github.com/Fission-AI/OpenSpec | |
| （ノートのみ） | KiroはEARS形式で受け入れ基準を書き、性質を抽出してPBTを行う | 確認済み | 同左。IDE版だけで、PBTは既定では任意 | https://kiro.dev/docs/specs/correctness/ | |
| （ノートのみ） | Zの産業事例（IBM CICS、Mondex、Tokeneer） | 確認済み（古い） | Woodcockら（2009）の4.3節（Mondex）と4.7節（Tokeneer）。いずれも2010年より前 | https://homepage.divms.uiowa.edu/~tinelli/classes/181/Fall20/Papers/Wood09.pdf （著者稿。正式版はACM CSUR 41(4), 2009） | |
| （範囲外だが付記） | 表L19: QuintはLinguist未登録 | 誤り | Linguistに"Quint"（.qnt、language_id 562056483）が登録されている。報告書が挙げる「52件」自体も`language:Quint`の検索結果である | languages.yml | TLA+、Quint担当の確認者向けの情報。 |

## 2. (a) TLA+との順位づけを変えうる修正

1. **「TLA+は×を持たない唯一の候補」（L110）は報告書自身の表と矛盾する。** B/Event-Bの行にはもともと×がない。VDMのC3も、LLM研究が実在する（Aichernig & Havelund 2025）以上、×ではなく△にすべきで、そうするとVDMにも×がなくなる。TLA+を推す主論拠の一つが成り立たないので、残る論拠は◎の数（5）と、C3にどれだけ重みを置くかになる。
2. **VDMにはLLMの証拠がゼロ、という主張は誤り。** 2025年のLNCS論文は、LLMにVDM仕様からPythonを生成させ、PBTと実行時の相互監視で検査している。これはユーザーの用途（仕様から実装をテストする）に最も近い形のLLM事例で、TLA+の評価研究の多く（自然言語→仕様の生成）とは別の軸である。「C3を要件に含める以上VDMは主言語にできない」（L112）は再検討が要る。ただし、VDMを生成させる定量ベンチマークがない点は変わらない。
3. **Event-Bの「0.40→0.94」と「ツールなしでは40%」は論文と合わない。** 論文ではベースラインのRFが0.69〜0.76で、0.69のものもすでに自動証明器を使っている。検査器とのループの効果は「+54ポイント」ではなく「+18ポイント（最良のベースライン比）」である。報告書の中心的な主張（性能を分けるのは検査器との反復）の向きは変わらないが、効果の大きさは半分以下に縮む。
4. **鉄道の規格の附属書はB/Event-Bを区別する根拠にならない。** EN 50716:2023はB、VDM、Z、OBJ、時相論理、モデル検査を同列に例示している。境界表（L125）でB/Event-Bを選ぶ根拠は、CLEARSYやMétéorといった実績だけに絞るべきで、VDMやTLA+（時相論理とモデル検査）も同じ附属書の対象になる。
5. **AI時代の仕様駆動開発ツールの評価（L46・L49）が古い。** Kiroは2026年5月から、EARSの要求をLLMで形式論理に変換し、SMTで矛盾と欠落を検査している。「構造化NL→形式化は隠したまま→SMTとPBT」という構成がすでに製品になっている以上、「EARSを書き、LLMにTLA+へ翻訳させる」（L116）という提案は、この構成と比べたうえで優位を示す必要がある。少なくとも、要求段階の前処理としてKiro型の検査を併用する案は検討すべきである。
6. **OCLの除外理由。** GPT-5でテスト採点の正解率70〜79%という値は、報告書がTLA+について挙げる8.6〜28%より高い。OCLを外す理由は、C3（LLM生成が弱い）ではなくC1（UMLのモデルに縛られる）に置くべきである。OCLは最終候補ではないので順位そのものは変わらないが、「標準モデリング言語ではLLM生成の弱さが目立つ」という比較は書き直す必要がある。
7. **Cardanoの「仕様と実装の乖離」は引用元にない。** 実行可能な仕様と本番実装をランダム入力で比べる手法（Haskell/QuickCheckの系譜）の弱点として挙げた例が消える。そのため「Haskell/QuickCheckは実装テストの実績が最強級」（L37）の評価がむしろ強まり、結論部の「Cardanoで起きた乖離を防げる」（L116）は削除が要る。

## 3. (b) 一次資料にあって報告書が書いていない重要な証拠

- **FeliCaでのVDM++適用の規模と成果**（Woodcockら、ACM CSUR 2009、4.8節、著者稿で確認）:
  - 期間は3年3か月、50〜60人。開始時点で形式手法の経験者はいなかった。CSKが日本語でVDM++の研修を行い、外部コンサルタントも付いた。
  - 成果物は383ページのプロトコル仕様書と、**677ページのVDM++外部仕様**（コメント込みで約100 KLOC、そのうち**約60 KLOCがVDM++のテストケース**）。実装はC/C++で約110 KLOC。モデルのテスト網羅率は82%。
  - 要求と仕様の欠陥440件のうち**278件がVDM++によって見つかった**（レビューで162件、**VDMToolsのインタプリタでのテスト実行で116件**）。ファームウェアは数百万個のICチップで出荷された。
  - 実行可能な仕様を大規模なテストオラクルとして使った産業実績であり、VDMのC5（○）と国内のC6（◎）をさらに強く裏づける。ただし、同じテストをC/C++の実装にも流したかどうかはこの資料には書かれていない。
- **IPAの2012年の実験**: 同じ実在の設計書に対し、VDM++のチームが31件、Event-Bの3チームが計10件の指摘を出した（IPAは比較を戒めている）。国内でのVDM++とEvent-Bの両方についての公開データである。
- **CP-Bench v3**: 検査と自己修正のループで、MiniZincが37.8%から73.2%に上がった（CPMpyは70.1%から90.2%）。報告書の「検査器との反復が効く」という主張を、仕様に近いDSLで裏づける。
- **GitHubの存在量の文脈**: `language:` での件数は、Prolog 40,964、Gherkin 18,004、Modelica 1,854、TLA 1,605、Isabelle 1,543、Alloy 1,384、SMT 1,360、MiniZinc 230、SysML 2（2026-12-05）。Linguistの登録もSysML、KerML、B (Formal Method)、Quintまで広がっている。TLA+は「形式仕様言語の中で上位」だが、Prologのような論理系の言語やGherkinとは桁が違う。
- **Pykeの論文の著者自身の説明**: Pykeが難しいのは構文の表現力が足りない（排他的論理和や存在量化子がない）ためで、Z3の「Pythonに近い構文」はむしろ利点とされている。「内部DSLは学習量を借りられない」という論拠には、そのまま使えない。
- **SysMBenchの限界**: 評価対象はgpt-4.1、Claude 3 Opus、DeepSeek R1まで。F1はLLM採点、BLEUは表面的な類似度で、文法を与えるとBLEUは10.2%まで上がる。SysML v2が弱いと断定するには、最新モデルでの再測定が要る。
- **Modelicaの最先端モデルの値**: GPT-4oはロード95.6%、シミュレーション27.4%（ノートの74%と14%は7Bモデルの値）。
- **Alloyの修復の範囲**: 修復率63〜74%は38件の値で、357件のサブセットでは49〜56%。数値は2024年世代のモデルのもの。
- **ARTEMISの条件**: 中間表現の効果はLLMによって1.43〜1.57倍と変わる。中間表現から論理式へは決定的に対応づけられることが前提である。
- **Thoughtworks Radar Vol.35（2026年11月）**: OpenSpecがTrialに上がり、SDDのブリップは現行版から外れた。
- **ツールの保守状況**: TTCN-3のTitanは活発（2026年8月に11.2.1）。CafeOBJは2024年11月に1.6.2。Zは、CZTが止まっていてもProB経由で現役。ProBはTLA+とEvent-Bにも対応する。Event-Bには2026年にテキスト形式のツール群（Rossi）が出た。
- **Event-B Agentの効率**: 1システムの合成と修復に平均74.45分かかる（証明の完遂は平均0.24分）。精度だけでなく所要時間とコストの比較材料になる。
- **エージェントによるPBTの費用**: 有効なバグ1件あたり約10ドル、有効率56%。Pythonの参照モデルとPBTで実装を検査する対案の費用感として参考になる。

## 4. 確認できなかったもの

- EN 50128:2011とIEC 62279:2015の本文（附属書D.28.9の文言）は有償規格で読めなかった。二次資料（awesome-event-b）に頼っている。
- Kuritaら（FM 2008）の本文は読めず、要旨だけ確認した。詳しい数値はWoodcockらの著者稿で確認したので、ACMの正式版と細部が違う可能性がある。
- 「Mobile FeliCaが2億台超の携帯電話に搭載」という検索結果の記述（REFのインパクト事例）は、一次資料を開いていないので採用しなかった。
