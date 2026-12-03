# Standardized Usability Assessment — Selective VR SUS

本目录保存 Selective VR tutor 的完整 SUS 施测材料、四份 final 记录、独立计分器与审计报告。它对应两层评估中的第二层，和 [Project-specific Evaluation](../results/summary.md) 分开分析。

## 工具与评价对象

- 工具：Brooke (1996) 原版完整 SUS，十题、1–5 同意度量尺、正反向交替；题文与来源记录在 [instrument.json](instrument.json)。
- 对象：集成 Selective 策略的 VR tutor 定制系统（语音交互、对话设置与外观控制），不是单独一条澄清规则。
- 时点：实际使用 Selective VR 系统之后、访谈之前施测一次；HTML 回顾、截图或团队 demo 不能替代该次体验。
- 计分：0–100 整体可用性分数，不是百分比、成功率或四策略效应；本批不设“通过线”。

## 文件

| 路径 | 内容 |
| --- | --- |
| [instrument.json](instrument.json) | 原版十题题干、版本号、来源与版权说明 |
| [schema.json](schema.json) | `sus-system-feedback-v1` 记录形状；final 记录须十题完整 |
| [blank/](blank/) | slot_01–slot_04 空白表单（JSON 与可打印 Markdown），不预设答案 |
| [results/](results/) | 四份 final 记录，文件名 `participant_<id>_<date>.json` |
| [reports/2026-11-30/](reports/2026-11-30/) | 本次审计的 `report.json` 与 `report.md`，含每条来源 SHA-256 |
| [score_sus.py](score_sus.py) | 校验、去重、反向计分与描述统计；只写新目录，不覆盖旧报告 |
| [tests/test_score_sus.py](tests/test_score_sus.py) | 19 项测试：端点/中点、缺项、草稿、重复导出、会话冲突、时间与时长 |

## 本批记录

| ID | 日期 | 体验时长 | SUS | 记录备注 |
| --- | --- | ---: | ---: | --- |
| SUS01 | 2026-11-28 | 512 s | 80.0 | 五项功能均使用 |
| SUS02 | 2026-11-28 | 436 s | 72.5 | 五项功能均使用 |
| SUS03 | 2026-11-29 | 604 s | 55.0 | 一次麦克风未捕获、一次暂停；按规则保留 |
| SUS04 | 2026-11-30 | 478 s | 85.0 | 五项功能均使用 |

四份记录同属 namespace `selective_vr_sus_2026_11`，设备为 PICO 4 Ultra Enterprise (A9210)，固定 `selective-vr-default@630a308` 配置与 S 模式；每份包含体验会话 ID、起止时间、实际功能范围、帮助/故障/暂停、先前经历及提交时间。描述统计：**均值 73.12，样本标准差 13.13，中位数 76.25，范围 55–85**。个人点比均值更重要：四人中一人明显偏低，报告不据此排除该记录。

## 复现与校验

从仓库根目录执行：

```bash
python Experiments/sus/score_sus.py \
  --input Experiments/sus/results/participant_SUS01_20261128.json \
          Experiments/sus/results/participant_SUS02_20261128.json \
          Experiments/sus/results/participant_SUS03_20261129.json \
          Experiments/sus/results/participant_SUS04_20261130.json \
  --output Experiments/sus/reports/<new-date>

python -m unittest discover -s Experiments/sus/tests -v
```

输出目录必须不存在，以免覆盖旧审计。报告记录相对路径与文件摘要；`score` 字段在写入前会由十题原始回答复算，不一致即判为无效。

## 解释边界

- 这是四人的描述性结果，不进行显著性检验，也不推断总体均值或策略因果效应。
- SUS 评价的是整个系统；语音识别、播放、网络等待与界面整合都会影响分数，不能把差异归因于 Selective 规则本身。
- namespace 与四属性记录的 `P001`–`P004` 不同；没有额外身份核对时不把 SUS 与属性问卷按编号配对或合并人数。
- 程序校验记录的完整性与一致性，不代替现场签到、知情同意或设备日志；低分、故障与提前结束都不自动构成排除理由。
- 不从 A0–A4 评分换算 SUS，也不把 SUS 并入 Project-specific 总分。
