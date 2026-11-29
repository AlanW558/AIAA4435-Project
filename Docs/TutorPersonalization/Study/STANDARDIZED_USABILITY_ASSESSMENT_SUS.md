# Standardized Usability Assessment — SUS 施测与数据设计

版本：`sus-selective-vr-protocol-v1`；日期：2026-11-29。
状态：用户已确认新增完整 SUS，和 Project-specific Evaluation 分开评价。本文是研究与保存设计；独立表单、导出器、汇总程序及正式施测尚未实现或验证，不宣称已有 SUS 数据。

## 1. 目的与评价对象

Project-specific Evaluation 比较 E/A/N/S 在五个 domain 的需求满足、容易程度、控制感、澄清适当性及满意度；本部分从另一个角度评价 **集成 Selective 策略的 VR tutor 定制系统的整体感知可用性**。

SUS 是通用工具，不是 VR 或语音专用工具。这里不以 SUS 检验四策略优劣，也不把整体可用性归因于澄清规则本身。语音识别、播放、界面、网络等待和系统整合都可能影响评分。

本部分独立于40题/五模块并行比较，不能称为第六个比较 domain。不恢复原来的自然情境26题组合，也不添加 UEQ-S 或 NASA-TLX。团队录制 demo 仍是演示活动，不计入参与者样本。

## 2. 实际体验与填写时点

计划顺序：五模块比较与模块反馈 →（完成五模块者填写总体偏好）→ 休息及状态重置 → 实际使用 Selective VR 系统 → 完整 SUS 一次 → 可选访谈。

只回顾 HTML、截图、音频或观看 demo 的人不能凭这些经历填写本版 VR SUS。参与者需实际提出请求、检查结果，并有机会回答澄清及继续调整；不要求必须触发澄清或调整成功。既往已完成部分模块的人可参加这次新增体验，但记录实际经历，不能把其数据补造成完整五模块样本。

建议统一的英文体验说明（项目自编，非 SUS 题目）：

> Use the VR tutor to create a tutor you would feel comfortable interacting with. Explore its conversation settings and appearance, make changes that matter to you, and continue adjusting when needed. You may move between these aspects freely.

实施要求：
- 固定同一发布版本、设备配置、起始 tutor 状态和 Selective 模式；本部分开始时重置之前比较分支的状态。
- 提供一致的基础操作介绍，允许自由决定具体请求，不指定“正确”风格、音色或成功结果。
- 提供接触对话属性和外观功能的机会；记录实际使用范围，不要求满意才结束，也不因低满意或失败排除参与者。
- 在正式采集前通过 pilot 冻结熟悉时间、体验时长/结束规则、帮助规则与参与者说明。当前不编造已执行的时长或已完成的 pilot。
- 记录帮助、技术故障、暂停、提前结束及先前比较经历；无法完成体验者的缺失原因独立保存。体验不完整但已真实使用者，不由研究者主观决定删去低分。
- 体验结束后、研究者解释或访谈前填写 SUS。可以摘下头显后使用独立英文表单；不要求在 VR 内填写。

## 3. 完整问卷来源与施测要求

采用 Brooke 原版完整英文 SUS，十道题均保留原顺序与正反向措辞。正式题干以[原始文献 PDF 第4页的问卷](https://germanupa.de/sites/default/files/2021-12/brooke1996sus.pdf#page=4)为准；使用及计分说明在 PDF 第5页。此链接是完整施测题干的来源，本文不将主题概括或自拟题目当作标准原文。

表单前的项目对象说明（项目自编，非量表题目）：

> In this questionnaire, “this system” refers to the VR tutor customization system in Selective mode that you have just used, including its voice interaction and controls.

- 每题1–5：1 Strongly disagree；5 Strongly agree，保持原版格式；不改为1–7。
- 不按 domain、单个策略结果或每次请求重复施测。
- 不删选题目，不换成正向措辞，不与现有A0–A4拼成新的“标准问卷”。
- 初始状态未作答，无默认选择。原文建议难以回答时选择中点；若采用此说明，由参与者自行选择3并记录真实回答，程序不得将空白自动补3。
- 参与者可以暂停或停止；未填完保留草稿，不为获得总分而代填。

量表出处：Brooke, J. (1996). *SUS: A “quick and dirty” usability scale*. In P. W. Jordan et al. (Eds.), *Usability Evaluation in Industry*, pp. 189–194。

## 4. 评分与分析

对完整的十项整数回答 r1…r10，原始 SUS 计分为：

`SUS = 2.5 × [Σ(ri − 1), i∈{1,3,5,7,9} + Σ(5 − ri), i∈{2,4,6,8,10}]`

得到0–100整体分数；不是百分比、成功率或五个domain的合并分。不解释单个SUS题为独立有效子量表，也不默认划分额外子分数。

本项目只对十项均有效且正式提交的记录计算总分；缺失不补值，不按九题等比例放大。报告有效人数、未完成/不可计分人数、个人分布、均值、样本标准差、中位数与范围；样本很小时以个人点和描述统计为主。具体常模、等级或阈值若以后使用，另核对适用来源，当前不预设“通过线”。

两层分析分开：A0–A4按参与者×domain×策略描述；SUS按参与者×一次实际系统体验描述。同名编号不自动跨数据包配对；没有核实身份与一致范围，不合并人数或做配对检验。

## 5. 独立保存与导出契约（待实现）

计划问卷版本 `sus-original-en-10-v1`；对象说明版本 `sus-selective-vr-instruction-v1`；计划导出 schema `sus-system-feedback-v1`。这些是新数据设计标识，不替换现有属性或外观 JSON 版本，也不宣称既有导入器已支持。

| 字段 | 设计要求 |
| --- | --- |
| participant_id / participant_namespace | 匿名编号和所属样本命名空间；明确身份对应后才允许与其他部分关联 |
| assessment_session_id / exposure_session_id | 本次问卷唯一ID及所评价的真实体验会话；同一体验的重复下载不重复计数 |
| assessment_type / evaluation_target | `standardized_usability` / `vr_tutor_selective` |
| protocol_version / questionnaire_version / instruction_version | 分别保存体验协议、原版十题题序和对象说明版本 |
| system_version / configuration_ref / device | 可复核的应用/后端/模型配置版本、设备和固定S模式；配置引用不得含密钥 |
| exposure | 开始结束时间、实际时长、实际功能范围、帮助、故障、提前结束及原因 |
| prior_exposure | 先前参与的模块、辅助回顾或真实交互、既往研究经历；未知如实记录 |
| answers | `SUS01`…`SUS10`，原始整数1–5；未答null，不保存反向转换值代替原答案 |
| status / saved_at / submitted_at | draft与final区分；final须十题完整；正式提交时间不能由草稿时间冒充 |
| score / score_version | 可由原答案复算的总分及`brooke-original-v1`；不完整时score=null |
| source_file / source_sha256 | 汇总时保存原始文件来源及摘要；更正采用新记录及替代关系，不静默覆盖 |

建议后续文件位置：`Experiments/sus/results/participant_<id>_<session>.json`，独立汇总 `Experiments/sus/results/aggregate_results.json`。本次只记录方案，不生成任何参与者样例或虚构汇总。现有四属性/外观汇总器不读取这些文件。

只有身份、会话、真实体验记录及十题完成要求均通过检查的final记录进入有效SUS汇总；数据问题单列，不能静默丢弃。保留原始文件和排除/未完成原因，不把低分或技术故障自动判为无效。原始对话日志沿用现有文本记录，不因新增SUS增加语音留存要求。

## 6. 实施与报告状态

已确认：两个评估角度、保留现有题目、新增完整SUS、真实使用后单独填写、分别分析。

下一步实施前：冻结体验说明与时长/帮助规则，准备原版十题独立表单，验证1–5作答、反向计分、草稿/提交/导出及重复导入，进行pilot，再采集真实数据。本轮仅更新文档；不改Unity、HTML、现有问卷数据或已发布材料。

PPT的SUS结果页待真实数据到齐再制作。未采集之前只能写成计划；不能从现有五项评分估计SUS，也不能把团队demo当作用户体验证据。
