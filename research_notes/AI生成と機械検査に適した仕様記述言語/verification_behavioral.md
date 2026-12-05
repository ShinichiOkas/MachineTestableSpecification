# 検証ノート：振る舞い・時相系の仕様言語（TLA+ほか）に関する記述の一次資料照合

- 対象レポート：`reports/AI生成と機械検査に適した仕様記述言語.md`（本ノートではレポートを編集していない）
- 範囲：TLA+/PlusCal、Quint、P、SysMoBenchで扱われたAlloy/PAT、Promela/SPIN、mCRL2、Maude、UPPAAL、CSP、FizzBee、および産業界での振る舞い仕様に関する事実主張
- 検証日：2026-12-05。arXivは abs ページと HTML 全文（arxiv.org/html/…）を取得し、本文から数値を照合した。VLDB・NSDI・FM-bench（ACL）は PDF 全文を照合した。
- 読めなかった一次資料：cacm.acm.org、queue.acm.org、dl.acm.org（Cloudflare により 403、または名前解決不可）。このため Brooker & Desai（CACM 2025）と Woodcock & Larsen（Formal Aspects of Computing 2026）は本文を確認できず、該当する主張は「確認不能」とした。CACM 2015（Newcombe et al.）は、Lamport のサイトにある著者版（2014-09-29 付の "Use of Formal Methods at Amazon Web Services"）で照合した。

判定の凡例：確認済み＝一次資料と一致／修正要＝大筋は正しいが数値・範囲・文脈の補正が要る／誤り＝一次資料と矛盾／確認不能＝一次資料を読めない、または探し切れていない

## 照合表

| レポートの節 | レポートの主張（要約・引用） | 判定 | 正しい値・文言 | 一次資料URL | 備考 |
|---|---|---|---|---|---|
| 冒頭 | TLA+のリポジトリ数はPythonの約2万3千分の1 | 確認済み | 2026-12-05 に再取得すると TLA 1,605、Python 37,219,509（比は約23,190） | https://api.github.com/search/repositories?q=language:TLA | Python は同日でも少し変動する |
| 冒頭 | TLA+は形式仕様言語の中で存在量が上位で、LLM生成の評価研究が最も多い | 修正要 | 「振る舞い・時相系の仕様言語の中で最も多い」に限定すべき。2025〜26年のTLA+専用の評価は9本以上ある（2509.23130、2606.05792、2606.06133、2607.13092、2607.23425、2607.25333、2610.29767、2611.02849、2612.04376）。ただしLean・DafnyのLLM研究のほうが数は多い（レポート自身がvericoding、AlgoVeri、VERINA、CLEVER、PutnamBenchなどを引いている） | https://arxiv.org/abs/2607.23425 ほか | 「形式仕様言語全体で最多」とは言えない |
| 冒頭 | TLC・Apalache・TLAPSはTLA+ Foundationのもとで保守されている | 確認済み | Apalache の README に "Apalache has moved to TLA+ Foundation"、tlapm の README に "TLAPS development is managed by the TLA+ Foundation" とある | https://raw.githubusercontent.com/apalache-mc/apalache/main/README.md ; https://raw.githubusercontent.com/tlaplus/tlapm/main/README.md | Apalache が Informal Systems の資金で開発されたのは2020〜2024年 |
| 冒頭 | AWS・Microsoft・MongoDBが、トレース検証とモデルベーステストで実装と仕様を突き合わせ、実際のバグを見つけた査読済みの実績を持つ | 誤り（AWSの部分） | AWSのTLA+利用は設計段階に限られる。AWS自身の論文に "How do we know that the executable code correctly implements the verified design? The answer is that we don't." とある。AWSの実装照合（PObserve）はTLA+ではなくPの仕様を使い、出典は査読論文ではない実務記事（CACM 2025）で、効果の数値もない。Microsoftでは、実装照合はCCF（NSDI 2025、査読あり）が該当する。Cosmos DBの仕様は実装と照合していない（文書と障害の分析）。MongoDBはVLDB 2020が該当する（テスト生成は成功、トレース照合は中止） | https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf ; https://www.usenix.org/system/files/nsdi25-howard.pdf ; https://www.vldb.org/pvldb/vol13/p1346-davis.pdf | 「3社で実装照合の査読実績」と書くなら、AWSを外してCCFとMongoDBに限定すべき |
| 冒頭／最終節のリスク | 2026年の最良モデルでも、一発で意味的に正しいTLA+を書ける割合は9〜28% | 修正要 | 最良モデルの一発生成は、名前一致で採点すると16〜28%（TLA+-Benchのexecution採点でOpus 4.5が16%、2606.05792のGPT-5が26.9%で26課題、ALIASのOpus 4.8が28.3%）。振る舞いで採点するとOpus 4.8は38.4%（90課題）。インタフェース名を与えると26%。2606.05792の段階的プロンプトではDeepSeek-R1 8Bが53.8%（14/26）。「9%」はALIASのGPT-5（最良モデルではない）か、オープンモデル全体を合算した8.6%に当たる | https://arxiv.org/abs/2607.23425 ; https://arxiv.org/html/2610.29767 ; https://arxiv.org/html/2606.05792 | 反対方向の注意：TLA+-Benchは、素の正答率が実力を約2.5倍過大評価しており、合格300件中ミューテーション検査を通るのは5件（1.7%）だとしている |
| LLM節 | TLA+に専用の評価が2025〜2026年に少なくとも6本ある | 確認済み | 上の9本を確認（いずれも arXiv abs が実在） | https://arxiv.org/abs/2606.06133 ; https://arxiv.org/abs/2607.25333 ; https://arxiv.org/abs/2611.02849 ; https://arxiv.org/abs/2612.04376 | |
| LLM節 | Bisharat et al.：30モデル・205仕様の評価 | 修正要 | 30モデル（オープン25はプロンプト戦略4種で2,600実行、商用5はfew-shotのみで130実行）。205はデータセット全体で、評価に使ったテスト集合は26仕様 | https://arxiv.org/abs/2606.05792 | 掲載先はICSOFT 2026（pp.39–50） |
| LLM節 | 構文検査（SANY）の最高合格率は26.6% | 誤り | 26.6%は、オープン25モデルをfew-shotで実行した結果の合算（173/650）。単一モデルの最高はQwen3:30bの88.5%（23/26）で、商用ではGPT-5が100%（26/26）、Claude Sonnet 4.5が92.3% | https://arxiv.org/html/2606.05792 | 表3・表5・表6 |
| LLM節 | モデル検査（TLC）を通る意味的な合格は最高8.6% | 誤り | 8.6%は、オープン25モデルを段階的プロンプトで実行した結果の合算（56/650）。単一モデルの最高はDeepSeek-R1:8bの53.8%（14/26、段階的）。商用モデル（few-shot）はGPT-5が26.9%、Claude Sonnet 4.5とHaiku 4.5がいずれも11.5% | https://arxiv.org/html/2606.05792 | 論文の概要の "up to 8.6%" は合算値。TLA-Prover（2606.06133）もこれを "best baseline" と書き写している |
| LLM節 | 意味的に正しい出力は段階的なプロンプトでしか得られない | 修正要 | これはオープン25モデルの実験だけに当てはまる。商用モデルはfew-shotでもTLC合格がある（GPT-5は7/26）。さらに、few-shot・HC・FIMのTLC失敗は97.2〜99.2%が実行環境側の失敗（EXTENDSしたモジュールの解決失敗、状態ディレクトリの衝突）で、戦略間の比較は交絡している | https://arxiv.org/html/2606.05792 | 表4。この論文は根拠として弱い |
| LLM節／リスク | コードに特化したモデルはかえって成績が悪かった | 確認済み | 著者は "Code-specialized models consistently underperform due to negative transfer" と主張している | https://arxiv.org/abs/2606.05792 | 上の実行環境側の失敗という注意がそのまま当てはまる |
| LLM節 | TLA+-Bench：最良モデルは既定で約16%、インタフェース名を与えると約26% | 確認済み | 最良はClaude Opus 4.5（構文合格87%、正答16%、名前を与えると26%）。GPT-5は4%、Gemini 2.5 Proは10%。オープンモデルは最大1%。システム仕様100件で、各1サンプル | https://arxiv.org/html/2607.23425 | 失敗の73〜74%は設定の名前の束縛ミス（GPT-5とOpus 4.5の場合。Gemini 2.5 Proは束縛47%・構文41%） |
| LLM節 | ALIASでは、識別子を改名して暗記の影響を探ると、Claude Opus 4.8の正答率が28%から18%に下がった | 修正要 | 数値は正しい（28.3%→18.2%、111課題、各5サンプル）。ただし論文の結論は、下落の大半は説明文に出てこない名前を要求する採点方式から来ているというもの。振る舞いで採点するとOpus 4.8は38.4%→35.3%（−3.1pt、95%信頼区間は0を含む）で、GPT-5は0ptになる | https://arxiv.org/html/2610.29767 | このままでは暗記が主因と読めてしまうので補足が要る |
| LLM節 | JS-SAM：全モデルが、JavaScriptとTLA+の両方で構文的に正しい仕様を書いた | 修正要 | 実験3（最前線モデル4つ、spinlock）では正しい。しかし同じ実験で、TLCまで通ったTLA+仕様は4本中1本だけで、JS-SAMは4本すべてだった（CHOOSEの落とし穴とTLCの設定が原因）。結論は "contract shape first, prompt second, language nowhere" で、TLA+の遷移関係の形で書いたJSはTLA+と同等の忠実度だった | https://arxiv.org/html/2607.13092 | 単著の事例研究で、著者はSAMパターンの考案者 |
| LLM節／最終節 | 構文はほぼ解決済み／TLA+では構文の誤りはすでにほぼ解消されている（Quintを退ける根拠） | 修正要 | SysMoBenchの著者のブログ（2026年5月、新世代の11モデル）では構文はほぼ100%。一方でICLR論文本文には "LLMs constantly introduce syntax errors" とあり、Etcd Raftでは基本エージェントの4モデル中3つが、修復を3回許しても構文で落ちた。TLA+-Benchの構文合格は最前線モデルで63〜89%、オープンモデルで7〜29%、ALIASでOpus 4.8は約81%。主な失敗は構文よりも、TLCの設定・名前の束縛・実行時エラーにある | https://arxiv.org/html/2509.23130 ; https://www.sigops.org/2026/can-llms-model-real-world-systems-in-tla/ | 「ほぼ解消」は言い過ぎ。最前線モデルが実システムを扱う課題で、構文はおおむね通る、程度の表現にとどめるべき |
| LLM節 | SysMoBenchは同じ実システム群でAlloyとPATも試した | 誤り | Alloy・PATはAsterinas Spinlockの1システムだけで、基本モデル化エージェント、4モデル×各3回の予備評価（付録B）。Alloyは行動の概念がないため、実行時の指標を作り替えている | https://arxiv.org/html/2509.23130 | |
| LLM節／表／最終節 | AlloyとPATの生成物は、ほぼ全件が構文・型検査で落ちた | 確認済み（標本は小さい） | Alloyで構文を通ったのはGPT-5の1件だけで、実行時の得点は0%。PATは全件が構文で落ちた。"nearly all generated models failed at the parsing or type-checking stage" | https://arxiv.org/html/2509.23130 | 同じ論文の追試では、小規模なAlloy修復課題でClaude-Sonnet-4とGPT-5が既報の最高値73.7%を上回り、PAT-Agentの課題ではコンパイル成功率84.6%だった。Alloy・PATが苦手なのは大きな実システムの課題に限られる |
| LLM節 | 著者らは「TLA+が依然として実用的な選択」と結論した | 確認済み | 原文："TLA+ remains the practical choice and can benefit from AI-driven techniques (existing LLMs are less familiar with Alloy and PAT)" | https://arxiv.org/html/2509.23130 | 著者はAlloy・PATの弱さを "much less popular than TLA+" であること、つまり学習量の差に帰している |
| LLM節 | FM-benchの著者は、TLA+やCoqの仕様はACSLより長く、生成しにくいと述べた | 修正要 | 論文が述べているのは、証明断片の生成でACSL（平均34.92%）が最も良く、Dafny（15.97%）がそれに続き、TLA+やCoqなど他の言語は不十分だということ。理由として、ACSLとDafnyの構文がC・C#・Javaに近いことを挙げている。「長い」という記述は、読んだ範囲には見当たらない | https://aclanthology.org/2025.acl-long.1310.pdf | 課題は証明断片の生成で、意図から仕様を書く課題ではない |
| 表（TLA+行） | Linguistに登録、Stack v1には無い | 確認済み | Linguistでは `TLA`（.tla、language_id 364）。Stack v1の370言語表にTLAはない（Alloy、Isabelle、Leanはある）。Stack v2の言語ラベルにはTLA、Alloy、Promelaがある | https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/languages.yml ; https://github.com/bigcode-project/bigcode-dataset/blob/main/language_selection/programming-languages-to-file-extensions.json | |
| 表（TLA+行） | 自然言語→仕様のTLC合格は8.6%（30モデル中の最高）〜28%（Opus 4.8） | 誤り | 30モデル中の最高はDeepSeek-R1 8Bの53.8%（段階的プロンプト）か、GPT-5の26.9%（few-shot）。8.6%は合算値。TLA+-Benchの最良は16%（名前を与えると26%）、ALIASのOpus 4.8は28%（振る舞い採点で38%） | https://arxiv.org/html/2606.05792 | |
| 表（Alloy行） | システム記述ではほぼ全件不合格 | 確認済み（標本は小さい） | 1システム×4モデル×3回の結果 | https://arxiv.org/html/2509.23130 | |
| 表（Quint行） | Linguist未登録 | 誤り | QuintはLinguist v9.6.0（2026-06-08）で登録された（`.qnt`、language_id 562056483）。9.4.0と9.5.0には無く、9.6.0、9.7.0、9.8.1には有る。GitHubで言語がQuintのリポジトリは52件で、この件数自体が登録されていることを前提にしている | https://raw.githubusercontent.com/github-linguist/linguist/main/lib/linguist/languages.yml ; https://rubygems.org/gems/github-linguist/versions/9.6.0 | 元ノートは古い9.4.0で調べていた。同じ表の「52件」と矛盾している |
| 表（Quint行） | 公開ベンチマークなし | 確認済み | arXiv APIを `abs:Quint AND LLM` などで検索して0件 | https://export.arxiv.org/api/query?search_query=abs:Quint | 企業による道具（Quint LLM Kit）はある |
| GitHub件数 | TLA+ 1,605、Alloy 1,384、Quint 52 | 確認済み | 2026-12-05の再取得でも同じ値 | https://api.github.com/search/repositories?q=language:Alloy | |
| 除外表 | 並行・実時間に特化したモデル検査（Promela/SPIN、SMV/nuXmv、UPPAAL、CSPm/FDR4、mCRL2）にはLLM評価がない | 修正要 | UPPAALにはUPPAAi（arXiv 2610.40042、2026年10月）があり、LLMとの対話でモデル化・検証する7事例を報告している（定量ベンチマークではない）。CSP系ではPAT（CSP#）にPAT-Agent（ASE 2025、40システム）があり、SysMoBenchの追試ではコンパイル成功率84.6%。Promela、NuSMV/nuXmv、mCRL2、CSPm/FDRについては、arXiv API検索で直接の評価は見つからなかった | https://arxiv.org/abs/2610.40042 ; https://arxiv.org/abs/2509.23675 | 「ない」ではなく「乏しい（定量評価はPAT以外にほぼない）」とすべき |
| 除外表 | 商用利用に別ライセンスが要るものがある | 確認済み | nuXmvは "only for non-commercial or academic purposes"。FDR4は "only freely available for academic teaching and research"。UPPAALは学術機関の非商用以外は商用ライセンスが必要（安定版5.0.0、開発版5.1.0-beta6）。mCRL2はBSL-1.0 | https://nuxmv.fbk.eu/license.html ; https://cocotec.io/fdr/ ; https://uppaal.org/downloads/ | |
| 除外表 | Maude・FizzBee：LLM評価がなく、ツールが停滞しているか一つの研究室に依存している | 修正要 | Maudeは活発に更新されている（alpha166が2026-10-28、3.5.1が2025-07-10）。LLMでMaudeベースのモデルを生成する応用研究（LL-Verifier、arXiv 2609.10537）もある。FizzBeeも活発（最終push 2026-12-02、Apache-2.0）だが、研究室ではなく一社・個人の開発である。FizzBeeのLLM評価は見つからなかった | https://raw.githubusercontent.com/maude-lang/Maude/master/NEWS ; https://arxiv.org/abs/2609.10537 | 「停滞」は両者とも当たらない |
| C2比較 | TLA+はZF集合論とTLAの上に、集合・関数・列、∀/∃、CHOOSE、非決定的な次状態関係、含意としての詳細化、弱・強公平性を持つ | 確認済み（出典が弱い） | 内容は標準的な事実。ただし引用しているTLA+ホームページは目次にすぎない。公平性と「実装＝含意」はHigh-Level Viewのページで確認できたが、集合論やCHOOSEの一次資料は本検証では照合していない | https://lamport.azurewebsites.net/tla/high-level-view.html | 引用は "Specifying Systems" に差し替えるべき |
| C2比較 | Azure Cosmos DBは5つの整合性レベルの厳密な定義をTLA+仕様に委ねている | 確認済み | 原文："The precise definitions of the five consistency levels … using the TLA … specification language are provided in the azure/azure-cosmos-tla GitHub repo" | https://learn.microsoft.com/en-us/azure/cosmos-db/consistency-levels | |
| C2比較 | Hackettらの約390行のクライアント視点の仕様は、活性10個・安全性14個を検査し、強整合性が原子的レジスタを詳細化することも確かめた | 確認済み | 390 LOC。"10 liveness properties and 14 safety properties across the 4 distinct data consistency levels"。詳細化は、強整合性の読み書きをTLA+の関数への原子的な読み書きに対応づける CosmosDBLinearizability で検査している | https://arxiv.org/html/2210.13661 | 仕様の作成には2人月かかった |
| C2比較 | QuintはTLAの意味論を型付きのプログラマ向け構文で包んだ言語である | 確認済み | 原文："alternative surface syntax for specifying systems in TLA (the logic)"、"state-of-the-art type checking" | https://raw.githubusercontent.com/quint-co/quint/HEAD/quint/README.md | |
| C2比較 | Pは通信する状態機械としてシステムを書き、仕様を大域モニタとして書く | 確認済み | 原文："model their system designs as communicating state machines"。P Monitors／global invariants | https://p-org.github.io/P/casestudies/ ; https://p-org.github.io/P/advanced/pobserve/pobserve/ | PはAWSで2019年から開発されている（P文書がCACM 2025を引用） |
| トレース検証 | Cirstea・Kuppe・Merzらは、Java計装API、TLA+演算子、TLCスクリプトでトレース検証を制約付きのモデル検査に帰着させた。選んだ変数の更新だけを記録すればよい。適用したすべてのプログラムで食い違いが見つかった | 確認済み | 著者はCirstea、Kuppe、Loillier、Merz。SEFM 2024（LNCS、pp.126–143）。事例は2相コミット、KVストア、EWD998、Raftの2実装、CCF | https://arxiv.org/abs/2404.16075 ; https://link.springer.com/chapter/10.1007/978-3-031-77382-2_8 | 食い違いには、実装の近道（バグ）のほかに、仕様が厳しすぎる場合や原子性の粒度の不一致も含まれる。すべてが実装バグというわけではない |
| トレース検証 | CCF：モデル検査・シミュレーション・トレース検証の組み合わせで、バグ6件（安全性5、活性1）を見つけた | 確認済み | 表2の6件。すべて本番に影響する前に修正された | https://www.usenix.org/system/files/nsdi25-howard.pdf | 最初のバグはTLCのモデル検査で見つかった。6件すべてをトレース検証で見つけたわけではない |
| トレース検証 | トレース仕様は元の仕様に行番号の変数を加えたもので、トレースの末尾まで到達できなければ不一致と判定する | 確認済み（簡略化） | Trace仕様は元の仕様の行動を再利用し、現在のトレース行 `ln` と一致するときだけ行動を有効にする。トレースの振る舞いの集合と仕様の振る舞いの集合の交わりが空なら無効と判定する | 同上 | Trace仕様は約400行。トレース検証の導入時にTrace仕様へ88件、合意仕様へ107件の変更が入った |
| トレース検証 | トレース検証で重大な安全性バグを捉えたことが、追加投資につながった | 確認済み | 原文："Commit advance on AE-NACK … led to increased investment in trace validation" | 同上 | |
| トレース検証 | MongoDB：2020年、既存C++サーバでのトレース照合は、手書きテスト5件と乱択テスト1件に適用した段階で「労力に見合わない」として打ち切られた | 確認済み | 2人で10週間かけた後に中止した（"not worthwhile"）。5件中4件のトレースが、実装と仕様の2つの食い違いのため仕様違反になった | https://www.vldb.org/pvldb/vol13/p1346-davis.pdf | |
| トレース検証 | Realm Syncでは仕様の全振る舞いからC++単体テストを生成し、分岐網羅100%を達成した | 確認済み（範囲の明示が要る） | 配列操作の合併規則にある86分岐のうち86分岐（100%）。条件は3クライアント・3要素の配列で、4,913テスト。手書きテストは21%、AFLによるファジングは92%だった。工数は1人で1か月（TLA+ 795行、Go 755行） | 同上 | 実際のバグ（ArraySwap/ArrayMoveの無限再帰）は、C++を写したTLA+をモデル検査して見つかった。テスト生成で見つかったものではない |
| トレース検証 | 成否を分けたのは言語ではなく、仕様の粒度が実装の観測できるイベントに合っていたかどうかである | 確認済み | 論文の結論："MBTC was impractical … because we lacked a close correspondence between the MongoDB Server implementation and RaftMongo.tla" | 同上 | |
| トレース検証 | MongoDBはその後も適合性検査の取り組みを公表している | 確認済み | 2025-06-02付のブログ。内容は2020年の振り返りと関連研究の紹介が中心で、新しい定量結果はない | https://www.mongodb.com/company/blog/engineering/conformance-checking-at-mongodb-testing-our-code-matches-our-tla-specs | 著者は、適合性検査を "a serious problem that needs to be solved before TLA+ goes mainstream" とし、研究試作が標準ツールになることを望むと書いている |
| 残りの候補 | Quint ConnectでRust実装にシナリオを再生できる。crates.ioの累計は約15.6万 | 確認済み | 155,856件（うち直近90日で145,493件）、v0.1.2 | https://crates.io/api/v1/crates/quint-connect ; https://raw.githubusercontent.com/quint-co/quint-connect/HEAD/connect/README.md | 直近に集中しており、CIによる取得の可能性がある |
| 残りの候補 | Quintの事例はベンダー自身のものに限られる | 確認不能 | 本検証では独立した事例を探していない | — | |
| 残りの候補 | PObserveは計装なしでサービスのログを仕様のモニタと照合できる | 確認済み（条件付き） | 原文："does not require any additional instrumentation"。ただし構造化されたサービスログと、利用者が書くログパーサが前提になる | https://p-org.github.io/P/advanced/pobserve/pobserve/ | |
| 残りの候補 | PObserveは2023年にAWSで作られ、効果の数値は公開されていない | 確認不能 | 2023年という年は、検索結果に表示されたCACM 2025の要約でだけ確認できた。PObserveの文書には数値はない | https://cacm.acm.org/practice/systems-correctness-practices-at-amazon-web-services/ | CACMは本文を取得できなかった |
| トレース照合節 | SysMoBenchは実システム11件で採点し、重みは構文0.15・実行時0.15・トレース適合0.35・不変条件0.35 | 確認済み | README："Canonical aggregate weights are 0.15, 0.15, 0.35, and 0.35"。11システム。ICLR 2026 | https://github.com/specula-org/SysMoBench | |
| （ノートのみ） | SysMoBench：構文ほぼ100%、トレース適合約46%、不変条件約41% | 確認済み（出典が違う） | ICLR論文本文にこの平均値はない。出典は著者らのSIGOPSブログ（2026年5月、新世代11モデルで再実行）："average around 46% on conformance and 41% on invariant, compared to near-perfect scores on syntax"。実行時は30〜92% | https://www.sigops.org/2026/can-llms-model-real-world-systems-in-tla/ | ブログ自身が「原論文の数値とは異なる」と注記している |
| 海外の実績 | AWSは早くからTLA+を使い、DynamoDBでは技術者一人が約2週間で言語を習得して仕様を書いた | 確認済み | 原文："Since 2011 …"、"T.R. learned TLA+ and wrote a detailed specification of these components in a couple of weeks"。一般論として "Engineers from entry level to Principal … useful results in 2 to 3 weeks" | https://lamport.azurewebsites.net/tla/formal-methods-amazon.pdf | 照合したのは2014年の著者版。CACM 2015の版は取得できなかった |
| 海外の実績 | AWSは2025年時点でもTLA+・P・PBT・決定的シミュレーション・障害注入を組み合わせている | 確認不能 | Crossrefの書誌（Brooker & Desai、CACM、2025-05-29公開）は確認した。本文は取得できず、検索要約ではP、PObserve、PBT（ShardStore）、ファジング、障害注入が触れられている | https://api.crossref.org/works/10.1145/3729175 | 検索要約によれば、同記事は「2010年代初めに利用が最初のチームの外へ広がると、多くの技術者がTLA+の習得に苦労した」と書いているらしい。要確認 |
| 海外の実績 | Cosmos DB：仕様を書く過程で文書の誤りを2件見つけ、28日間続いた優先度の高い障害の根本原因の説明に役立てた | 確認済み | 原文："two key issues in Cosmos DB's public-facing documentation"、"a 28-day high-priority outage within Microsoft Azure"（Cosmos DBに依存する別のAzureサービスで起きた障害。顧客が26日後に発見し、28日間で数千のサブスクリプションに影響した） | https://arxiv.org/html/2210.13661 | 実装照合ではない |
| 海外の実績 | 2023年4月にLinux Foundation傘下でTLA+ Foundationが発足した | 確認済み | 2023-04-21。発足時の会員はAWS、Oracle、Microsoft | https://techcrunch.com/2023/04/21/linux-foundation-launches-new-organization-to-maintain-tla/ | |
| 海外の実績 | ApalacheはCAV 2026でツール論文を発表した | 確認済み | "The TLA+ Model Checker Apalache"（Otoni, …, Konnov）、CAV 2026、LNCS | https://link.springer.com/chapter/10.1007/978-3-032-32519-8_8 | レポートのリンク先はdl.acm.orgだが、DOIはSpringerのもの |
| 海外の実績 | Apalacheは2026年10月にv0.62.3を公開した | 修正要 | v0.62.3は2026-10-01で正しいが、その後に0.62.4（2026-10-12）と0.63.0（2026-11-09）が出ている。ライセンスはApache-2.0 | https://raw.githubusercontent.com/apalache-mc/apalache/main/CHANGES.md | 「最新はv0.63.0」とすべき |
| 海外の実績 | TLA+ Foundationの助成によるFuzzTLAは、TLA+のツール群に110件の問題（うちApalacheが17件）を見つけた | 修正要 | 110件の内訳は、Apalache 57件（うち誤判定17）、TLC 26件（うち誤判定4、1件は競合状態）、SANY 4件、Manyan 21件、Community Modules 2件。誤判定は合計22件。財団の助成は確認した | https://arxiv.org/html/2612.06013 | 査読前の単著プレプリント（2026-12-03）。著者のKonnovはApalacheの共著者 |
| 学習コスト | AWSを批判的に検証した論文は「急な学習曲線と、適切な抽象度の選び方の難しさ」を挙げ、AWS自身は2〜3週間で習得したと報告していることも記している | 確認不能 | 書誌はWoodcock & Larsen、Formal Aspects of Computing 38(4)、2026-10-16公開（Crossref）。概要では、公開証拠は選択的で普及率・費用対効果・ROIを支えず、生存者バイアスがありうるとしている。引用された句は本文が読めず照合できなかった。2〜3週間という数字そのものはAWSの2014年版で確認した | https://api.crossref.org/works/10.1145/3815784 | レポートは「Formal Methods in Industry, ACM」としか書いていない。誌名と著者を明記すべき |
| 国内事例 | トレタのTLA+/PlusCal記事、Finatextの試用記事 | 確認済み | トレタ（hden、note）。Finatextは2026-06-24公開の試用記事で、Gobra・Alloyと比べて検討している | https://note.com/hden/n/nf7098496da0f ; https://zenn.dev/finatext/articles/52a31182887493 | |
| 最終節 | Quintはバージョンが1.0未満 | 確認済み | 0.35.0（2026-11-27）、Apache-2.0、全64版 | https://registry.npmjs.org/@informalsystems%2Fquint | |
| 最終節 | TLCとApalacheは有限・有界のインスタンスしか検査しない | 確認済み | FuzzTLAの説明では、Apalacheは振る舞いの長さとデータ構造の大きさを有界にしてSMTで解く。Bisharatらも、TLCは有限状態のインスタンスに限られると明記している | https://arxiv.org/html/2612.06013 | |
| 最終節 | AWS自身もTLA+・P・Dafny・Leanを用途ごとに使い分けている | 確認不能 | CACM 2025の本文は読めなかった。PがAWSの主要チームで使われていることはP文書で確認した | https://p-org.github.io/P/casestudies/ | Dafny・Leanは本検証の範囲外 |

## (a) TLA+推奨を変える、または弱める訂正

1. **AWSを「TLA+でトレース検証やモデルベーステストを行い、査読済みの実績がある企業」に数えているのは誤りである。** AWSの一次資料（2014年版、CACM 2015の元）は、コードが設計どおりかは「分からない」と明言している。AWSで実装との照合を担っているのはPのPObserveで、出典は数値のない実務記事である。TLA+で実装照合の査読済みの実績があるのは、CCF（NSDI 2025）、MongoDB（VLDB 2020、成功1件と中止1件）、SEFM 2024の研究事例に限られる。C5・C6の「◎」の根拠はその分細くなり、AWSでログによる適合性検査を実際に回しているのは**P**のほうになる。この点で、レポートが「参考」にとどめたPの位置づけは過小評価されている。
2. **「TLA+では構文の誤りはほぼ解消済みなので、Quintの利点は主なボトルネックに効かない」という論証が崩れる。** TLA+-Benchの構文合格は最前線モデルでも63〜89%で、GPT-5とOpus 4.5では失敗の7割超がTLCの設定の名前の束縛で、Gemini 2.5 Proでは構文の失敗が41%ある。SysMoBenchの論文本文も「構文エラーを常に持ち込む」と書き、JS-SAMではTLCまで通ったTLA+は4本中1本だった。加えて、表の「QuintはLinguist未登録」は誤りである（v9.6.0で登録済み）。Quintを退けた理由のうち二つが弱まる。ただし、Quintが実際に有利だという証拠もない。
3. **Alloy・PATに不利な証拠は予備評価にすぎない。** 1システム×4モデル×各3回の結果で、ベンチマーク自体がTLA+向けに作られ、Alloyでは指標を作り替えている。同じ論文の追試では、小規模なAlloy修復課題やPAT-Agentの課題でLLMは高得点を出している。Alloyを不利と見る方向は変わらないが、「Alloyのほぼ全件が落ちた」を決定的な根拠として扱うのは過大である。
4. **検査器の信頼性。** FuzzTLAでは、Apalacheの問題は17件ではなく**57件**（うち誤判定17）で、TLCにも誤判定が4件ある。ツール群全体の誤判定は22件になる。レポートの中心論点は「検査器の判定をLLMとの反復に使う」ことだが、その判定に誤判定がありうる点（特にApalache）はC4の「◎」に注記すべきである。
5. **学習コスト（C7）とAWSの実績（C6）の根拠が弱まる可能性がある。** CACM 2025は、検索要約によれば「利用を広げると多くの技術者がTLA+の習得に苦労した」と書いており、これがPを作った動機とされる。Woodcock & Larsen（FAC 2026）の概要は、AWSの公開証拠は選択的で、生存者バイアスもありうるとしている。どちらも本文を確認できていないので、確定させてから記述すべきである。
6. **LLMの数値の訂正は、むしろTLA+に有利な方向に働く。** 「最高8.6%」「最高26.6%」は合算値で、最良モデルではGPT-5がTLC 26.9%、DeepSeek-R1 8Bが53.8%（26課題）、Opus 4.8が振る舞い採点で38%になる。「9〜28%」は過小評価である。一方、TLA+-Benchによれば合格の多くは空疎で、素の正答率は実力を約2.5倍過大に見せる。数値を直す際は、この二点を併記すべきである。

## (b) レポートが触れていない重要な証拠

**TLA+に有利な証拠**
- **Specula（arXiv 2607.25333、SysMoBenchと同じグループ）。** LLMエージェントがTLA+仕様を自律的に作り、48のOSSで249件のバグを見つけた。複数の企業で使われているという。
- **SIGOPSブログ（2026年5月）。** SpeculaはSysMoBenchの現行課題で、トレース適合と不変条件の両方で満点を取る。Claude CodeやCodexのようなエージェントは、すでに実システムのTLA+モデル化に強いとも書いている。一発生成の9〜28%という枠組みは、エージェントによる反復の現状を表していない。
- **検証器に導かれた修復（arXiv 2612.04376）。** GPT-4oで、TLCに通る仕様が20/100から88/100に、性質まで満たす仕様が19/100から75/100に増えた。条件は1要求・1回の修復の試行で、レポートが前提にしている反復ループを支持する。
- **AWS 2014年版。** AWSはAlloyを試し、入れ子のレコードを含む動的な列のような豊かなデータ構造を表せず、表現力が足りないと判断してTLA+を選んだ。Alloyを最終候補に残すなら触れるべき一次証拠である。
- **同じ課題での直接比較。** SysMoBenchのSpinlockでは、同じ基本エージェントでTLA+は4モデルすべてが構文・実行時100%、トレース適合80〜100%だったのに対し、Alloy・PATはほぼ0だった。
- **導入の工数。** MongoDBのテスト生成は1人で1か月、生成テストの分岐網羅は100%で、手書きテストは21%、AFLは92%だった。Cosmos DBの仕様は2人月、CCFのTrace仕様は約400行で、CIに組み込まれている。Cirsteaらは「既存コードへの計装はかなり素直だった」と書いている。

**TLA+に不利な証拠、または注意点**
- **合格の質。** TLA+-Benchでは、合格30件のうち実質的な合格は12件で、ミューテーション検査を通ったのは300出力中5件だった。2612.04376では、TLCに通った88件中87件で、生成された設定ファイルが不変条件を検査していなかった。検査器に通っただけでは意図どおりとは言えないという注意は、TLA+自体にも強く当てはまる。
- **言語の違いは小さいという結果。** JS-SAMでは、TLA+の遷移関係の形で書いた素のJavaScriptがTLA+と同じ忠実度（100%）を出した。結論は「契約の形が最も効き、次がプロンプトで、言語は効かない」である。単著の小規模研究だが、「TLA+でなければならない」という主張への反証になりうる。
- **学習量が効いているという著者自身の解釈。** SysMoBench（Alloy・PATが弱いのは普及度の差）、SIGOPSブログ（構文の高得点は学習データにTLA+の例が多いため）、FM-bench（ACSLとDafnyの優位は主流言語との構文の近さ）、Bisharat（幻覚は学習データの偏りから来る）は、いずれも学習量や構文の親しみやすさが効くと述べている。レポートの「学習量は生成性能をほとんど予測しない」とは逆方向で、これはQuintやPのような主流言語に近い構文の言語に有利な論点にもなる。
- **AWSは実装との対応を確かめていない。** AWS 2014年版は、コードが検証済みの設計を実装しているかは分からないと書き、アサーションで補うとしている。
- **MongoDBのトレース照合の失敗は単なる一例ではない。** 10週間かけて1つの仕様も照合できず、仕様を増やしても1つあたりの費用は下がらないと見積もって中止した。MongoDBのDavisは2025年に、適合性検査は「TLA+が主流になる前に解決すべき深刻な問題」で、道具はまだ研究の試作段階だと書いている。
- **Bisharatの数値は評価の仕組みに歪められている。** few-shot・HC・FIMのTLC失敗の97〜99%は実行環境側の失敗だった。「段階的プロンプトでしか通らない」「コード特化モデルは悪い」といった結論の根拠として弱い。
- **ALIASは暗記を否定的に結論している。** 改名による下落の大半は採点方式によるもので、振る舞いで採点すると下落は約3ptだった。レポートの書き方では暗記の証拠のように読めてしまう。
- **他の言語にもLLMの研究はある。** UPPAALにはUPPAAi、PAT（CSP#）にはPAT-Agent、MaudeにはLL-Verifierがある。「LLM評価がない」として除外した系統の一部には、少なくとも事例レベルの研究がある。

## 読めなかった資料と追加確認の候補
- Brooker & Desai, CACM 2025（cacm.acm.org／queue.acm.org）：TLA+の習得に苦労したという記述、PObserveの2023年、TLA+・P・Dafny・Leanの使い分け。
- Woodcock & Larsen, Formal Aspects of Computing 38(4), 2026（dl.acm.org）：「急な学習曲線」の引用と、AWSの2〜3週間への言及。
- CACM 2015 の本文（照合は2014年の著者版で代用した）。
