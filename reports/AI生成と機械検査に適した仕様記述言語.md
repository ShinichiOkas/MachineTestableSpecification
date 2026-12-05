# 約80言語の比較がTLA+を選び出す

既存の約80の仕様記述言語・記法を7つの基準（C1〜C7）で比べた。実装をその仕様でテストするスクリプトの土台に使う前提では、**主言語にはTLA+を選ぶのが最も妥当である**。TLA+は集合論と時相論理を基盤にしている。ユーザーが挙げた仕様向きの要素（宣言的な記述、非決定性と抽象化、不変条件と詳細化、量化子、集合と関数、状態遷移、時相的な性質と公平性）は、どれもライブラリではなく言語の中核にある。記述対象も分散プロトコルに限られない。

「LLMが多く学習している」という条件は、どの形式仕様言語でも絶対量としては満たせない。TLA+のリポジトリ数はPythonの約2万3千分の1しかない。そこで、形式言語どうしでの相対的な存在量と、検査器を使った反復で性能が上がるかどうかで判断した。その観点では、TLA+には三つの強みがある。

- **存在量と研究量**：形式仕様言語の中で存在量が上位にあり、LLMによる生成の評価研究が最も多い。
- **検査器**：TLC・Apalache・TLAPSがTLA+ Foundationのもとで保守されている。
- **実装との照合の実績**：AWS・Microsoft・MongoDBで、トレース検証とモデルベーステストによって実装と仕様を突き合わせ、実際のバグを見つけた査読済みの実績がある。

弱点もはっきりしている。2026年の最良モデルでも、TLA+を一発で意味的に正しく書ける割合は**9〜28%**にとどまる。学習コストは高く、日本の公開事例はブログ程度しかない。したがって、LLMが書いた仕様を検査器と実装のトレースで確かめる反復ループを前提にする必要がある。

次点は条件付きで二つある。入出力が決定的な関数を大量に差分テストするのが主目的なら、Dafny（またはLean 4）が上に来る。国内の産業実績を最優先するならVDMである。ただしVDMにはLLMに関する証拠が一つもない。

## LLMの学習量はどの仕様言語でも桁違いに少なく、性能を分けるのは検査器との反復

「よく学習されている」という条件は、形式仕様言語では絶対量としては成り立たない。2026年12月5日時点のGitHub検索で、主要言語がPythonのリポジトリは**37,217,354件**ある。これに対して次のとおりである（[GitHub REST search API](https://api.github.com/search/repositories?q=language:TLA)）。

| 言語 | リポジトリ数 | Pythonとの比 |
|---|---|---|
| TLA+ | **1,605件** | 約2万3千分の1 |
| Isabelle | 1,543件 | |
| Alloy | 1,384件 | |
| Dafny | **821件** | 約4万5千分の1 |
| Quint | 52件 | |

学習コーパス側の扱いも次のとおりである。

- VDM・Z・Event-B・Why3・OCLは、GitHubの言語判定器Linguistに言語として登録されていない（[Linguist languages.yml](https://github.com/github-linguist/linguist/blob/main/lib/linguist/languages.yml)）。
- Linguist系の判定器で言語ラベルを付けるThe Stack v2にも、VDM・Event-B・Z・B・ASMのラベルはない（[the-stack-v2 language_labels.csv](https://github.com/bigcode-project/the-stack-v2/blob/main/pull_requests_and_issues/language_labels.csv)）。
- The Stack v1の言語対応表は、TLA+とDafnyをそもそも収録していなかった（[bigcode-dataset](https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json)）。

唯一の例外がLeanである。リポジトリ数は29,040件で形式言語の中では突出しており、2026年の新規リポジトリは12月5日までに**21,574件**と、前年の2,909件の7倍に伸びた（同API）。ただしその中身は主に数学である。

同じ課題で言語を比べた数少ないベンチマークでは、成績の順位が学習量の順位と逆になる。

- **vericoding**（形式仕様からコードと証明を合成する12,504課題）：成功率はDafny **82.2%**、Verus 44.2%、Lean **26.8%**。著者らは、Leanの低さはLLMの学習が数学の定理証明に偏っているためだと説明している（[Bursuc et al., arXiv 2509.22908](https://arxiv.org/pdf/2509.22908)）。
- **AlgoVeri**（77の古典アルゴリズムを同じ契約で比較、ICML 2026）：Dafny 40.3%、Verus 24.7%、Lean 7.8%で、順位は同じである（[PMLR v306](https://proceedings.mlr.press/v306/zhao26bm.html)）。

学習量よりも効いているのは、検査器の出力をLLMに返して直させる反復である。

- Verusの証明合成は、単発の44.7%から生成と修復のループで91.3%に上がった（[verus-bench results](https://github.com/microsoft/verus-proof-synthesis/blob/main/leaderboard/data/verus-bench-results.json)）。
- 自然言語から検証済みのDafnyメソッドを合成する課題は、10〜19%から58%に上がった（[Misu et al., FSE 2024](https://arxiv.org/abs/2402.00247v2)）。
- 要求からEvent-Bモデルを合成する課題では、要求充足率が**0.40から0.94**に上がった（[EventB_Agent artifact](https://github.com/HongshuW/EventB_Agent)）。

TLA+には2025〜2026年に専用の評価が少なくとも6本あり、結果は一貫している。

- **30モデル・205仕様の評価**：構文検査（SANY）の最高合格率は26.6%、モデル検査（TLC）を通った意味的な合格は最高**8.6%**だった。意味的に正しい出力は段階的なプロンプトでしか得られず、コードに特化したモデルはかえって成績が悪かった（[Bisharat et al., arXiv 2606.05792](https://arxiv.org/abs/2606.05792)）。
- **TLA+-Bench**（TLCの実行で採点）：最良モデルは既定で約16%、インタフェース名を与えると約26%（[arXiv 2607.23425](https://arxiv.org/abs/2607.23425)）。
- **ALIAS**（識別子を改名して暗記の影響を探る）：Claude Opus 4.8の正答率は28%から18%に下がった（[arXiv 2610.29767](https://arxiv.org/abs/2610.29767v1)）。
- **構文はほぼ解決済み**：実行可能なJavaScriptとTLA+で仕様を書かせた研究では、全モデルが両方で構文的に正しい仕様を書いた（[JS-SAM, arXiv 2607.13092](https://arxiv.org/pdf/2607.13092)）。
- **SysMoBench**（同じ実システム群でAlloyとPATも試行）：AlloyとPATの生成物はほぼ全件が構文・型検査で落ち、著者らは「TLA+が依然として実用的な選択」と結論した（[SysMoBench, arXiv 2509.23130](https://arxiv.org/abs/2509.23130)）。
- **反対方向の証拠**：FM-benchの著者は、TLA+やCoqの仕様はACSLより長く、生成しにくいと述べている（[Cao et al., ACL 2025](https://aclanthology.org/2025.acl-long.1310)）。

| 言語 | GitHubリポジトリ数 | 学習コーパスでの扱い | 仕様・検証タスクでのLLM実測（課題が異なるため横比較は不可） |
|---|---|---|---|
| Lean 4 | 29,040（2026年の新規21,574） | Linguist・Stack v2に登録。中身は数学が中心 | 仕様→コード＋証明 26.8%。関数仕様の健全かつ完全な生成 約52% |
| TLA+ | 1,605 | Linguistに登録、Stack v1には無し | 自然言語→仕様のTLC合格 8.6%（30モデル中の最高）〜28%（Opus 4.8） |
| Alloy 6 | 1,384 | Linguist・Stack v1/v2に登録 | 欠陥仕様の修復 GPT-4oで63〜74%。システム記述ではほぼ全件不合格 |
| Dafny | 821 | Linguistに登録、Stack v1には無し | 仕様→コード＋証明 82.2%。自然言語→検証済みメソッド 58% |
| Quint | 52 | Linguist未登録 | 公開ベンチマークなし |
| Event-B | 言語として未登録 | XMLで保存、Stack v2にラベル無し | GPT-5エージェントで要求充足93.8%（ツールなしの合成では40%） |
| VDM | 言語として未登録 | Stack v2にラベル無し | 研究なし |
| （参考）Python | 37,217,354 | — | — |

表のAlloyの修復率は、著者らが公開した実験データから算出した値である（[AlloySpecRepair results](https://github.com/Mohannadcse/AlloySpecRepair/tree/main/Results/RepairResults)）。

数字を読むうえで欠かせない注意が二つある。

一つ目は、**検査を通ることと意図どおりであることは別物**だという点である。Lean上のCLEVERでは、few-shotで生成した仕様の71〜87%はコンパイルできた。しかし参照仕様と同値だと証明できたのは最大**1.24%**で、エージェント型のClaude Codeでも41.6%だった（[CLEVER leaderboard](https://github.com/trishullab/clever/blob/main/docs/leaderboard.html)）。

二つ目は、**仕様を書くことは証明を書くことよりずっと易しい**という点である。Leanの関数単位の課題では、健全かつ完全な仕様が約52%得られた一方で、証明は5%未満だった（[VERINA, ICLR 2026](https://iclr.cc/virtual/2026/poster/10011965)）。本件は「仕様＋テスト」で使う前提なので、証明込みのvericodingの数字は、測っている対象が半分ずれている。

以上から、C3は次の三点で評価すべきである。

1. 形式言語どうしで見た相対的なコーパス量
2. 仕様を書く課題での実測性能
3. 意味の誤りを機械的に暴ける検査器があるか

最も効くのは三点目である。

この見方は、ユーザーが内部DSLを退けた判断も裏づける。GPT-4oは低頻度のAPI呼び出しを38.58%しか正しく書けなかった（[Jain et al., arXiv 2407.09726](https://arxiv.org/abs/2407.09726)）。Python上の論理プログラミング記法Pykeは、Logic-LMが使う三つのソルバー記法の中で、LLMにとって最も扱いにくかった（[ALTA 2024](https://aclanthology.org/2024.alta-1.4.pdf)）。自作ライブラリはホスト言語の構文を借りられても、その意味についての学習量は借りられない。

## 汎用性と仕様向き要素の二条件で、約80言語は7言語に絞られる

最初のふるいは、ユーザーが言語そのものに求めた次の二条件である。

- **C1（汎用性）**：特定の実装言語・領域・側面に縛られないこと。
- **C2（仕様向き要素）**：仕様向きの要素を、ライブラリの約束事ではなく言語定義として持つこと。

| 系統 | 主な言語 | 外れた主な理由 |
|---|---|---|
| 実装言語への注釈型 | ACSL/Frama-C, JML, SPARK, Eiffel, Verus, Prusti, Creusot, Kani, Liquid Haskell, Stainless, Gobra/Nagini, VeriFast | 仕様が単一のホスト言語の型とメモリモデルに縛られ、別言語の実装やシステム全体を対象にできない |
| 中間検証言語 | Boogie, Viper, Why3/WhyML | 検証器を作る人向け。Why3は単独の言語だがLLM評価が皆無で、抽出先はOCaml中心 |
| 主流言語＋契約/PBTライブラリ | icontract, deal, CrossHair, .NET Code Contracts, Hypothesis, fast-check, jqwik | ユーザーが退けた「汎用言語＋ライブラリ」そのもの |
| 汎用関数型言語＋QuickCheck | Haskell, OCaml, Erlang | 実装テストの実績は最強級だが、一般のプログラミング言語でありPythonと同じ批判が当たる |
| 並行・実時間に特化したモデル検査 | Promela/SPIN, SMV/NuSMV/nuXmv, UPPAAL, ペトリネット, CSPm/FDR4, mCRL2 | データの抽象が弱いか対象が限られる。LLM評価がない。商用利用に別ライセンスが要るものがある |
| 時相論理 | LTL, CTL, MTL, STL | 性質を書く専用の言語で、システム自体は書けない。主言語に組み込む補助言語の位置づけ |
| 汎用だが証拠や保守が不足 | Maude, FizzBee, CafeOBJ, CASL, Z, ASMETA | LLM評価がない。ツールが停滞しているか、一つの研究室に依存している |
| 論理・制約・問合せ | SMT-LIB, TPTP, Prolog, Datalog/CodeQL, ASP, MiniZinc, K, 数学記法 | ソルバー間の交換形式で人が読む仕様に向かないか、組合せ探索や静的解析など特定領域向け |
| Lean以外の証明支援系 | Rocq, Isabelle/HOL, Agda, Idris 2, F*, ACL2, PVS, HOL4 | 産業実績はあるが、ソフトウェア仕様でのLLM評価が乏しい。時相を持たず、学習コストが高い |
| 標準モデリング言語 | SysML v2/KerML, UML+OCL, AADL+AGREE, SCXML, Simulink/Stateflow, Modelica, BPMN, DMN | LLMでの生成が弱いか、制御・物理・業務プロセスなど扱う側面が限られる |
| 半形式・テスト記述 | EARS, Gherkin, FRETish, Attempto CE, TTCN-3, Robot Framework | 形式的な意味論がない、例しか書けない、時相の性質しか書けない、またはツールが休眠している |
| インタフェース・データ記述 | OpenAPI, AsyncAPI, TypeSpec, Smithy, CUE, ASN.1, JSON Schema | データの形や境界は書けるが、入出力の関係や状態遷移は書けない |
| AI時代の仕様駆動開発 | Kiro, GitHub Spec Kit, Tessl, OpenSpec, BMAD | Markdownと構造化された自然言語で書き、機械検査は構造とリンクの確認にとどまる |
| **最終候補** | **TLA+, Quint, Dafny, Lean 4, Alloy 6, VDM, B/Event-B**（参考としてP） | 以下で比較する |

主な除外理由には、それぞれ次の根拠がある。

- **注釈型**：JML・SPARK・VerusはそれぞれJava・Ada・Rustの関数に付ける注釈である（[OpenJML](https://www.openjml.org/documentation/checks.shtml)、[SPARK RM](https://docs.adacore.com/spark2014-docs/html/lrm/introduction.html)、[MSR Verus](https://www.microsoft.com/en-us/research/project/practical-system-verification/)）。そのため別言語の実装を仕様の対象にできない。LLMがACSL注釈の96〜98%を通したという報告はある（[AutoACSL, arXiv 2606.20969](https://arxiv.org/pdf/2606.20969)）。ただしこれは既存のコードに注釈を付ける課題で、意図から仕様を起こす課題ではない。
- **ライセンス**：nuXmvは非商用・学術目的に限られる（[nuXmv licence](https://nuxmv.fbk.eu/license.html)）。FDR4は学術の教育・研究以外は有償である（[FDR4](https://cocotec.io/fdr/)）。
- **標準モデリング言語**：SysML v2は17のLLMで評価され、最高でもF1 62%、BLEU 4%だった（[SysMBench, arXiv 2508.03215](https://arxiv.org/html/2508.03215v1)）。OCLはGPT-5やClaude Sonnet 4.5でも誤りが多い（[ESEM 2026](https://drops.dagstuhl.de/storage/00lipics/lipics-vol394-esem2026/LIPIcs.ESEM.2026.48/LIPIcs.ESEM.2026.48.pdf)）。
- **AI時代の仕様駆動開発**：最も踏み込んだKiroでも、EARS形式の受け入れ基準から性質を抜き出してPBTを回す段階にとどまる。公式文書自身が「すべての要求がきれいに性質へ対応するわけではない」と認めている（[Kiro docs](https://kiro.dev/docs/specs/correctness/)）。Thoughtworks Radarは仕様駆動開発を「Assess」に置いている（[Thoughtworks Radar](https://www.thoughtworks.com/radar/techniques/spec-driven-development)）。
- **OpenAPI**：Schemathesisで755件のバグを見つけた実績がある（[Hatfield-Dodds & Dygalo, ICSE 2022](https://arxiv.org/abs/2112.10328)）。ただし検査できるのはインタフェースの表面に限られる。
- **Z**：主要なオープンソースツールCZTの最終更新は2024年11月である（[CZT](https://github.com/community-z-users/czt)）。
- **CafeOBJ**：最新版は2020年の1.6.0である（[CafeOBJ](https://github.com/CafeOBJ/cafeobj)）。

残った7言語の仕様向き要素には、はっきりした差がある。

- **TLA+**：ZF集合論と行動の時相論理（TLA）の上に、集合・関数・列、∀/∃、CHOOSE、非決定的な次状態関係、含意としての詳細化、弱・強公平性を持つ（[TLA+ home](https://lamport.azurewebsites.net/tla/tla.html)）。プロトコル専用でもない。Azure Cosmos DBは5つの整合性レベルの厳密な定義をTLA+仕様に委ねている（[Microsoft Learn](https://learn.microsoft.com/azure/cosmos-db/consistency-levels)）。Hackettらは、サービス内部をまったく表さない約390行のクライアント視点の仕様で、10個の活性と14個の安全性を検査した。強整合性が原子的なレジスタを詳細化していることも検査した（[Hackett et al., arXiv 2210.13661](https://arxiv.org/abs/2210.13661v1)）。関数の契約は、行動の実行条件と、変数の前後関係（`x`と`x'`）として書く。
- **Quint**：同じTLAの意味論を、型付きのプログラマ向け構文で包んだ言語である（[quint](https://github.com/informalsystems/quint)）。
- **Dafny**：事前・事後条件、フレーム、停止性、ゴースト状態、集合と列、量化子を持つ（[MSR Dafny](https://www.microsoft.com/en-us/research/project/dafny-a-language-and-program-verifier-for-functional-correctness/)）。ただし並行性や時相的な性質は、IronFleetのようにTLA流の状態機械の詳細化として手で符号化する必要がある（[IronFleet](https://www.microsoft.com/en-us/research/publication/ironfleet-proving-practical-distributed-systems-correct/)）。
- **Lean 4**：依存型で何でも書けるが、状態と時相は言語の機能ではなく、ライブラリの約束事として持ち込むことになる。
- **Alloy 6**：可変のシグネチャと、過去演算子付きのLTLを持つ。関係論理の宣言性は随一である。ただし解析は有界で、仕様そのものは実行できない（[Alloy 6](https://github.com/AlloyTools/alloytools.github.io/blob/master/alloy6.md)）。
- **VDM**：集合・列・写像という抽象型、データ型の不変条件、暗黙的な事前・事後条件を持つ。VDM++は並行性を、VDM-RTは実時間を扱う。ただし時相論理はない（[Overture: VDM](https://github.com/overturetool/overturetool.github.io/blob/master/method/index.md)）。
- **Event-B**：集合論・詳細化・証明が中核である。活性を扱うには追加の証明規則が要る（[awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)）。
- **P**（参考）：通信する状態機械としてシステムを書き、仕様は大域モニタとして書く、操作的な言語である（[What is P?](https://p-org.github.io/P/whatisP/)）。

## 実装テストは、TLA+のトレース検証とDafny/Leanの差分テストで実証済み

### TLA+：トレース検証とモデルベーステスト

トレース検証は、実装の実行記録が仕様の許す振る舞いになっているかを検査する手法である。Cirstea・Kuppe・Merzらは次の三つを整備し、トレース検証を制約付きのモデル検査に帰着させた。

- 実装の実行トレースを記録するJava計装API
- トレースと仕様を結び付けるTLA+演算子
- TLCを走らせるスクリプト

記録するのは、選んだ仕様変数の更新だけでよい。この手法を適用した分散プログラムでは、**すべてで仕様と実装の食い違いが見つかった**（[Cirstea et al., arXiv 2404.16075](https://arxiv.org/abs/2404.16075)）。

MicrosoftのConfidential Consortium Framework（CCF）では、モデル検査・シミュレーション・トレース検証を組み合わせ、合意プロトコルの**バグを6件（安全性5件、活性1件）**見つけた。トレース仕様は、元の仕様に行番号の変数を加えたもので、トレースの末尾まで到達できなければ不一致と判定する。トレース検証で重大な安全性バグを捉えたことが、トレース検証への追加投資につながった（[Howard et al., NSDI 2025](https://www.usenix.org/system/files/nsdi25-howard.pdf)）。

MongoDBの事例は、成功と失敗の両方を示している（[Davis et al., PVLDB 2020](https://www.vldb.org/pvldb/vol13/p1346-davis.pdf)）。

- **失敗**：2020年、既存のC++サーバに後からトレース収集を組み込み、高水準のTLA+仕様と照合しようとした。手書きテスト5件と乱択テスト1件に適用した段階で、「労力に見合わない」として打ち切った。
- **成功**：Realm Syncの操作変換アルゴリズムでは、仕様の全振る舞いを列挙してC++の単体テストを生成し、**分岐網羅100%**を達成した。

成否を分けたのは言語ではない。仕様の粒度が、実装の観測できるイベントに合っていたかどうかである。MongoDBはその後も適合性検査の取り組みを公表している（[MongoDB engineering blog](https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs)）。

### Dafny・Lean：関数単位の差分テスト

関数単位の差分テストは、DafnyとLeanで実証されている。

- **AWSの認可エンジン（Dafny）**：毎秒約10億回呼ばれる認可エンジンを、4年かけてDafnyで作り直した。可読なJavaへコンパイルし、本番の約10^15件のサンプルで差分テストとシャドーテストを行ったうえで、2024年に問題なく置き換えた（[Amazon, ICSE 2025](https://cdn.amazon.science/bb/40/22ac44f84f6d8eb625ac9666a00f/formally-verified-cloud-scale-authorization.pdf)）。
- **Cedar（Dafny→Lean）**：認可言語Cedarでは、Dafnyモデルに対する差分ランダムテストで25件、証明で4件のバグが見つかった（[POPL 2024 SRC poster](https://bhaktishh.github.io/papers/popl-24-src-poster.pdf)）。後継のLeanモデルでは、差分テストとPBTで21件、証明で4件見つかった（[How We Built Cedar, arXiv 2407.01688](https://arxiv.org/abs/2407.01688)）。Leanモデルは1入力を約5µsで評価し（Rustは約7µs）、毎晩数百万件を流す。モデル・証明・差分テストが最新でなければリリースしない運用である（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。
- **Dafnyのテスト生成機能**：検証器の反例からテストを作る`dafny generate-tests`がある（[Dafny Reference Manual](https://dafny.org/dafny/DafnyRef/DafnyRef)）。`{:test}`メソッドからRustの`#[test]`を生成することもできる（[v4.8.1 release notes](https://newreleases.io/project/github/dafny-lang/dafny/release/v4.8.1)）。

この方式は言語を選ばない。VolvoのAUTOSAR仕様3,000ページ超をErlangのQuickCheckモデルにした事例では、複数ベンダーの実装から200件を超える問題が見つかった（[Arts et al., ICSTW 2015](https://research.chalmers.se/en/publication/219899)）。一方で弱点もある。Cardanoの台帳仕様はAgdaで書かれ、Haskellへ変換してQuickCheckで本番実装と突き合わせている。それでも仕様と本番実装が食い違っていったと報告されている（[FMBC 2024](https://drops.dagstuhl.de/storage/01oasics/oasics-vol118-fmbc2024/OASIcs.FMBC.2024.2/OASIcs.FMBC.2024.2.pdf)）。

### その他の候補

他の候補の実装テスト手段は、実績か適用範囲のどちらかが弱い。

- **Quint**：Rust向けのQuint Connectで、仕様から導いたシナリオを実装に対して再生できる。crates.ioでの累計ダウンロードは約15.6万件だが、事例はベンダー自身のものに限られる（[quint-connect](https://github.com/informalsystems/quint-connect)、[crates.io](https://crates.io/crates/quint-connect)）。
- **P**：PObserveは、計装なしでサービスのログを仕様のモニタと照合できる。2023年にAWSで作られたが、効果の数値は公開されていない（[PObserve docs](https://p-org.github.io/P/advanced/pobserve/pobserve/)、[Brooker & Desai, CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)）。
- **VDM**：VDMJのインタプリタを、そのまま実行可能なテストオラクルとして使える。組合せテスト生成、JUnit連携、Javaコード生成も持つ（[VDMJ](https://github.com/nickbattle/vdmj)、[VDM-VSCode](https://github.com/overturetool/vdm-vscode)）。
- **B / Event-B**：証明したモデルからC・Ada・Rustなどのコードを生成し、作り方そのもので正しさを保証するのが主な路線である。独立に書かれた実装をテストする道具ではない（[linguist PR #7651](https://github.com/github-linguist/linguist/pull/7651)）。
- **Alloy**：実装テストの研究（TestEra、Korat）は、おおむね2009〜2015年のものである（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### トレース照合はAIが書いた仕様の検査も兼ねる

この節で最も重要なのは、**トレースとの適合を調べることが、AIが書いた仕様の検査も兼ねる**点である。SysMoBenchは、実システム11件でLLMのTLA+モデリング能力を測るベンチマークである。採点の重みは、構文と実行時検査が各0.15、実システムのトレースとの適合と専門家の書いた不変条件が各0.35である（[SysMoBench README](https://github.com/specula-org/SysMoBench)）。つまり、「実装をテストするスクリプト」と「AIが書いた仕様が意図どおりかを確かめる仕組み」は、同じトレース照合で実現できる。

どの言語を選んでも、実装の出来事を仕様の行動や変数に写すアダプタは、案件ごとのコードとして書くことになる。労力の大半はここにかかる。ただしこれは普通のテストコードであって仕様言語ではない。したがって、ユーザーが退けた内部DSLの問題を仕様の層に持ち込むことにはならない。

## 産業実績は、海外ではTLA+・Dafny・Lean、国内ではVDMが突出する

### 海外：TLA+が最も厚い

海外の産業実績はTLA+が最も厚い。

- **AWS**：早くからTLA+を使ってきた。DynamoDBでは、技術者一人が約2週間で言語を習得して仕様を書いたと報告している（[Newcombe et al., CACM](https://cacm.acm.org/research/how-amazon-web-services-uses-formal-methods/)）。2025年時点でも、TLA+・P・PBT・決定的シミュレーション・障害注入を組み合わせている（[Brooker & Desai, CACM 2025](https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/)）。
- **Microsoft（Azure Cosmos DB）**：整合性レベルの公式定義をTLA+仕様に置いている。仕様を書く過程で文書の誤りを2件見つけ、28日間続いた優先度の高い障害の根本原因の説明にも役立てた（[Hackett et al., arXiv 2210.13661](https://arxiv.org/pdf/2210.13661)）。

ツールが続くことにも裏づけがある。

- 2023年4月に、Linux Foundation傘下でTLA+ Foundationが発足した（[TechCrunch](https://techcrunch.com/2023/04/21/linux-foundation-launches-new-organization-to-maintain-tla/amp/)）。
- ApalacheはCAV 2026でツール論文を発表し、2026年10月にv0.62.3を公開した（[CAV 2026](https://dl.acm.org/doi/10.1007/978-3-032-32519-8_8)、[Apalache releases](https://github.com/apalache-mc/apalache/releases)）。
- 同財団の助成によるファジング研究は、TLA+のツール群に110件の問題（うちApalacheが17件）を見つけた。これは保守が活発であることと、バグがまだ残っていることの両方を示す（[FuzzTLA, arXiv 2612.06013](https://arxiv.org/html/2612.06013)）。

### 他の候補：特定の組織か領域に集中

- **Dafny**：前述の認可エンジンとAWS Encryption SDKで、AWSに集中している（[aws-encryption-sdk-dafny](https://github.com/aws/aws-encryption-sdk-dafny)）。Cedarのチームは、実行速度、ライブラリの充実、信頼して使う基盤（TCB）の小ささを理由に、DafnyからLeanへ移った（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。
- **Lean 4**：Cedarのほかに、AWS Clean Roomsに組み込まれた差分プライバシー用のサンプラー（[SampCert, arXiv 2412.01671](https://arxiv.org/abs/2412.01671)）や、Microsoft SymCryptのRust暗号コードの検証（[MSR blog](https://www.microsoft.com/en-us/research/blog/verifying-rust-cryptography-in-symcrypt-from-standards-to-code/)）がある。ただしいずれも2023年以降と新しい。
- **B / Event-B**：鉄道に強い。CLEARSYのSIL4対応プラットフォームは、Bによる証明で単体テストと結合テストを置き換えるとしている（[CSSP Handbook](https://github.com/CLEARSY/CSSP-Programming-Handbook)）。BはEN 50128/IEC 62279の附属書に記載され、後継のEN 50716でも残っている（[awesome-event-b](https://github.com/eventb-rossi/awesome-event-b)）。
- **Alloy**：事例一覧は教育と研究が中心である（[Alloy case studies](https://github.com/AlloyTools/alloytools.github.io/blob/master/citations/case-studies.md)）。

### 国内：名前の出る製品事例はVDMだけ

日本の事例に絞ると構図が変わる。公開情報で、製品レベルの適用が名前付きで確認できたのは**VDMだけ**である。

- モバイルFeliCa ICチップのファームウェア開発にVDM++を適用した報告が、FM 2008にある（[Kurita et al., FM 2008](https://doi.org/10.1007/978-3-540-68237-0_31)）。同じ取り組みの栗田太郎氏は、2009年と2015年（招待講演）にOverture Workshopで続報を発表している（[7th Overture Workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/7th-Overture-Workshop.md)、[overtureweb.bib](https://github.com/overturetool/overturetool.github.io/blob/master/publications/overtureweb.bib)）。
- Overtureの利用者一覧には、小松製作所、SCSK、Designers' Den、SRA、NIIが載っている（掲載時期は不明）（[Overture community](https://github.com/overturetool/overturetool.github.io/blob/master/community/index.md)）。
- CSK/SCSKが開発したVDMToolsは、GPLv3で公開されている（[vdmtools](https://github.com/vdmtools/vdmtools)）。
- SRAの小田朋宏氏によるViennaTalkは、2026年12月時点でも更新が続いている（[ViennaTalk](https://github.com/tomooda/ViennaTalk)）。
- 2026年5月には、第24回Overture WorkshopがNII（東京）で開かれた（[24th Overture Workshop](https://github.com/overturetool/overturetool.github.io/blob/master/_workshops/24th-overture-workshop.md)）。

これに対してTLA+の国内事例は、ブログ記事にとどまる。トレタがTLA+とPlusCalで分散システムを設計した記事（[note](https://note.com/hden/n/nf7098496da0f)）や、Finatextの試用記事（[Zenn](https://zenn.dev/finatext/articles/52a31182887493)）がその例である。

その他の国内事例は次の程度しか見つからなかった。国内の公開事例は、どの言語でも薄い。

- トヨタIT開発センターが研究プロジェクトでSPARK Proを採用した（[Electronic Specifier](https://www.electronicspecifier.com/news/analysis/toyota-itc-japan-selects-spark-pro-language-and-toolset-for-high-reliability-research-project)）。
- IPAの報告書が、Event-B/Rodinの国内利用を記録しているとされる。本調査では原本を読めていない（[IPA](https://www.ipa.go.jp/archive/files/000004620.pdf)）。
- 産総研とレピダムが、CoqでTLSを形式化した（2010〜2012年度の研究）（[NICT](https://www2.nict.go.jp/commission/seika/h24/14801_gaiyo_g.pdf)）。

### 可読性と学習コスト

可読性と学習コストは、TLA+の最大の弱点である。AWSの形式手法の使い方を批判的に検証した論文は、繰り返し現れる課題として「急な学習曲線と、適切な抽象度の選び方の難しさ」を挙げている。同時に、AWS自身は2〜3週間で習得したと報告していることも記している（[Formal Methods in Industry, ACM](https://dl.acm.org/doi/abs/10.1145/3815784?af=R)）。LLMは書く手間を減らす。しかし、生成された仕様が意図どおりかを審査するには、依然として専門性が要る。

この点では他の候補に分がある。

- **Lean 4**：CedarのLeanモデルは、Rust実装の約10分の1の規模で、「とても読みやすい試作」と評されている（[AWS Open Source Blog](https://aws.amazon.com/blogs/opensource/lean-into-verified-software-development)）。
- **VDM**：ASCIIで書けるプログラミング言語風の構文である。VDMJは日本語の文字や、docx形式のソースにも対応している（[VDMJ](https://github.com/nickbattle/vdmj)）。

## TLA+を主言語とし、決定的な関数に限りDafnyで補う構成が、7基準を最もよく満たす

最終候補を基準ごとにまとめると、次の表になる。評価は本調査の判断である（◎強い、○十分、△弱い、×不適または証拠なし。C6の括弧内は国内事例）。

| 言語 | C1 汎用性 | C2 仕様要素 | C3 LLM | C4 検査ツール | C5 実装テスト | C6 産業実績（国内） | C7 可読性 |
|---|---|---|---|---|---|---|---|
| **TLA+** | ◎ | ◎ | ○ | ◎ | ◎ | ◎（△） | △ |
| Quint | ◎ | ○ | △ | ○ | ○ | △（×） | ○ |
| Dafny | ○ | ○ | ◎ | ◎ | ◎ | ◎（×） | ○ |
| Lean 4 | ◎ | ○ | ○ | ◎ | ◎ | ○（×） | △ |
| Alloy 6 | ○ | ◎ | △ | ○ | △ | △（×） | ○ |
| VDM | ◎ | ○ | × | ○ | ○ | ○（◎） | ○ |
| B / Event-B | ○ | ○ | △ | ◎ | ○ | ◎（△） | △ |
| （参考）P | ○ | △ | △ | ○ | ◎ | ◎（×） | ○ |

### TLA+を選ぶ理由と、次点を主言語にしない理由

TLA+は、7基準のうち5つで◎を取り、×が一つもない唯一の候補である。ユーザーが言語そのものに求めたC1とC2でも、どちらも◎を取る。

判断の分かれ目はC3の重み付けにある。LLMでの生成の実測を最重視するなら、Dafnyが上に来る。それでもDafnyを主言語にしない理由は三つある。

1. Dafnyの高い数字は、「与えられた仕様に対してコードと証明を書く」課題のものである。ユーザーに必要な「意図から仕様を書く」課題は、ほとんど測られていない。
2. DafnyのGitHub上の存在量（821件）は、TLA+（1,605件）の約半分である。「一般的な言語」という意味でも優位にない。
3. 時相的な性質と非決定性を手で符号化する必要があり、汎用的な記述力という要求に直接響く。

本調査はDafnyを最初から除くつもりも、優遇するつもりもなく比べた。その結果、Dafnyは関数の契約の領域では最上位だが、システム全体の仕様言語としてはTLA+に及ばない、というのが結論である。

他の候補を主言語にしない理由は次のとおりである。

- **Lean 4**：存在量と伸びは群を抜く。しかし中身は数学で、ソフトウェア検証のvericodingでは3言語中最下位だった。状態と時相も、ライブラリの約束事に頼ることになる。
- **VDM**：仕様要素・ツール・国内実績の釣り合いがよい。しかしLLMに関する研究が一件もなく、主要な学習コーパスに言語ラベルすらない。C3を要件に含める以上、主言語にはできない。
- **Alloy 6**：宣言的な仕様要素では最も純粋である。しかしSysMoBenchではLLMの出力がほぼ全件、構文・型検査で落ちた。仕様を実行できず、産業実績も薄い。
- **Event-B**：ツールを組み込んだループでのLLM合成が要求充足93.8%と目を引く。しかしこれは単一の研究で、公開コーパスはほとんどない。本来の路線は、独立した実装のテストではなく、作り方による正しさの保証である。
- **Quint**：TLA+の意味論を保ったまま、構文を親しみやすくしている。しかしTLA+では構文の誤りはすでにほぼ解消されており、残っている問題は意味の誤りである。Quintの利点は主なボトルネックに効かない。存在量は52件、バージョンは1.0未満で、事例もベンダー自身のものに限られる。

### TLA+で実装テストのスクリプトを作る手順

これまでの証拠と整合する手順は次のとおりである。

1. **要求を構造化された自然言語で整理する**：EARS形式などで要求を書き、LLMにそれをTLA+へ翻訳させる。構造化された自然言語（FRETish）を中間表現にすると、時相論理への翻訳精度が1.57倍になったという報告がある（[ARTEMIS, ICSE 2026](https://cs.stanford.edu/~trippel/pubs/mendoza_ICSE26.pdf)）。
2. **検査器で仕様を検査する**：生成した仕様の構文をSANYで、不変条件と時相的な性質をTLCまたはApalacheで検査する。誤りはLLMに返して直させる。
3. **実装のトレースと照合する**：実装に計装を入れ、仕様の変数に対応する状態の更新を記録し、トレース仕様で照合する。不一致は、仕様の誤りか実装のバグのどちらかなので、人が判定する。
4. **小さなアルゴリズムはテストを生成する**：小さく閉じたアルゴリズムでは、TLCで振る舞いを列挙して単体テストを生成する方式を併用する。
5. **リリースの関門にする**：Cedarと同じように、仕様の検査とトレース照合が通らなければリリースしない運用にする。そうすれば、Cardanoで起きた仕様と実装の乖離を防げる。

入出力が決定的で、大量の差分テストが必要な部品に限っては、その部品の参照モデルだけをDafny（またはLean 4）で書いて補う。AWS自身も、TLA+・P・Dafny・Leanを用途ごとに使い分けている。

### 残るリスク

この選択には四つのリスクが残る。

- **一発生成の精度が低い**：意味的な正確さは9〜28%と低く、コードに特化したモデルはかえって成績が悪い（[Bisharat et al., arXiv 2606.05792](https://arxiv.org/abs/2606.05792)）。検査器とのループと人による審査は省けない。
- **アダプタのコストがかかる**：トレース照合のアダプタには案件ごとの開発費がかかる。仕様が実装より抽象的すぎると、MongoDBのように頓挫する。
- **検査が有界である**：TLCとApalacheは有限・有界のインスタンスしか検査しない。無限の領域にわたる性質は、TLAPSによる証明か、標本による検査に頼ることになる。
- **国内の前例が乏しい**：社内に説明できる国内の前例は、VDMほど揃っていない。

### 条件によって答えが変わる境界

| 優先する条件 | 選ぶ言語 | 根拠 |
|---|---|---|
| 状態・並行性・時相を含む一般のシステムを、AIでの生成と実装との突き合わせの両方で扱う | **TLA+** | C1・C2が◎、トレース検証の査読済み実績 |
| 入出力が決定的な部品を大量に差分テストし、LLM生成の成功率を最優先する | Dafny（次点はLean 4） | vericoding 82.2%、AWSでの10^15件の差分テスト、Cedar |
| 国内の産業実績と、実行可能な仕様の読みやすさを最優先する | VDM（VDMJ） | FeliCa、活発なOSSツール。LLM支援の効果は自前で確かめる必要がある |
| 鉄道など、認証規格のもとで証明による正しさが要る | B / Event-B | EN 50128系の附属書、CLEARSYのSIL4対応プラットフォーム |
| 非同期のイベント駆動サービスを本番ログで監視したい | P | AWSのPObserve |

### この判断の確度

この判断の確度について、三点述べておく。

- **数値の出典**：調査ノートの数値の多くは、arXivの本文ではなく検索結果の要約から取ったものである。本番の判断の前に、原典で確かめる必要がある。
- **ベンチマークの比較可能性**：LLMの評価は、ベンチマークごとに課題・採点方法・モデルの世代が異なる。異なるベンチマークや証明支援系の成功率は直接比べられないと警告する研究もある（[arXiv 2608.05420](https://arxiv.org/pdf/2608.05420)）。同じシステムの仕様をTLA+・Dafny・VDM・Alloyで書かせ、意図への忠実さを比べた研究は見つからなかった。
- **国内事例**：IPAの報告書などの一次資料を読めていないため、国内事例は少なめに見積もられている可能性がある。

## 結論

「LLMがよく学習している仕様言語」という問いへの答えは、直感に反する。形式仕様言語の範囲では、学習量は生成性能をほとんど予測しない。性能を分けるのは、速い検査器と、現実と照らし合わせる意味的な検査である。TLA+が選ばれるのは、LLMがTLA+を上手に書けるからではない（まだ書けない）。仕様そのものを検査するTLC・Apalacheと、実装と照合するトレース検証という、二つの機械検査が最も揃っているからである。しかも後者は、AIが書いた仕様が意図どおりかを確かめる手段そのものでもある。その結果、「AIで生成しやすい」と「実装をテストできる」という二つの要求が、一つの反復ループにまとまる。この構成なら、自作になる部分は仕様言語ではなく計装とアダプタに移る。だから投資すべき先は、独自の記法ではなく、トレースの書式と計装の約束事である。

次の一手は、代表的なコンポーネントを一つ選んで行う小規模な実地比較である。状態を持つ部分はTLA+で、決定的な関数の部分はDafnyで、それぞれLLMに仕様を書かせる。そのうえで、トレース検証と差分テストで見つかった欠陥の数と、人が審査にかけた時間を測る。モデルの世代交代は速い。PutnamBenchのLean部門は、2024年の1/672から2026年には複数のシステムが672/672に達した（[PutnamBench results](https://github.com/trishullab/PutnamBench/blob/main/docs/results.json)）。そのため、1年半以上前のC3の数字は判断材料として古い。言語の比較は公開ベンチマークに頼り切らず、自社の題材で測り直すのが確実である。
