# photo-to-art

把一张照片重做成画：先判该走哪个画种、结构锁到哪一档，再给可复现的提示词并出一张样张，最后按判据验收。

- 与 `photo-rx` 的分工：`photo-rx` 管「这照片哪里不对、怎么改、打几分」；本包管「把它换一种画的形式」。
- 与 `photo-abstract-editorial` 的分工：那个**保留原图**只加抽象面板；本包**重绘**原图。要保留原片走那边。
- 立项依据：`photo-rx/DECISIONS.md` 的 D-06；交接文件 `../HANDOFF-photo-to-art.md`。

## 当前状态（2026-11-28）

| 阶段 | 状态 |
| --- | --- |
| P0 地基 | 完成（2026-11-27） |
| P0+ 卡正文与题库草稿 | 完成：两张卡 + 入口 + 60 题题库 |
| P1 关键实验 | 完成（2026-11-28）：两张照片各跑一轮八画种，全部记入 exp/records.csv |
| P2 编译 | 完成：out/dist/photo-to-art（single），0 error 0 warning |
| P3 验收 | 路由盲测 29/30（线 27）、反证闸 **30/30（线 28，标签口径，第六跑全新判题员）**、编译 0/0 |
| P3 安装 | junction：C:\Users\27669\.dsh\skills\photo-to-art → G:\AI_Workspace\My_skills\photo-to-art |

八画种：黑白银盐、水墨写意、水彩、钢笔线描、木刻版画（套色为默认写法）、油画笔触、素描、扁平赛璐璐。
交付版选定（D-13）：木刻套色 v2、赛璐璐 v1、水墨焦墨 v2；其余五画种取首轮。

## 目录

```
photo-to-art/
├─ PLAN.md                 阶段、门槛、排期、风险
├─ DECISIONS.md            D-01～D-04（含三条边界拍板原文）
├─ docs/
│  ├─ forms.md             六画种判据表 v0.1 + 画种选择表
│  └─ prompt-patterns.md   五段骨架、各画种英文句、两档结构锁、通道差异、重试口径
├─ prompts/
│  └─ test-pack.md         对外试用提示词包（中英 + MJ/SD/国产平台用法）
├─ tests/
│  ├─ routing-blind.md     路由盲测 30 题（含 12 题不该触发）
│  └─ counter-gate.md      反证闸 30 题（该拒／该纠正／该降级）
├─ exp/
│  ├─ experiment-plan.md   P1 设计（15 张矩阵、记录字段、结论规则）
│  └─ records.csv          逐张记录表（已预填 15 行，待填）
├─ tools/                  预留（结构对照脚本）
├─ out/                    产物：exp/ 实验图、dist/ 编译产物
└─ .cangjie/capabilities/
   ├─ ENTRY-DRAFT.md       入口 + 两条能力元数据（P2 搬进 verified.yaml）
   └─ cards/
      ├─ art-direction.md  定画种、定结构锁档、出提示词
      └─ render-check.md   成图验收
```

## 先读哪个

1. 想知道「该走哪个画种」→ `docs/forms.md` 末尾的选择表。
2. 想知道「提示词怎么写」→ `docs/prompt-patterns.md` 第二节，按画种抄。
3. 想知道「为什么这么定」→ `DECISIONS.md`，四条。
4. 想知道「下一步做什么」→ `PLAN.md` 总览表。

## 当前状态（2026-11-29）

- 已编译：`out/dist/photo-to-art`（run-20261128-132715-a34322，0 error 0 warning；SKILL.md 7403B，两张自足卡 19065B／6496B）。
- 已实测：两张照片各跑一轮。dsc-4003 八画种 13 张；dsc-3671 八画种 8 张（即梦 mono/ink/wc/pen + 豆包 oil/pencil/cel/wood），全部记入 `exp/records.csv`（37 行），案例文件 `exp/cases/dsc-4003.md` 与 `exp/cases/dsc-3671.md`。
- 盲测：路由 29/30（两次独立判题一致）；反证闸 **30/30**（第六跑全新判题员，拒 15／纠正 7／降级 5／说明 3）。结构保真用 measure_photo 前后对照，作为判定依据而非拒收门槛（D-05、D-07）。
- 通道：seedream / dashscope 不可用期间改用即梦网页版与豆包桌面端取证；豆包路径按 D-16 **不写进技能**。
- 未做：without_skill 对照。

## 常用命令

```powershell
# 量一张图（结构对照用）
& python G:\AI_Workspace\04-MadeMySkills\photo-vision\tools\measure_photo.py `
  <图> --out <输出目录> --max-side 1400

# P2 编译（P1 之后）
& python G:\AI_Workspace\My_skills\cangjie-skill\scripts\cangjie.py compile
```

## 已知坑

- **额度**：seedream 429 AccountQuotaExceeded，2026-11-30 23:59:59 重置；dashscope 欠费 400 Arrearage。生图不可用时按 D-02 降级为只给提示词，并在交付里写明，不假装出过图。
- **编译不带走自定义 references**：`compile_single.py` 只复制 `book/overview.md` 与 `book/glossary.md`，所以判据必须写在卡正文（D-04）。
- **PowerShell 管道**：给外部程序重定向／管道会报 `\\.\pipe\LOCAL\dotnet_...` denied，直接 `& python ...`。
- **人像**：允许风格化，可能崩脸；出图前一次性告知，交付注明「重绘，非独立创作」。
- **每张最多 2 次生成**，第 3 次必须换画种或停下来问，不许静默连刷。

## 安装（P3 通过后）

`G:\AI_Workspace\My_skills\photo-to-art` 为产物安装副本，再用 junction 挂进
`C:\Users\27669\.dsh\skills\photo-to-art`（与 photo-rx 同一套做法）。
