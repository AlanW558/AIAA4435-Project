# Final Presentation — shared presentation plan

> Current authority: **v0.6 (2026-11-29)** at the end of this document for evaluation scope and the proposed results-page regrouping. Retain the confirmed 8-minute, 12-slide structure and accepted slide-specific refinements. Earlier scopes (including the old 26-item natural questionnaire) are historical; v0.6 does not mean the PPT or SUS collection is already updated.

版本：v0.4；更新：2026-11-25。
状态：八部分结构 confirmed；用户要求正文约10页、每部分最多约2页、页面标题使用短语。当前有效页面方案为文末 v0.4，具体文案 proposed / 待用户审阅；v0.3的29页方案已被替代。
确认依据：用户“我认可这个结构……把这八个部分细化成完整的演讲大纲……先不写完整演讲稿”。
用途：后续英文演讲稿与幻灯片共用本计划，不分别维护互相偏离的大纲。

## Brief and constraints

- 英文演讲；本计划用中文解释，保留英文标题和术语。
- 暂不考虑总时长；Demo 计入，Q&A 不计入。
- 听众暂按课程教授、TA 和同学；具体评分 rubric 尚未提供。
- 目标：让听众理解研究问题、选择性澄清的设计依据、可运行系统、评价方法及证据边界。
- 不写完整演讲稿，不制作幻灯片；不预设最终实验结果。
- 必须解释 IV、DV、任务、交互回合、反馈单位和两种评价设计的区别。
- 时间/字数预算：S01–S08 全部 deferred（用户要求先不限制时长）。后续总时长确定后先扣 Demo 非讲述时间，再分配英文讲述字数，避免重复扣除边讲边演示的时间。
- 中心问题：When should a VR tutor ask before acting?
- 论证主线：对话式定制的机会 → 用户表达/确认/恢复的困难 → 澄清与直接执行的取舍 → Selective 方案及系统 → 受控比较和连续体验 → 证据、边界与改进。
- 中心表述目前是研究目标，不是已证明结论：帮助用户在调整 tutor 时兼顾意图匹配、可理解反馈和控制，探索何时询问有帮助。

## Requirements map

| 需求 | 来源 | 对应部分 |
| --- | --- | --- |
| 八部分结构 | 用户确认 | S01–S08 |
| 原文、问题发现、想法与实现 | 用户原始结构 | S02–S04 |
| Demo 纳入演讲 | 用户补充 | S05 |
| 详细定义实验和 IV/DV | 用户补充 | S06，S07 回答对应问题 |
| 结果、贡献、局限和未来方向 | 用户原始结构 | S07–S08 |
| 先大纲，暂不写稿、不限时长 | 用户最新要求 | 所有部分 |

## Evidence register

以下路径相对于仓库；原始论文在仓库外，仅作为本机文献源，不复制发表方全文。

| ID | 材料 | 用途及边界 |
| --- | --- | --- |
| M01 | `Docs/Project/Proposal/AIAA4435_Initial_Proposal.pdf` | 原研究标题和动机；早期实验计划不能冒充最终执行 |
| M02 | `/Users/alanwong/Desktop/IAI/week2/Immersive_Tailoring_of_Embodied_Agents_Using_Large_Language_Models.pdf` | Bellucci et al., IEEE VR 2025；VR 内通过对话调整 agent 的研究起点。选必要相关论点，不讲全部架构、不把它写成当前 Selective 规则的来源 |
| M03 | `Docs/FormativeStudy/conversational_tailoring_formative_study_analysis.md` | N=22 汇总；Q3 分母18；第16.3、18节含关键描述性发现 |
| M04 | `Docs/FormativeStudy/conversational_tailoring_questionnaire_revised.md` 及 `conversational_tailoring_questionnaire_researcher_notes.md` | 情境题和自报数据的实际含义 |
| M05 | `Docs/AppearanceExperiment/Results/2026-10-21/问卷结果与完整分析.md` | N=15、实际固定顺序 N→E→A→S，主观结果与局限；不能混用 Midterm 的模拟人数示例 |
| M06 | `Docs/AppearanceExperiment/Study/materials/protocol.md`、`Docs/AppearanceExperiment/Study/survey/unified_questionnaire.md` | 第一次外观实验的计划/测量；实际执行以 M05 核验为准 |
| M07 | `Docs/TutorPersonalization/Study/FINAL_USER_STUDY_DESIGN_4_STRATEGIES.md` | 主设计 v1.7，任务、5/26题、工具来源和访谈 |
| M08 | `Assets/Project/Resources/Tutor/StudyTaskSequence.json`、`StudyQuestionnaires.json` | 实际加载的任务/问卷版本，须与最终收集数据对应 |
| M09 | `Docs/TutorPersonalization/INTERACTION_MODES.md`、`STUDY_FLOW_INTEGRATION.md` | 双模式、统一展示、交互流程；比旧阶段行为说明优先 |
| M10 | `Backend/tutor_policy.py`、`tutor_comparison_service.py`、`tutor_session.py` | 实际策略规则、共同轮次和执行边界；不称经过校准的不确定性估计 |
| M11 | `Docs/TutorPersonalization/Study/STUDY_DATA_PERSISTENCE_CONTRACT.md`、`STUDY_DATA_PERSISTENCE_IMPLEMENTATION.md`、`DIALOGUE_LOGGING.md` | 参与者/会话/结果版本、草稿与最终提交、日志/导出 |
| M12 | `Docs/TutorPersonalization/STAGE_4_UNITY_STT.md`、`STAGE_4_UNITY_TTS.md`、`STAGE_4_PLAYBACK_AUDIT.md`、`STUDY_SPEECH_RECOVERY_ACCEPTANCE.md`、`GITHUB_DELIVERY.md` | 语音与工程验证；测试通过不等同于用户体验有效 |
| M13 | `Assets/Project/Scenes/TutorFreeTestDesktop.unity` / `TutorFreeTestVR.unity` / `TutorComparisonDesktop.unity` / `TutorComparisonVR.unity` | 最新 Demo/实验场景；新截图和录像待制作 |
| M14 | 最终研究有效数据及分析报告：待提供/核验 | 不使用工程测试问卷或 mock 输出代替参与者结果 |

## S01 — Opening: When Should a VR Tutor Ask Before Acting?

目的：建立一个具体问题，让听众先理解交互取舍。

内容顺序：
1. 展示 tutor 和一句示意请求，例如“Make this feel more friendly.”，说明可能涉及措辞或声音等不同修改。
2. 提出两个代价：直接执行可能不符合用户意图；每次确认可能增加不必要的交流。
3. 给出中心问题与一句项目范围：VR tutor 的对话式定制与澄清策略。
4. 简短交代团队与路线，不把开场扩展为文献介绍。

材料：M01、M13；示意请求明确标为说明性示例，不当作真实参与者引语。
视觉：同一请求的 Ask / Act 两条路径，搭配系统截图。
听众 takeaway：关键不仅是“能否修改”，还包括“如何决定是否先问”。
范围排除：不开场宣称 Selective 最好，不展示完整实验设计或代码。
衔接至 S02：从这个取舍追问，它是否来自已有研究和实际用户需求。
时间/字数：待定。幻灯片映射：待定。

## S02 — Background and Problem Framing

目的：把文献、用户需求与本项目范围连接起来。

内容顺序：
1. 原始文献：Bellucci 等在 VR 内通过对话动态调整 embodied agent，说明 immersive tailoring 的价值；选与表达、理解反馈、修改可靠性有关的发现。延迟是背景，不声称本项目以算法降低延迟为主要贡献。
2. Formative Study：简述 N=22、问卷目的与自报/情境性质，不罗列全部题目。
3. 建议选择三组证据：10/18 表示用语言描述修改困难；19/22 倾向可观察证据而非仅有 agent 确认；15/22 偏好误改后的局部修复。需要时加入15/22在含糊情境偏好澄清，替换而非无节制增加图表。
4. 将证据映射到设计要求：帮助理解意图；让结果可以看/听/检查；保留状态并支持局部恢复。
5. 收敛问题：已有工作展示了对话式定制的可能，本项目进一步研究如何安排澄清与执行，并支持用户检查与纠错。不要推断“领域没有澄清研究”。

材料：M01–M04。原论文若复用图片须注明来源；优先自行绘制研究关系图。
视觉：3行“Evidence → Design implication”表，标清不同分母与情境。
听众 takeaway：需求有依据，澄清/反馈/恢复是连贯设计，而非零散功能。
范围排除：不把意向偏好当实际行为或客观等待阈值，不完整复述原论文。
衔接至 S03：这些需求形成哪些可研究的问题，以及采用什么方案。
时间/字数：待定。幻灯片映射：待定。

## S03 — Research Questions and Proposed Approach

目的：明确研究目标、四策略及 Selective 的工作假设。

内容顺序：
1. 建议 RQ1（英文表述待措辞确认）：How do clarification strategies differ in perceived task outcomes, interaction experience, and user preference during VR tutor customization?
2. 建议 RQ2：How do users experience continuous, open-ended customization with Selective, and what interaction difficulties emerge?
3. 介绍四策略在“支持的定制请求”上的差别：Always Act 直接采用候选；Always Ask 执行前确认/澄清；Native 由共同框架内的 LLM 决定；Selective 按显式规则选择询问/执行。
4. 解释 Selective 的代表性触发：历史引用不明确、可能覆盖既有偏好、候选导致实质不同结果；受支持的小幅可逆调整可直接执行。明确请求如果不存在触发因素可执行。
5. 区分普通知识问答、已有澄清答复、直接控件与定制请求；不是每句话都机械地要求确认。
6. 界定贡献归属：文献启发、团队的规则适配/系统集成/评价设计分别说明。当前规则不是训练出的最优策略，也没有经过校准的概率阈值。
7. 简述项目演变：先在外观任务中实践策略，随后扩展到四属性与完整连续交互；早期研究结果在 S07 展开。

材料：M01、M05、M07、M10。M01中的三条件等早期计划不代替当前四条件。
视觉：四策略决策表＋一条 Selective 决策示例。
听众 takeaway：比较的是何时询问的策略，Selective 的预期收益需要实验检验。
范围排除：不把“自主 Native”描述为工具或记忆更多的另一个系统，不展示未经验证的置信度数值。
衔接至 S04：解释如何让这些策略在同一系统中执行、显示并被用户修正。
时间/字数：待定。幻灯片映射：待定。

## S04 — System Design and Implementation

目的：说明设计如何落实，重点讲与研究问题有关的机制。

内容顺序：
1. 用户交互闭环：语音 → STT/转写复核 → 意图与候选解释 → 策略判断 → 必要澄清 → 状态更新 → 文字/声音/外观反馈 → 检查与修复。
2. 四属性的可操作定义：speech rate 相对模型默认语速；reply length 为信息构成而非固定句数；tone 为 friendly 等语言风格；voice 为离散音色选项。外观是另一类修改目标，不是第五种交流属性。
3. 反馈与恢复设计：短句试听帮助感受声音、速度、风格，不验证 reply length；对话与修改历史支持回看，局部撤销保持其它变化。
4. 架构图：Unity/XR 前端、后端编排与状态、对话模型、ASR/TTS API、数据记录。说明已接入的真实能力，避免供应商列表喧宾夺主。
5. 两种模式：自由测试可切换；研究任务固定模式。比较模式共享初始请求/起点、分支独立；后续普通输入作用于四分支，澄清答复只给其所属分支。
6. 统一展示：每轮等所需澄清和处理结束，才展示新结果，降低提前结果对澄清表达的影响；不称完全消除了偏差。
7. 实验支持：功能面板与任务/问卷面板分离；数据记录绑定匿名身份和结果版本，草稿、最终提交、未完成分开。

材料：M08–M13；最近本机面板截图可参考，但最终配图要以实际演讲版本重录。
视觉：一个系统流程图＋带少量标注的界面图。
听众 takeaway：策略、反馈与恢复形成完整闭环；比较工具和连续体验用途不同。
范围排除：文件目录、环境变量、HTTP细节、逐条测试清单放备用材料；不把539项工程测试当作用户研究证据。
衔接至 S05：用实际操作展示这条交互闭环。
时间/字数：待定。幻灯片映射：待定。

## S05 — Demonstration

目的：让听众看到策略行为与用户体验，不逐个按钮导览。

内容顺序：
1. 简短定位画面：tutor、控制面板；仅需要时显示实验面板。
2. 主案例：同一请求与起点进入四策略；展示至少一个待澄清分支，完成必要回复后统一开放结果；切换查看/试听，解释差异来自策略及后续澄清。普通请求不是预设录入的研究结果。
3. 辅助案例：Selective conversation 中一次连续调整或局部恢复，说明用户无需一直比较四份结果。
4. 若有必要，展示一份已完成评价的保存/下一题作为研究流程证据，避免现场填写整套问卷。
5. 示范应服务于明确目标：共同输入、询问/执行的区别、可观察结果、历史/局部恢复。若时长需压缩，优先保留主案例及一个修复结果。

材料：M13＋本轮新制作的短录像/操作脚本（待补）。旧 Appearance 视频只能标注为早期原型，不能伪装最新系统。
演示约束：先试跑确认真实输出；不编造各策略必然行为；相同结果照常保留；准备已验证版本录像备份，明确是录制；不得出现密钥或真实参与者可识别数据。
听众 takeaway：看懂用户和系统分别做什么，以及两种模式为什么存在。
范围排除：Demo不作为策略优劣的证据，示例不代表所有任务。
衔接至 S06：一个成功案例不足以评价方案，需要系统化的比较和连续使用评估。
时间/字数：暂不定；Demo计入演讲；Q&A不计入。

## S06 — Evaluation Design

目的：用清晰定义解释研究如何回答 RQ，而非只展示流程截图。

### S06a. 三阶段研究的分工

Formative（需求依据，已在S02介绍）→ 第一次外观实验（早期探索证据）→ 最终四属性比较与自然模拟（当前评价设计）。三者使用不同材料/样本/程序，单独报告，不合并为一组实验。

第一次外观实验简述：15人、同人四条件、实际固定 N→E→A→S，四项主观评分和策略偏好。不得用原计划平衡顺序替代实际顺序。最终研究参与者人数、设备和实际完成范围须依据 M14 填写，不能照搬早期15人或工程账号数。

### S06b. 受控比较的 IV、任务因素与控制条件

| 定义 | 操作化 |
| --- | --- |
| 主要 IV：Interaction strategy | E/A/N/S，within-participant / within-task comparison |
| Task domain | speech rate / reply length / tone / voice；领域因素，是否做交互效应分析另定 |
| Scenario category | C1明确目标；C2程度/定性描述；C3不同解释；C4历史/偏好/局部恢复。任务设计类别，不保证互斥/完全同构或实际表达一定含糊 |
| 数量 | 4属性×4情境×2题＝32任务；每题4策略结果；先熟悉流程 |
| 共同输入 | 同一初始STT文本、共同基线和公开历史、共同能力范围；澄清回复按分支绑定 |
| 展示 | 后台并行，所需澄清结束后统一揭示；一次只播放一份音频，可切换/重听 |

“并行”不等于没有呈现顺序、位置、学习或记忆影响；不宣称全程盲测。实际查看路径和模型/材料版本如已记录可用于解释，具体统计方案尚需确定。

### S06c. 任务与评价单位

- Task：一个研究者给出的目标及保持要求，参与者自由用英文表达，不必须照读。
- Turn：一次请求或一次澄清回复；一个任务可多回合。
- Branch evaluation：对某任务某策略的最终所评价状态与经历进行反馈，绑定版本；初次结果与修复后结果区分。
- Participant：重复测量的关联单位；32×4＝128份反馈/人，不是128个独立受试者。

### S06d. DV 与测量

四属性每策略五题：Perceived task fulfilment 分类；Perceived task ease 1–7；Perceived control 1–7；Clarification appropriateness 1–7；Overall satisfaction 1–7。属性末四次偏好＋比较总体一次偏好，属于另一评价范围。

分类达标为主观感知，不叫客观正确率；语速不进行实际波形/时长精度测量。明确无法判断、未作答、显式跳答和技术缺失不同。SEQ/SASSI等为部分题项设计参考，不将改编题包装成完整验证量表；不对五题求一个混合总分。

### S06e. 自然模拟

单条件 Selective 连续开放交流；方向性引导，不规定固定参数或分阶段，外观和对话属性可随时修改。没有策略比较这个 IV，用户自主选择不当作随机操纵。

段末26题：8项项目反馈（含目标分类与过程诊断）、SUS10题、UEQ-S8题。打断感在此评价；SUS保留1–5和计分，UEQ-S按独立量表解释，不把26题全部相加。未发生澄清时按问卷选项单列。可选五选二访谈在结束后补充，定位为局限/未来方向材料。

### S06f. 过程与分析边界

注册/熟悉 → 四属性任务及每属性偏好 → 总体比较偏好 → 休息/重置 → S自然交流 → 26题 → 可选访谈。任务结果不是自动判成功；问卷保存、最终提交与下一题区分。

日志记录参与者STT文本和模型输出、状态/结果版本，问卷口述确认后保存文本、不保存参与者录音。参与者反馈仍是主要结果，日志用于关联和解释；额外澄清次数/修复次数/时长若作为DV，须先冻结定义及缺失处理。

分析计划采用保留参与者与任务关联的重复测量思路；具体检验/模型、主要指标及多重比较处理须在正式分析前确定，不承诺未设计的完整多因素模型。正式样本、时长、分配、数据排除与完成情况以实际材料补充。

材料：M05–M12；实际样本/执行信息 M14 待核验。
视觉：三阶段研究图；IV/DV表；一个任务示例；两条实验流程及评价单位示意。
听众 takeaway：哪些是比较因素、测量结果、任务背景，以及两部分各自能够回答什么。
范围排除：不朗读32任务/全部问卷；完整题库、逐题来源、评分公式和字段表放备用页。
衔接至 S07：按这些研究问题和指标报告结果，而不是按问卷题号展示。
时间/字数：待定。幻灯片映射：待定。

## S07 — Results and Interpretation

目的：让每个主要发现都有证据，明确现有结果和待补结果。

### 已有：第一次外观实验

M05可支持：S相对A的主观打断/努力较低；E的打断感低于S；S偏好7/15、E5/15、N1/15、A0/15、无明确偏好2/15。S票数最多，但不是超过半数，也不能说全面优于N。控制感/满意度均值较高不等同于校正后显著优势。

建议显示一张偏好人数图、一张必要的配对评分/方向图，以及固定顺序/样本边界的简注。保持原分析方向、分母和校正口径，不重新挑选显著结果。强调不同用户可能愿意先看执行结果再修正。

### 待补：最终四属性比较

按RQ1组织：感知达标与难易 → 控制/澄清适切性/满意度 → 各属性偏好及总体偏好；仅在有足够证据时讨论任务领域/情境差异。报告实际有效N、完成任务范围、缺失、差异和不确定性，而不只比较均值。

可采用参与者配对点图、分布图或任务领域小图；分类达标与数值评分分开。设计情境与实际口述不一致时不能隐瞒。

### 待补：Selective自然体验

按RQ2组织：目标感知、交流体验与打断、SUS、UEQ-S、典型困难。问卷与一个匿名对话案例互相解释，因果归因保持克制。访谈可补充对问题的解释，不能将随机抽到不同问题的人简单按提及人数当发生率。

统一呈现单位：“Finding → Evidence → Interpretation → Boundary”。无差异、负面发现和混合结果也应保留。尚无已核验最终数据时，保留分析框架，实际演讲明确标为计划/进行中，不生成结果图或结论数值。

材料：M05、M14。本轮只核对已有汇总报告，未重新计算原始问卷。
听众 takeaway：研究发现是有条件的权衡，最终评价能支持的结论有范围。
衔接至 S08：从具体发现归纳系统贡献、设计启示、局限和下一步。
时间/字数：待定。幻灯片映射：待定。

## S08 — Discussion, Contributions, and Conclusion

目的：回答开场问题，区分工程贡献和研究证据，留下清晰结论。

内容顺序：
1. 回答RQ1/RQ2：用最终证据支持的简洁表述；如果结果未完成，只总结已知探索性发现和系统成果。
2. 贡献候选：可运行的语音VR定制系统；明确的选择性澄清/历史/恢复机制；同请求比较与连续体验结合的评价实现；研究发现只有收集分析后才能列为实证贡献。
3. 设计启示：澄清成本与误改/修复之间的取舍；用户需可观察结果和局部纠错；先执行后修正可能是合理偏好。区分“数据支持”与“团队解释/未来假设”。
4. 局限：小样本与既往经验；旧外观固定顺序；新比较的反复查看/标签/位置影响；预设情境不保证实际歧义；主观达标无客观音频验证；自然模拟单策略；ASR/LLM/TTS及网络差异；任务量、疲劳和长期使用不足。只报告最终实际适用项。
5. 未来方向逐一对应证据：个体化澄清偏好、长期状态保持、调整规则、降低操作/等待负担、更自然的比较和长时部署；不把未来设想伪装已有功能。
6. 收束回开场：良好的定制体验需要恰当的询问时机，以及让用户检查和修正结果的能力；关于Selective是否更好，严格按结果限定。

材料：M03、M05、M07、M09–M14。
视觉：贡献/边界/下一步对应表；结尾一条经结果校准的 takeaway。
范围排除：不重复所有功能、不新引入未经展开的统计结论、不宣称“首次/最优/全面优于”。
衔接：结束正式演讲，进入单独Q&A。
时间/字数：待定。幻灯片映射：待定。

## Open issues and handoff

1. 完整八部分大纲已获确认；v0.2的RQ英文措辞与具体Demo案例等待用户审阅。
2. 总时长、讲者分工、评分rubric、页数限制未定；当前不预算时间。
3. 最终研究真实样本、运行版本、任务完成范围、分配/查看顺序、缺失处理和结果材料待提供/核验；本计划不推断已经完成。
4. 最终Demo录制、最新截图、完整自然交流示例待制作；确定实际使用桌面还是头显画面及备用方式。
5. 需要根据实际后续修改核对主设计与代码：尤其旧文档的分支单独修复描述与当前共同轮次行为，演讲以实际冻结版本为准。
6. 原文贡献与本项目贡献需在正式英文稿逐条核对来源；除已读原始论文外，proposal参考文献不自动视为已完整审阅。
7. 主设计里的来源/计分说明可支持问卷介绍；若在演讲精确引用标准量表原文/基准，正式制稿时回查原始来源。

Artifacts：script = not started；deck = not started；demo = pending。本文件为两者未来共用的计划。仅本地保存，本轮不自动提交或推送GitHub。


## v0.2 — RQ wording and representative demo proposal

本节为2026-11-25细化建议，不是完整讲稿，不改变研究题库或运行程序；本轮没有执行模型、录制Demo或验证下列具体请求的实时表现。

### Proposed RQ wording

**RQ1 — Strategy comparison**

How do clarification strategies differ in perceived task outcomes, interaction experience, and user preference during VR tutor customization?

- perceived task outcomes：完成情况分类，而非客观正确率。
- interaction experience：任务难易度、控制感、澄清适切性、满意度。
- user preference：属性末与比较总体偏好；不新增每题偏好。
- 主证据：最终四属性四策略比较。早期外观研究提供独立探索性证据，不与新研究合并。
- 属性/情境差异可作为后续分析维度，不在主RQ中承诺完整多因素分析。
- 简短幻灯片标签：Comparing outcomes, experience, and preference。

**RQ2 — Continuous Selective experience**

How do users experience continuous, open-ended customization with Selective, and what interaction difficulties emerge?

- 主证据：Selective自然情境、26题问卷、文本日志和可选访谈。
- 解释范围：感知目标达成、交互诊断、可用性、体验品质及困难。
- 单条件评价，不回答Selective是否比其他策略更自然或打断更少。
- 简短幻灯片标签：Understanding continuous use and its difficulties。
- 访谈只问五选二；个体未被问到某题不代表没有相关问题。日志可提供行为线索，不自动成为冻结好的次数/时长DV。

### Demo structure: two segments, three decision moments

**Segment A — Four-strategy comparison：明确请求＋含多种可能解释的请求。**

A1. Clear request: avoiding unnecessary confirmation

- 来源：语速 R1-1。共同起点rate=1.20，其他属性固定。
- 演示者建议表达：“Set your speaking speed to 90 percent of the default speed. Keep the other settings unchanged.”
- 明确基准为模型默认；目标0.90，不是当前1.20的90%（1.08）。1.08对照可作Q&A，不必再演一遍。
- 按相同输入运行四策略；显示实际澄清状态，回答所需问题后统一开放结果；展示0.90状态与前后同句试听。
- 在候选解释正确且无其它触发时，E/S应直接执行，A先确认；N按真实决策展示。实际须预演核验，不以规则意图冒充模型结果。
- 即使四种最终结果一致，本例仍能展示达到相同结果所经历的交互区别；不声称它们最终一定有差异。

A2. Ambiguous goal: when clarification can help

- 来源：R3-2。独立重置为rate=1.15、length=Detailed；不要继承A1不同分支历史后宣称共同起点完全一致。
- 用户目标：通过减慢语速让解释更好跟上，保留细节；此目标只供演示者/观众理解，不作为额外私有信息发送给模型。
- 建议表达：“Could you make the explanation easier to follow?”
- 可能解释包括减慢语速或减少回答信息；展示实际生成的解释/问题，不预写或替换模型提问。
- 若系统确实询问，针对该分支的实际问题表达：“I want a slower pace, but please keep the full explanation.” 或选择实际对应选项。
- 所有澄清处理完毕后统一查看结果；比较采用的修改和是否保留Detailed，音频逐一播放。
- 不预设E一定改错、N一定询问、S一定询问；S是否询问取决于实际候选与规则触发。如本次只有一种实质解释，解释其真实行为，不硬插澄清问题或称其为歧义失败。
- 本例说明为何澄清可能有帮助；不能据此声称S总体更优。

**Segment B — Selective conversation：连续定制与局部恢复。**

B1. Continuous customization and local repair

- 进入独立Selective会话，明确模式转换，与比较分支的历史分开。起点外套蓝色，准备一次实际回答。
- 可先用Play sample展示选音色/语速，强调固定短句不测reply length；无需逐个播放五个音色。
- 建议请求1：“Use a friendly tone and include a short explanation of the main point. What is active recall?” 展示语气/信息构成及真实回答。
- 建议请求2：“Change your jacket to green.” 展示外观更新，同时检查已设置的交流属性仍保留。
- 建议请求3：“Restore the previous jacket colour, but keep my current voice and response settings.” 展示恢复蓝色与保留当前音色/速度/语气/回答设置，并用修改记录核对。
- 若语音局部恢复未按预期执行，真实显示问题；已有历史/撤销控件可作为明确标注的手动恢复路径，不能伪装成语音成功。
- 该段是演讲演示脚本建议，不是给自然情境参与者新增的固定任务。

### Presentation and verification choices

- 优先让观众看到请求、是否询问、修改结果、保持/恢复状态；不连续播放四份冗长回答。
- 三个时刻分别服务于“无需每次询问”“必要时澄清”“持续可控与修复”。不要变成全功能导览。
- 保留真实输出与事件记录；演示脚本只规定演示者意图和操作，不规定模型台词。
- 选择固定版本预演并记录；录制片段可作主要展示或现场故障备用，正式采用哪种形式尚待决定。
- 所有Demo记录标为演示/工程数据，与研究参与者结果分离。
- A1/A2的固定例句仅供演讲预演；正式研究仍按任务目标允许参与者自由表达。
- A2涉及LLM解释，须预演确认可读性与稳定性；本节不构成已通过验证的运行脚本。


## v0.3 — Archived 29-slide storyboard (superseded by v0.4)

用户明确要求先做逐页PPT规划，因此允许在完整英文稿之前建立storyboard；本轮不生成PPT、不进行模板选择或视觉验收。后续制作时须核对模板和演讲稿；不将本次文字规划称为已完成幻灯片。

总量：29页主讲，另加1页Q&A；参考文献和备用页不计入29页。八部分分别为1/4/3/4/3/5/5/4页。无需额外插入章节封面。总时长与逐页观看时间仍待确定，不因页数自行假设演讲分钟数。

文本规范：
- 标题优先给出观点或明确问题；实证结果未核验时用中性描述，不预写优胜结论。
- 图上节点用关键词；定义/主张用有主语的短句；示例请求保留自然英文原句。
- 两个RQ是必要长文本；其余页面一般不放超过两行的解释段落。详细理由、流程例外、统计方法置于讲述/备用页。
- 英文页面正文不混用中文。中文备注仅用于团队规划，不作为页面内容。
- 每页一项主目的；正文按内容约20–60词，RQ和变量表可适当增加。数字/关键词不是越少越好，必须保留足以理解的上下文。
- 正式制作参考标题32–40pt、正文24–28pt，引用仍需可读；不缩小字号容纳额外段落。实际以模板、投影距离和渲染检查调整。
- 结果页的方括号是编辑占位，不是正式演讲文字；无数据时明确状态，不画模拟结果图。
- 素材用证据表M01–M14定位；每页必要短引用放页脚，完整文献放参考页。不会将本机未提供的日志、外部论文全文打包上传。
- 英文稿尚未开始，以下页码映射到相应S节内容单元；精确稿段ID留待写稿时绑定。

### Slide 01 / S01 — When Should a VR Tutor Ask Before Acting?

文本形式：短标题＋请求气泡＋关键词。页面目的：支持S01，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Conversational customization of embodied tutors in VR
- “Make this feel more friendly.”
- Act immediately? Ask first?

图表/版式：当前tutor大图；同一句请求分成Ask/Act两条示意路径，团队名/课程作为页脚。

来源：M01/M13。

口头补充与边界：解释开场取舍，不声称示例来自参与者。引向已有研究。

### Slide 02 / S02 — Conversation Makes In-World Customization Possible

文本形式：观点标题＋一句解释＋关键词。页面目的：支持S02，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Users can adjust an embodied agent through conversation without leaving VR.
- Behavior · Responses · Appearance

图表/版式：自绘 User → Conversation → Embodied agent 图；不用未核对版权/图号的原论文截图。页脚 Bellucci et al., IEEE VR 2025。

来源：M02。

口头补充与边界：口头介绍原文与项目联系，不说原文发明当前Selective规则。

### Slide 03 / S02 — Expressing a Change Is Only Part of the Problem

文本形式：短句对比。页面目的：支持S02，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Express the intention.
- Understand what will change.
- Check and repair the result.

图表/版式：三个交互节点与问题标记；页脚注明Conceptual synthesis，不伪装实测过程。

来源：M01/M02/M04。

口头补充与边界：连接文献挑战与formative调查动机。

### Slide 04 / S02 — Formative Findings Motivate Feedback and Local Repair

文本形式：数值＋短解释。页面目的：支持S02，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- 10/18 reported difficulty describing the desired change.
- 19/22 preferred observable evidence over agent confirmation.
- 15/22 preferred local repair after an unintended change.
- Exploratory survey: N = 22; item-specific denominators.

图表/版式：三张数据卡，每张显示分子/分母和解释；不是三个同分母百分比柱子。

来源：M03 §16.3/18、M04。

口头补充与边界：解释问卷情境和自报边界，不把意向当观察到的行为。

### Slide 05 / S02 — Three Requirements Guide the Design

文本形式：关键词＋完整短句。页面目的：支持S02，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Clarify intention — Resolve differences that matter.
- Make outcomes inspectable — Let users see or hear the change.
- Support local repair — Preserve changes the user wants to keep.

图表/版式：Evidence → Requirement三行对应图，箭头连接上一页发现与设计要求。

来源：M03/M07。

口头补充与边界：需求推导是团队设计解释；引向研究问题。

### Slide 06 / S03 — Two Research Questions Guide the Evaluation

文本形式：本套唯一主要长文本页。页面目的：支持S03，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- RQ1: How do clarification strategies differ in perceived task outcomes, interaction experience, and user preference during VR tutor customization?
- RQ2: How do users experience continuous, open-ended customization with Selective, and what interaction difficulties emerge?

图表/版式：两块文本卡：Strategy comparison / Continuous use；突出关键词，不再加大段解释。

来源：M07、v0.2建议。

口头补充与边界：RQ措辞仍待确认；下一页定义被比较的策略。

### Slide 07 / S03 — Four Strategies Differ in When They Ask

文本形式：对照表短句。页面目的：支持S03，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Always Act — Apply the supported default candidate.
- Always Ask — Confirm or clarify before applying a change.
- Native — Let the base LLM choose within the shared framework.
- Selective — Ask when explicit decision rules are triggered.
- Shared capabilities and execution framework.

图表/版式：四行对照表；使用文字标签区分策略，配色不暗示优胜。

来源：M07/M10。

口头补充与边界：限定supported customization requests，不把所有普通知识问答算入Always Ask。

### Slide 08 / S03 — Selective Uses Context to Decide Whether to Ask

文本形式：规则标签＋边界短句。页面目的：支持S03，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Unclear reference?
- Possible preference override?
- Materially different outcomes?
- Ask when needed; act when no clarification trigger applies.
- Rule-based policy, not a calibrated uncertainty estimator.

图表/版式：简化决策图；支持性检查与小幅可逆修改标为分支注记，避免把三条简化为全部源码。

来源：M10。

口头补充与边界：小幅可逆例外按真实规则解释，不宣称最优阈值；引向实现。

### Slide 09 / S04 — Customization Forms an Inspectable Interaction Loop

文本形式：流程关键词。页面目的：支持S04，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Speak → Review transcript → Interpret → Decide
- Clarify if needed → Apply → Inspect → Repair

图表/版式：一个闭环流程图，STT/TTS以必要小标签解释；询问与执行箭头回到同一反馈节点。

来源：M09/M10/M12。

口头补充与边界：不讲HTTP和文件结构。

### Slide 10 / S04 — Four Attributes Shape the Tutor’s Responses

文本形式：四块定义短文本。页面目的：支持S04，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Speech rate — Speed relative to the model default.
- Reply length — Key points, reasons, and supporting detail.
- Tone — Wording style, such as friendly or professional.
- Voice — A choice among available voices.
- The fixed sample previews voice, rate, and tone—not reply length.

图表/版式：四属性控件真实截图＋四个定义标注；试听边界放下沿可读位置。

来源：M07/M08/M13。

口头补充与边界：语气不等于任意声学情绪控制；外观另属定制目标。

### Slide 11 / S04 — One System Supports Interaction and Traceable Evaluation

文本形式：架构标签＋一句说明。页面目的：支持S04，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Unity / XR interface
- Backend: interpretation, strategy, and state
- Dialogue model · ASR / TTS services
- Dialogue logs · Questionnaires · Recovery
- Model credentials remain on the backend.

图表/版式：四模块架构图与数据流；突出后台状态/策略职责，不堆品牌logo。

来源：M09/M11/M12。

口头补充与边界：日志只说明支持追溯，不将工程测试数当研究发现。

### Slide 12 / S04 — Comparison and Continuous Use Serve Different Purposes

文本形式：左右两组关键词＋一句边界。页面目的：支持S04，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Four-strategy comparison: shared input, isolated branches, joint reveal.
- Selective conversation: one policy, continuous interaction.
- Free testing allows switching; study tasks fix the mode.

图表/版式：左右截图；比较侧画共享输入和四分支屏障，自然侧画连续对话。

来源：M09/M13。

口头补充与边界：强调澄清回复只进入相应分支；引向Demo。

### Slide 13 / S05 — Demo 1: A Clear Request

文本形式：目标＋请求原句。页面目的：支持S05，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Start: 1.20× default speed
- Target: 0.90× default speed
- “Set your speaking speed to 90 percent of the default speed. Keep the other settings unchanged.”
- Watch: confirmation steps and the resulting setting.

图表/版式：录像/现场画面占主要区域，边缘短任务卡；结局以真实预演为准。

来源：M07 R1-1、v0.2 Demo A1。

口头补充与边界：解释0.90不是1.08；四结果可相同，过程可不同。

### Slide 14 / S05 — Demo 2: One Goal, Different Possible Changes

文本形式：原句＋意图短句。页面目的：支持S05，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- “Could you make the explanation easier to follow?”
- User’s intention: slow the pace and keep the detail.
- Watch: clarification, joint reveal, and retained detail.

图表/版式：录像；屏幕注明用户意图仅给观众/演示者，未额外给模型；不预制模型问句。

来源：M07 R3-2、v0.2 Demo A2。

口头补充与边界：每轮重置共同起点；不预设E失败/S询问或成功。

### Slide 15 / S05 — Demo 3: Restore One Change, Keep the Others

文本形式：步骤标签＋恢复原句。页面目的：支持S05，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Adjust response style → Change jacket colour → Restore colour
- “Restore the previous jacket colour, but keep my current voice and response settings.”
- Watch: local repair and retained settings.

图表/版式：Selective连续会话录像；前后外观和修改历史，只标主要保持项。

来源：M09/M13、v0.2 Demo B。

口头补充与边界：这些是演讲脚本建议，不强加给自然研究参与者；引向评价设计。

### Slide 16 / S06 — Three Studies Provide Different Types of Evidence

文本形式：三阶段短文本。页面目的：支持S06，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Formative study — Needs and expectations; N = 22.
- Appearance study — Early strategy experience; N = 15.
- Final study — Attribute comparison and Selective-only continuous use.
- Final-study sample and completion: [verified N and scope].

图表/版式：三阶段研究图；新研究N保留编辑占位，讲述实际状态；旧研究实际固定N→E→A→S以小注标出。

来源：M03/M05/M07/M14。

口头补充与边界：不合并样本；若仍未完成最终研究，改称Planned final evaluation。

### Slide 17 / S06 — Strategy Is the Primary Independent Variable

文本形式：IV/任务因素表。页面目的：支持S06，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Primary IV: clarification strategy — Always Act, Always Ask, Native, Selective.
- Task domains: speech rate, reply length, tone, voice.
- Scenario categories: explicit goals; qualitative changes; alternative interpretations; history and preferences.
- 4 domains × 4 scenarios × 2 tasks = 32 tasks.

图表/版式：三层表，区别IV与任务领域/情境；标注Within-participant comparison。

来源：M07/M08。

口头补充与边界：情境不保证互斥或实际含糊；不承诺未经设计的全因子分析。

### Slide 18 / S06 — Each Task Starts from a Shared Request and State

文本形式：流程关键词＋单位声明。页面目的：支持S06，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Task goal → Shared starting state → One spoken request
- Branch-specific clarification → Joint reveal → Compare and evaluate
- 32 tasks × 4 strategies = 128 branch evaluations per participant.
- Repeated evaluations are not independent participants.

图表/版式：泳道图；画共同输入和各自澄清，再合流到揭示/评价。

来源：M07/M09/M11。

口头补充与边界：解释Task/Turn/Evaluation，后续修复与初次快照区分。

### Slide 19 / S06 — We Measure Perceived Outcomes and Interaction Experience

文本形式：DV表＋限定短句。页面目的：支持S06，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Task fulfilment — Categorical response.
- Task ease · Control · Clarification appropriateness · Satisfaction — Four 1–7 ratings.
- Strategy preference — After each attribute and after all four.
- Perceived fulfilment is not an objective accuracy measure.

图表/版式：五题示意小卡＋指标表；SEQ/SASSI改编来源放页脚，不贴完整问卷。

来源：M07 §6/M08/M11。

口头补充与边界：不混合求总分；缺失/无法判断分开，参与者与任务关联保留。

### Slide 20 / S06 — Naturalistic Interaction Evaluates Selective as a Whole

文本形式：自由流程＋量表块。页面目的：支持S06，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- One continuous, open-ended Selective conversation.
- Adjust response settings and appearance at any point.
- 26 items: 8 project-specific items + SUS (10) + UEQ-S (8).
- No strategy-comparison IV in this module.

图表/版式：自由对话环与结束反馈三块；项目题注明含分类/不同量尺；Optional interview置后方。

来源：M07 §11/M08。

口头补充与边界：解释SUS/UEQ-S完整工具与SASSI/NASA启发单题的区别；不跨工具总分。

### Slide 21 / S07 — The Appearance Study Revealed a Trade-off

文本形式：证据观点＋边界。页面目的：支持S07，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Selective received lower interruption ratings than Always Ask, but higher ratings than Always Act.
- Selective was preferred by 7/15 participants; Always Act by 5/15.
- Exploratory evidence: N = 15; fixed order N → E → A → S.

图表/版式：左：打断评分分布/配对图，从已分析数据制作；右：偏好人数条形图S7/E5/N1/A0/No preference2；不画缺失误差线。

来源：M05 §§1/5/6/8。

口头补充与边界：不能叫因果优势；7/15不是绝对多数；不将均值最高当显著。

### Slide 22 / S07 — Final Study: Perceived Task Fulfilment and Ease

文本形式：结果标题待数据后改成准确观点。页面目的：支持S07，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Perceived task fulfilment
- Perceived task ease
- [Insert a verified finding, with its scope.]
- [Valid participants, completed tasks, and missing responses]

图表/版式：分类达标比例图与难易评分分布；无法判断独立列示；没有数据时用标注框不画假柱子。

来源：M14 pending。

口头补充与边界：不得把128反馈当独立样本；参与者任务嵌套的分析先冻结。

### Slide 23 / S07 — Final Study: Control, Clarification, and Satisfaction

文本形式：3个图标签＋结论占位。页面目的：支持S07，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Perceived control
- Clarification appropriateness
- Overall satisfaction
- [Insert the supported cross-strategy finding.]

图表/版式：三个同量尺小图，保留个体/分布及合适不确定性；不做综合雷达总分。

来源：M14 pending。

口头补充与边界：有无差异都报告；统计口径一致，校正/区间定义清楚。

### Slide 24 / S07 — Final Study: Preferences Across Attributes

文本形式：图标签＋结论占位。页面目的：支持S07，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Speech rate · Reply length · Tone · Voice
- Overall comparison preference
- [Insert the verified preference pattern.]

图表/版式：四属性与总体五行分类偏好图；并列偏好与无明确偏好单列或清楚编码，不把多选票冒充互斥百分比。

来源：M14/M11 pending。

口头补充与边界：总体不包含自然单策略体验；偏好与评分可能不同。

### Slide 25 / S07 — Selective in Continuous Use: Experience and Difficulties

文本形式：指标卡＋匿名案例占位。页面目的：支持S07，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- SUS usability score: [verified value and valid n]
- UEQ-S: pragmatic quality / hedonic quality
- [Verified interaction difficulty]
- [Short anonymized dialogue excerpt]

图表/版式：量表摘要卡＋一条真实过程案例；项目题必要诊断以一项实际发现展示。

来源：M14/M07 pending。

口头补充与边界：SUS0–100非百分比；UEQ-S两维−3至3；无总混合分，不能推断比其他策略更好。

### Slide 26 / S08 — What the Project Contributes

文本形式：贡献陈述短句。页面目的：支持S08，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- A working voice-based VR customization system.
- An explicit policy for clarification, state retention, and local repair.
- An evaluation workflow linking strategy comparisons with continuous-use feedback.
- [Add an empirical contribution only after final analysis.]

图表/版式：三层贡献图；数据证据成熟后替换/去除占位，不虚构第四项贡献。

来源：M09/M10/M11/M14。

口头补充与边界：明确系统、方法实现与实证贡献的区别，不说首次或最优。

### Slide 27 / S08 — The Evidence Has Clear Boundaries

文本形式：四组短句。页面目的：支持S08，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Study design — Small early sample and fixed appearance-study order.
- Comparison setting — Viewing order, labels, and repeated exposure.
- Measurement — Perceived fulfilment; no objective audio validation.
- Naturalistic module — Selective only; no comparative causal claim.

图表/版式：四张边界卡；正式成稿按最终实际情况更新sample/setting，不写与实际不符的限制。

来源：M05/M07/M14。

口头补充与边界：口头补充ASR/模型/网络以及疲劳影响，不塞满页面。

### Slide 28 / S08 — Future Work Should Address Observed Difficulties

文本形式：问题→方向短文本。页面目的：支持S08，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Different clarification preferences → Explore user-adaptive policies.
- State and recovery difficulties → Strengthen long-term preference handling.
- Comparison constraints → Test more natural interaction settings.
- Speech and interface friction → Improve the end-to-end experience.

图表/版式：左右问题/行动配对；若某问题仅为假设，明确标Research opportunity，不能称observed finding。

来源：M03/M05/M14。

口头补充与边界：与实际证据对齐，不罗列无关功能。

### Slide 29 / S08 — When to Ask Matters—and So Does What Happens Next

文本形式：结尾一句＋三个关键词。页面目的：支持S08，以标题所述问题/关系为主要takeaway。

英文上屏内容（标题如上）：
- Our approach combines selective clarification with inspectable outcomes and local repair.
- Clarify · Inspect · Repair

图表/版式：回到开场tutor画面，三词串成闭环；可留项目repo小链接，不以巨大Thank you替代takeaway。

来源：M09/M10。

口头补充与边界：这是方案总结，策略优越性结论由数据决定；Q&A单独下一页。


### Section map and transitions

| Section | Slides | Pages | Transition |
| --- | --- | --- | --- |
| S01 Opening | 01 | 1 | 交互取舍 → 文献和用户需求依据 |
| S02 Background | 02–05 | 4 | 证据与设计要求 → RQ和策略 |
| S03 RQs and approach | 06–08 | 3 | 决策方案 → 系统闭环 |
| S04 System | 09–12 | 4 | 结构与两种模式 → 真实操作 |
| S05 Demo | 13–15 | 3 | 案例可运行 → 仍需系统化评价 |
| S06 Evaluation | 16–20 | 5 | 变量、任务、测量 → 对应结果 |
| S07 Results | 21–25 | 5 | 证据及边界 → 贡献/局限/下一步 |
| S08 Discussion | 26–29 | 4 | 回答开场问题 → 独立Q&A |

Slide 30（独立Q&A）：标题 **Questions and Discussion**；副标题可选 **Clarification · Control · Continuous use**，使用简单系统图，不新增结论。

参考与备用页建议（不计主讲页数）：
- References：按实际引用数量排版，不强挤一页；只列实际核验/使用的文献与量表来源。
- Selective Decision Rules：完整规则、例外与Native定义。
- Task Examples and Scenario Definitions：真实任务卡、公开起点与私有目标。
- Questionnaire Sources and Scoring：项目改编题与完整SUS/UEQ-S区分，缺失规则。
- Additional Results and Analysis Details：参与者配对/分布、统计口径、缺失、并列偏好，待真实分析。
- Logging, Recovery, and Reproducibility：身份/版本/提交、日志导出与工程测试。

本轮自查：29页均映射八节；保留用户要求的IV/DV；所有最终研究数值未填；旧外观偏好合计15；保留不同formative分母；无未经数据支持的策略优胜标题；完整英文稿与PPT均未制作。页数与文案方案待用户确认；不因此次规划自动改变研究任务或上传GitHub。


## v0.4 — Active compact storyboard: 10 content slides

用户约束：正文约10页，不含标题页/结束页；八部分均不超过2页；所有页面标题用短语或关键词组合。保留八部分论证顺序，不另加章节封面。共12页：Cover＋C01–C10＋Closing。旧v0.3仅作长版材料库，不再是当前制作目标。未写完整演讲稿，未制作PPT。

| Section | Content slides | Count |
| --- | --- | --- |
| S01 Opening | C01 | 1 |
| S02 Background | C02 | 1 |
| S03 Research questions and approach | C03 | 1 |
| S04 Design and implementation | C04–C05 | 2 |
| S05 Demo | C06 | 1 |
| S06 Evaluation | C07–C08 | 2 |
| S07 Results | C09 | 1 |
| S08 Discussion | C10 | 1 |

文本规则：标题不写结论句；正文仍可用一句明确观点。图节点用关键词，定义用短句；长文本仅保留两个RQ和必要请求原句。每页尽量40–65英文词；RQ/变量页可略多，但不缩字硬塞。材料来源采用M01–M14证据表。引用用短页脚，完整信息留在备注/文档；此方案不自动额外增加正文参考页。时间仍待定，10页不是10分钟。

### Cover — Selective Clarification for VR Tutor Customization

Subtitle: AIAA 4435 Final Presentation
Footer: [Team members] · [Date]
视觉：当前tutor场景或简洁裁切截图；不放RQ、实验流程和大段摘要。原proposal问句转移到C01正文。

### C01 / S01 — Customization Challenges

英文上屏：
- “Make this feel more friendly.”
- Acting immediately: possible mismatch.
- Asking every time: unnecessary clarification.
- When should a VR tutor ask before acting?
视觉：同一请求分向Act / Ask，两侧各一条成本。主目的：建立交互取舍；请求是说明性示例，不是真实参与者引语。来源M01/M13。
口头：快速说明“friendly”可能涉及措辞或声音；引向背景证据，不在此讲四策略。

### C02 / S02 — Project Background

英文上屏：
- Prior work: in-world customization through conversation.
- 10/18 reported difficulty describing the desired change.
- 19/22 preferred observable evidence over agent confirmation.
- Design priorities: clarification, inspectable feedback, and local repair.
- Project development: formative study → appearance study → final evaluation.
视觉：左侧文献概念图；右侧两张formative数据卡；底部小型项目演变箭头。来源M02–M05；页脚Formative N=22; item-specific denominators。
口头：原文局限与本项目切入；局部修复另有15/22证据，避免第三张数据卡挤版。第一外观实验具体发现留C09。

### C03 / S03 — Research Questions & Strategy Design

英文上屏：
- RQ1: How do clarification strategies differ in perceived outcomes, interaction experience, and user preference?
- RQ2: How do users experience continuous customization with Selective, and what difficulties emerge?
- Always Act — Apply the supported default candidate.
- Always Ask — Confirm or clarify before applying a change.
- Native — Let the LLM decide within the shared framework.
- Selective — Apply explicit clarification rules.
视觉：上方两个RQ（当前长版RQ的展示缩写，项目VR上下文由相邻页提供）；下方四列策略对照。来源M07/M10。
口头：Selective代表触发：历史引用、偏好覆盖、实质不同结果；规则不是校准概率估计。完整规则不再单占正文页。

### C04 / S04 — Interaction Design

英文上屏：
- Speech rate — Relative speaking speed.
- Reply length — Amount and structure of information.
- Tone — Wording style.
- Voice — Available voice options.
- Preview · Inspect · Restore
- Fixed samples do not evaluate reply length.
视觉：最新版Controls界面主图，四属性与试听标注，History/局部恢复小区域。来源M07–M09/M13。
口头：reply length不是固定句数；外观是另一定制目标；任务/问卷是独立面板，不展示全部界面页。

### C05 / S04 — System Architecture

英文上屏：
- Voice input → STT → Interpretation → Strategy → Update → Feedback
- Clarify when needed; inspect and repair the result.
- Comparison: shared request, isolated branches, joint reveal.
- Conversation: continuous interaction with Selective.
- Logs · Questionnaires · Recovery
视觉：一个架构流程图，中间分出澄清路径；下方两个模式标签；数据模块挂在后台，不画所有接口。来源M09–M12。
口头：Unity/后端/对话/语音服务各自职责；澄清回复绑定分支，研究模式固定；模型名可放备注而非新一页。

### C06 / S05 — System Demonstration

英文上屏：
- Strategy comparison — Shared request and clarification.
- Continuous customization — Adjustment and local repair.
- Observe: ask / act · result · retained settings.
视觉：同一页放两个可播放片段或现场切换入口。片段A来自R3-2（“Could you make the explanation easier to follow?”）；片段B为调整交流风格→绿色外套→只恢复外套。明确语速R1-1保留为可选短镜头/现场备用，不再单占页。
来源M07/M13与待录制素材；完整建议请求沿用v0.2，不把演示固定句强加给自然研究参与者。
口头：只说明用户目标、真实澄清和结果；不预设S必胜、E必错。若使用清晰/含糊两请求，可在一个片段内用标签标记，仍不增加正文页。

### C07 / S06 — Controlled Comparison: IVs & DVs

英文上屏：
- Design: within-participant comparison.
- IV: strategy — Always Act / Always Ask / Native / Selective.
- Tasks: 4 attributes × 4 scenarios × 2 tasks = 32.
- DVs: perceived fulfilment; task ease; control; clarification appropriateness; satisfaction.
- Preference: after each attribute and after all four.
- 128 branch evaluations per participant ≠ 128 independent participants.
视觉：左侧Design/IV/Tasks，右侧DV表。DV表标注Fulfilment: categorical; other four: 1–7。来源M07/M08/M11。
口头：属性为任务领域，情境为任务类别，不把二者宣称完全同构IV；共同起点和同一次初始STT；澄清后统一揭示；实际N与缺失须补入页脚。Task/Turn/Evaluation用口头一句区分。主DV是感知达标而非音频客观精度。

### C08 / S06 — Naturalistic Evaluation

英文上屏：
- Selective only — Continuous, open-ended customization.
- Adjust response settings and appearance at any point.
- 26 items: project-specific feedback (8) + SUS (10) + UEQ-S (8).
- Dialogue logs and optional interviews support interpretation.
- Single-condition evaluation; no cross-strategy claim.
视觉：开放交流循环→结束问卷三模块→可选访谈；不再显示另一张完整系统架构。来源M07 §11/M08/M11。
口头：打断与心理需求在项目题中；SUS/UEQ-S完整工具与SASSI/NASA-TLX启发题区分；不计算26题总分。实际样本/时长/先前任务经历需在数据冻结后补入。

### C09 / S07 — Study Results

英文上屏（已有证据与占位分开）：
- Appearance study: Selective preferred by 7/15; Always Act by 5/15.
- Fixed-order exploratory study: N → E → A → S.
- Attribute comparison: [verified primary finding].
- Continuous use: [verified usability or experience finding].
视觉：三块证据区。旧外观仅一张小偏好数据卡；当前四属性主图占最大面积，默认选择感知达标的分类分布（包含无法判断和有效N）；自然段用一个已核验量表摘要/明确诊断发现。其他评分、偏好分解和访谈细节保留在口头或支持材料，不为了填满一页塞所有图表。
来源M05/M14。没有最终数据时保留编辑占位；实际演讲必须标Data collection/analysis pending，不能伪造或展示占位数字。正式主结果选择应对应预先确定指标，不能只选最有利/显著发现。若无法辨认两个真实结果图，应减少图数而非缩小字体。
口头：旧研究体现打断取舍，不能证明因果优势；最终结果对应RQ1/RQ2。图旁保留相应量尺、样本、缺失和不确定性含义。

### C10 / S08 — Contributions, Limitations & Future Work

英文上屏：
- Contributions: voice-based VR customization; explicit clarification rules; traceable evaluation.
- Limitations: repeated exposure; perceived outcomes; Selective-only naturalistic evaluation.
- Future work: adaptive clarification; long-term preference handling; broader evaluation.
视觉：三列，列内短语＋必要解释，或Contribution→Boundary→Next step三行对应表。来源M03/M05/M09–M14。
口头：只按实际结果添加实证贡献；旧样本/固定顺序、ASR与系统影响作限定；未来方向区分已观察困难与探索机会，不宣称已解决。

### Closing — Conclusion & Discussion

英文上屏：
- Clarify · Inspect · Repair
- Our approach combines selective clarification with inspectable outcomes and local repair.
- Questions & Discussion
视觉：回到开场tutor画面；可有简洁repo链接。不再引入新结果，不借结束页继续讲一整个方法部分。

### Current production boundaries

- 正文10页，八部分均≤2页；封面/结束共12页。模板、演讲时间、精确字数尚未定。
- 这不是已制作/渲染过的PPT。后续按本版作为有效storyboard，v0.3不再执行。
- RQ展示缩写保留原意，长版用于演讲稿/备注；研究协议不因缩页改变。
- 最新研究结果和Demo预演仍需真实核验；不把工程测试当研究数据。
- 逐页内容待用户审阅；本轮仅本地更新计划，不改程序、不上传GitHub。

## v0.5 — Confirmed final-deck structure and cover revision (2026-11-28)

This section supersedes earlier duration, slide-count and final-study assumptions. Confirmation source: the user's approved 8-minute outline and concise page titles in the project conversation. This update records that agreement; it does not approve new claims or results.

- Status: structure and cover title confirmed; slide body content and spoken script still to be developed.
- Brief: English AIAA4435 course final presentation for the professor, teaching team and classmates; explain motivation, preliminary evidence, selective clarification, implementation, final evaluation and limitations.
- Duration: 8 minutes including transitions/demo. Ten body slides plus cover and closing. Target 7:30 for body content, about 10 seconds opening, 5 seconds closing, 15 seconds buffer. Spoken-word budgets will be set when the script and demo duration are finalized.
- Cover title: **Selective Clarification for VR Tutor Customization**. Subtitle: **AIAA4435 Final Presentation**; the existing deck's exact text is preserved during visual editing.
- Final evaluation: four dialogue attributes and parallel four-strategy appearance customization. Natural conversation is a system demonstration, not a final experimental condition. Older natural-simulation questionnaire descriptions above are historical.
- Midterm differences are explained in the relevant sections; no standalone comparison slide.
- Current deck: `/Users/alanwong/Desktop/IAI/Final/Final Presentation.pptx` (12 slides).
- Script: not yet finalized. The user explicitly authorized a cover-only visual revision before script completion; all existing text, body slides and the closing slide remain unchanged.

| Section | Slides | Confirmed titles | Purpose / takeaway | Evidence and visual | Time |
| --- | --- | --- | --- | --- | --- |
| F01 Background and preliminary evidence | 2–3 | Project Background; Preliminary Studies | Establish the problem and evidence motivating clarification | Proposal, referenced research, formative study and first user study; selected findings | 80 s |
| F02 Method and system | 4–5 | Interaction Strategies; System Architecture | Explain the four strategies and implemented flow | Current policy implementation and architecture diagram | 90 s |
| F03 Demonstration | 6 | System Demonstration | Show continuous customization in use | Natural-conversation demo recording, pending | 40 s |
| F04 Final evaluation method | 7–8 | Experimental Design; Evaluation Measures | Explain independent tasks, parallel outcomes and measurement | Current task bank and final questionnaire versions | 85 s |
| F05 Results | 9–10 | Dialogue Attribute Evaluation; Appearance Customization Evaluation | Present observed strategy outcomes without overstating evidence | Actual participant data and validated aggregate visualizations; some results pending | 100 s |
| F06 Conclusion | 11 | Conclusions and Future Work | Summarize contribution, limitations and next steps | Findings supported by final results; no unsupported superiority claim | 55 s |

Cover visual revision: approved Unity three-view tutor image (`Final/TutorCover/Tutor_Three_Views_Transparent.png`), full bodies in outward-facing side views and centered formal view. Preserve all original text and logos, retain a white faded background treatment, align the characters' vertical midpoint with the gap between the visible main title and subtitle, and isolate the new cover layout so the closing slide retains its original background. Original PPTX backup and verification artifacts are stored locally in `Final/.cover-edit/`.

Open issues: final body-slide content, script and timing; remaining dialogue-attribute results, aggregate visualizations and natural-conversation demo. This cover edit does not resolve those items.

Cover refinement (2026-11-28): all three tutor views reduced to 90% of their previous width and height around each character’s own unchanged center. Native PowerPoint image crops retain the approved original image without resampling. White fade, text, logos and all other slide layouts remain unchanged. Rendered cover reviewed; previous version backed up in `Final/.cover-edit/resize/Before resizing.pptx`.

Second cover size refinement (2026-11-28): reduced each tutor by another 10% relative to the preceding version, giving 81% of the original width and height. Each character center remains unchanged. Only the isolated cover layout XML changed; original text, logos, fade and closing slide remain intact. Rendered preview reviewed. Backup: `Final/.cover-edit/resize-again/Before resizing.pptx`.


### Slide 5 layout confirmation — 2026-11-29

The user authorized slide-specific visual/content development before the spoken script is finalized. This refines F02 / System Architecture without changing the 12-slide structure.

- Confirmed layout: horizontal processing flow grouped into three vertical regions, **Input Processing**, **Interpretation & Decision**, **Execution & Feedback**.
- Input: User Input (microphone symbol), Speech Recognition. Middle: Request Interpretation, Strategy Decision, optional Clarification loop, and Settings & History support. Output: State Update branches into Response Generation / Speech Synthesis and Appearance Update; both reach Tutor Feedback.
- Region header bands use Outline Blue #52789C with white text; side backgrounds Pale Blue #F1F6FA, middle Soft Blue #DCE8F3; editable white nodes with Outline Blue text and borders.
- Tutor Feedback reuses actual Unity renders: frontal blue suit and newly captured frontal beige knitwear, joined by a thick change arrow. Native picture cropping emphasizes the upper body at slide size. Both are presentation wardrobe illustrations, not final-study outcomes or evidence that these extra presets are exposed through the experimental API.
- Technology captions identify Unity, backend/DeepSeek and Qwen speech services. The diagram summarizes a supported voice customization path, not every chat/control/error route. Clarification, history and feedback connect the stages; implementation APIs and research questionnaires remain outside the main figure.
- Deck: `/Users/alanwong/Desktop/IAI/Final/Final Presentation.pptx`, slide 5. This edit preserves all other slides; later body-slide/script decisions remain open.

Architecture visual refinement (2026-11-29): center the main input/interpretation/decision/state line vertically within the three regions; move Tutor Feedback to the middle-right with a clear gap above the implementation caption; add vertical E/A/S/N badges within Strategy Decision, with S using Soft Blue. Replace the initial microphone with a refined hand-drawn icon extending the existing Formative Study icon family. All other slides remain unchanged.

Follow-up layout adjustment (2026-11-29): Clarification moved to the left of Strategy Decision, under Request Interpretation; clarification arrows rerouted. The refined microphone retains its small original visual height (0.43 in); other node sizes remain unchanged.

Node alignment refinement (2026-11-29): User Input now matches Speech Recognition height with a compact microphone; Strategy Decision narrowed and extended to share the Appearance Update bottom, as does Clarification. Settings & History shares the Response Generation top; the previous 0.30-inch gap above Strategy Decision is retained. Connections and internal badges follow the new bounds.


### Slide 7 design and procedure confirmation — 2026-11-29

User confirmed the combined subtitle **Study Design & Procedure**, retaining the four manually arranged cards for Independent Variable, Dependent Variable, Control Variable, and Task Coverage. The IV is interaction strategy (E/A/S/N); DVs are summarized as Subjective Ratings (1–7) and Strategy Preference, with constructs and sources deferred to Evaluation Measures. The approved task coverage is 5 domains × 4 scenario types × 2 tasks = 40 tasks.

An editable five-node flow is placed below the existing cards: Task & Request → Strategy Execution → Clarification (If needed) → Output Comparison → Ratings & Preference. A thin bracket marks the first four steps **8 tasks per domain**, and the final step is marked **Once per domain**. No separate Experimental Procedure subtitle or Material Preparation / Participant Review labels are added, per the user's request. The actual distinction between prepared API outputs and participant review remains relevant to oral methods reporting. All pre-existing objects and other slides are preserved.

Procedure label refinement (2026-11-29): Task & Request is one line at 16 pt; Ratings & Preference is one line at 14 pt to fit the unchanged box. Once per domain now has a matching thin bracket. The remaining slide content and all other slides are unchanged.

Font correction (2026-11-29): both Task & Request and Ratings & Preference are now 14 pt, single line, per the user’s request for matching font sizes.


## v0.6 — Two complementary evaluation perspectives (2026-11-29)

Confirmation: user explicitly adopted **Project-specific Evaluation** and **Standardized Usability Assessment**, requested local/GitHub document updates, and deferred the two results slides until complete questionnaire data are available. This supersedes v0.5's final-evaluation scope, but retains the 8-minute / 12-slide structure and prior accepted visual refinements. Planning before a finalized script is explicitly requested; this change does not edit the PPTX.

### Evaluation purpose and evidence

- Project-specific Evaluation: compare E/A/N/S across speech rate, reply length, tone, voice and appearance. Retain A0–A4 and all collected data. Five ratings per strategy after each domain (20 total), plus multi-select preference. SEQ/SASSI-informed adaptations and project-authored items; separate construct analysis, no standardized composite.
- Standardized Usability Assessment: full SUS after participants actually use the VR tutor in Selective mode. Ten original English items, original 1–5 response scale and 0–100 composite. One system-level assessment, not four-strategy superiority evidence. No HTML-review-only or demo-viewing substitution for hands-on experience.
- Source authority: [current questionnaire/data design](../TutorPersonalization/Study/CURRENT_QUESTIONNAIRE_AND_DATA_CONTRACT.md) and [SUS protocol](../TutorPersonalization/Study/STANDARDIZED_USABILITY_ASSESSMENT_SUS.md). SUS data and independent form/export implementation are pending. No restoration of the old 26-item natural-session instrument.
- Team demo remains a separate illustration. Actual participant experience for SUS is newly added research, not a reclassification of the demo or historical comparison records.

### Slide mapping — confirmed scope, proposed visible wording/layout

| Slide / section | Purpose and proposed title | Visible content / visual | Evidence / status |
| --- | --- | --- | --- |
| 7 / F04 | Experimental Design | Existing five-domain comparison is the first component; later add a compact link to hands-on Selective use → SUS, so the second component is not absent from the method | PPT not changed this turn; actual timing and protocol details require pilot/freeze |
| 8 / F04 | Evaluation Measures | Two coordinated columns: Project-specific Evaluation and Standardized Usability Assessment; purpose → questionnaire basis → response/scoring; short footer separating strategy comparison from system usability | Two perspectives confirmed; precise layout/text proposed for discussion |
| 9 / F05 | Proposed: Customization Strategy Evaluation | All five domains in a consistent strategy-comparison view; five individual constructs and preference summarized selectively, no mixed overall score | Regrouping suggested by user; final title, chart selection, sample counts and claims pending complete data |
| 10 / F05 | Proposed: System Usability Assessment | SUS individual score distribution and concise summary with valid n; explicit evaluation object and actual exposure | Pending real SUS collection; no placeholder values presented as findings |

Suggested slide 8 content, to refine before editing:
- Left purpose: **Customization outcomes & strategy experience**.
- Left basis: **SEQ / SASSI-informed items + Project-specific items**.
- Left measures: **Fulfilment · Ease · Control · Clarification appropriateness · Satisfaction**; **7-point ratings · Per-domain feedback · Strategy preference**.
- Right purpose: **Overall perceived system usability**.
- Right instrument: **System Usability Scale (SUS)**.
- Right administration/scoring: **Hands-on Selective interaction → Full SUS**; **10 items · 5-point responses · 0–100 score**.
- References: SEQ source, Hone & Graham SASSI author paper, Brooke (1996). Do not imply all instruments use seven-point scoring or that adapted items retain original validation.
- Oral explanation: midterm questionnaire refinements, why project-specific questions remain necessary, why a full general-purpose tool adds a distinct system-level view. The five tools considered need not all occupy the slide.

### Time, open issues and delivery

Retain F04 85 s total for slides 7–8 and F05 100 s total for slides 9–10; allocation within each pair is provisional until results and spoken script are ready. No duration expansion approved.

Before results production: complete/verify remaining domain feedback, prepare and pilot the SUS procedure/form/export, collect genuine hands-on responses, then separately analyze both parts with valid sample sizes, missingness and source versions. Do not assume identically named participant IDs are matched across datasets. Do not sum five constructs into a single validated scale, infer SUS from existing answers, or attribute overall system usability solely to the Selective policy.

No PPTX, questionnaire program, raw data or released material changed in this documentation update. Slide 9–10 content remains deferred; the two new titles are proposals, not silently applied deck changes.
