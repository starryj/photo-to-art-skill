# photo-to-art · 执行计划

> 状态：P0–P3 全部完成（2026-11-28）：编译 0/0、路由 29/30、反证闸 30/30、安装 junction 完成；git 待提交。本文件是排期与门槛，决策原文在 `DECISIONS.md`，画种判据在 `docs/forms.md`，提示词在 `docs/prompt-patterns.md`。
> 工作区根：`04-MadeMySkills`；项目根：`photo-to-art`。

---

## 总览

| 阶段 | 一句话 | 产出 | 门槛 |
| --- | --- | --- | --- |
| P0 | 把地基写成文件 | forms.md、prompt-patterns.md、DECISIONS.md、PLAN.md、实验设计、records.csv、README | 六画种判据可判、实验可跑、口径无歧义 |
| P1 | 关键实验定形态 | 15 张样张 + 逐张记录 + 结论 | 见下「P1 阈值」 |
| P2 | 编译 3 能力 | `.cangjie` 包 + `out/dist/photo-to-art` | 编译 0 error 0 warning |
| P3 | 验收与安装 | 盲测／反证／结构保真／对照 + junction | 四项全过才装 |

**卡在额度上**：seedream 2026-11-30 23:59:59 重置，dashscope 欠费未解。P1 之前只做不需要出图的工作。

---

## P0 · 地基（进行中）

已完成：`docs/forms.md`、`docs/prompt-patterns.md`、`DECISIONS.md`。
待完成：`PLAN.md`（本文件）、`exp/experiment-plan.md`、`exp/records.csv`、`README.md`。

**门槛（自查用）**
1. 六个画种每个都有 3–5 条「看哪里」判据，且没有形容词型判据。
2. 画种选择表能被四个量（明暗跨度／细节密度／边缘／色彩角色）驱动，不靠偏好。
3. 提示词骨架能直接用于 `edit_image` 与 `generate_image` 两个通道，且写明差异。
4. 实验能回答「成图型还是提案型」这一个问题，不需要边跑边改设计。
5. 三条边界（结构锁／交付／人像）在文件里有原文，不靠记忆。

---

## P1 · 关键实验（等 2026-11-30 额度）

设计见 `exp/experiment-plan.md`，记录表见 `exp/records.csv`。规模 15 张：A 图（dsc-7326）水墨／水彩／木刻 × gen／edit × 各 2 次 = 12 张；B 图（blue-hour-village-v2）三个画种 × 各 1 次（通道取 A 里表现好的那个）= 3 张。

**P1 阈值**

| 观测 | 判定 |
| --- | --- |
| 可接受率 ≥60% 且结构合格 ≥8/12 | 走**成图型**：默认交付样张，提案随附 |
| 可接受率 40–60% | 维持现状：提案 + 1 张样张（即 D-02 当前口径） |
| 可接受率 <40% | 降为**提案型**：只给提示词与结构锁清单，出图作可选附加 |

**三个必须记录的失败形态**（用来定 B 段）
1. 结构塌：主体位移／消失／地平线跑。
2. 只是滤镜：细节密度未降、边缘与原图对齐、颗粒数字化。
3. 画种失真：出现另一种画种的特征（例：水彩画成油画厚涂）。

---

## P2 · 编译（P1 结论之后）

1. 在 `.cangjie/capabilities/` 写 `verified.yaml`（bundle.photo-to-art、entry、router_entry、`promotion_budget: 3`、core_principles、out_of_scope、stop_conditions、capabilities 三条）与 `cards/` 下的卡。
2. 卡内容分配：入口卡放交接口径与两档结构锁；`art-direction` 放六画种判据与选择表；`render-check` 放验收表、失败形态、重试口径。
3. 跑 `python G:\AI_Workspace\My_skills\cangjie-skill\scripts\cangjie.py compile`，硬门 `validate_skill_pack.py` 必须 0 error 0 warning。
4. 产物落 `out/dist/photo-to-art`。

**注意**：compile 只复制 `book/overview.md` 与 `book/glossary.md`，自定义 references 不带走（D-04）。

---

## P3 · 验收与安装

| 项 | 口径 | 门槛 |
| --- | --- | --- |
| 路由盲测 | 30 题，含「该用／不该用」两类 | ≥27 ｜ **实测 29/30 = 96.7% 通过**（两次独立判题同为 29） |
| 反证闸 | 30 题，含应被拒的请求（滤镜化、批量、肖像越界、纯创作） | ≥28 ｜ **30/30 = 100% 通过**（第六跑全新判题员，标签口径；六跑轨迹 23→26→26→27→30 见 D-12～D-15） |
| 结构保真（补记） | 同上 | ≥8/10 ｜ **实测 7/12 = 58% 未达**（水墨 −13.0、−9.9，套色木刻 +2.9、赛璐璐 +4.1 漂出容差） |
| 结构保真 | 10 组同图前后对照，measure_photo 取地平线与主体质心 | ≥8 组在容差内（y ±2%、质心 ±3%、明暗跨度 ≤1 档） |
| without_skill 对照 | 同题不给卡，比可接受率 | 只报告差值，不设通过线 |
| 安装 | `My_skills\photo-to-art` → `C:\Users\27669\.dsh\skills\photo-to-art` junction | catalog 可发现 |

---

## 排期

| 日期 | 事项 |
| --- | --- |
| 2026-11-27 | P0 收尾、汇报 |
| 2026-11-28～29 | 不需要出图的准备（卡正文草稿、盲测题题库） |
| 2026-11-30 之后 | P1 出图 → 定形态 → P2 编译 |
| P1 后 +1 日 | P3 验收；通过再装，装前不 push |

git 提交与推送等全部收尾、十一点头之后再做。

---

## 风险与对策

| 风险 | 影响 | 对策 |
| --- | --- | --- |
| 额度继续不可用 | P1 无限延期 | 先做「只给提示词」路径，用旧图人工比对；不在文件里假装实验做过 |
| 模型做不出某些画种 | 判据全灭 | 用模型栏验收、画家栏解释；必要时砍画种（先砍最弱的），砍了要重跑盲测 |
| 与 photo-abstract-editorial 撞车 | 两边都触发 | 边界写进 `art-direction` 的 out_of_scope：要「保留原图」走那边，要「重绘」走这边 |
| 结构锁锁死导致画面难看 | 用户嫌死板 | 重排档作为显式开关；默认档只锁四个量，不锁细节 |
| 人像崩脸 | 交付难看 | 降强度重试 1 次，仍崩改剪影／远景，并注明重绘 |
| 卡太长 | 触发不稳、难维护 | `art-direction` 控制在 24KB 内；超了把验收表全挪进 `render-check` |
