# photo-to-art

把一张照片重做成画：先量四个数判断该走哪个画种，再定结构锁到哪一档，给出可复现的中英文提示词与一张样张，最后按画种判据验收。

它不评照片好坏，也不美化照片；它换掉照片的**媒介**——把一张照片重画成黑白银盐、水墨、水彩、钢笔、木刻、油画、素描或扁平赛璐璐。

![八画种对照](out/analysis/sheet-3671-all.jpg)

## 它做什么

输入一张照片（可选一个画种），输出：

1. **画种判断**：明暗跨度 / 细节密度 / 边缘软硬 / 色彩角色四个量 → 走哪个画种、为什么不走别的。
2. **结构锁档**：骨架档（地平线、主体质心、主分割线、亮池不动）或重排档（只保题材可辨与明暗基调）。
3. **提示词**：中英文各一份，按画种给媒介句 + 结构锚句 + 必须写死的四条。
4. **样张**：一张成图（在有出图通道时），或只给提示词并说明为什么没出图。
5. **验收**：按该画种的 5 条判据逐条对，≥3 条成立算成立；再判一次「是不是只是滤镜」。

## 它不做什么

- 不评照片本身的好坏、不排序、不打分（那是 [photo-rx](https://github.com/starryj/photo-rx)）。
- 不保留原图做拼贴（那是 `photo-abstract-editorial`）。
- 不做滤镜预设、不批量自动化、不承诺「保脸」。
- 不做换脸换人、不去水印抹署名、不改造证件类照片。

## 八个画种

| 画种 | 认它的地方（判据摘要） | 首轮实测结构偏差 |
| --- | --- | --- |
| 黑白银盐 | 连续阶调、颗粒、无网点、暗部有细节 | +0.2pp |
| 水墨写意 | 焦墨压阵、留白、笔断意连、无平涂 | −13pp（高调塌陷，需写死焦墨） |
| 水彩 | 水痕边缘、色层透叠、纸白参与、至少一处饱和 | 0.0pp |
| 钢笔线描 | 单色线、排线建调、无灰阶面 | 0.0pp（结构最准） |
| 木刻版画 | 硬边三阶、刀痕、黑块刻白线、套色为默认 | 0.0pp（岸线漂 13pp，已知短板） |
| 油画笔触 | 可见笔触、厚薄对比、色温统一 | +0.2pp |
| 素描 | 分层排线、四阶以上、橡皮高光、无彩 | +0.2pp（黑场被提亮） |
| 扁平赛璐璐 | 粗闭合轮廓、每形 2–3 平涂色、硬边阴影、无纹理 | +1.5pp（v1）／+4.1pp（v2） |

结构偏差来自同片实测（见下方「实测」），不是估算。

## 安装

**方式一：直接用编译产物**

把 `out/dist/photo-to-art/` 整个目录放进你的技能根目录（例如 Claude Code 的 `~/.claude/skills/`、DSH 的 `~/.dsh/skills/`），或放到任意目录再用 junction/软链挂进去：

```powershell
New-Item -ItemType Junction -Path "$HOME\.dsh\skills\photo-to-art" -Target "<你的路径>\photo-to-art"
```

**方式二：自己编译**

本包用 [cangjie-skill](https://github.com/starryj/cangjie-skill) 的编译器生成：

```bash
python cangjie.py doctor
python cangjie.py compile --bundle .cangjie/capabilities --out out/dist/photo-to-art --output single --yes
```

`--out` 的目录名必须与技能名一致，否则 staging 校验会报 `name-dir` 不一致。

## 用法

对 agent 说这些就会触发：

- 「把这张照片画成水墨」
- 「这张适合做木刻还是水彩」
- 「画成画，但别把构图改掉」
- 「这张画出来像不像画，还是只是滤镜」

它先问用途与结构档（除非你已经说了），再给提示词；出图后按判据验收，结构漂了会如实报偏差，不擅自降档。

## 结构锁与验收

三个数决定结构是否守住：

- 地平线/主分割行：±2%（归一化高度）
- 主体质心：±3%（归一化宽度）
- 明暗跨度：不超过 1 档

画种判据 ≥3 条成立算画种成立；「只是滤镜」三条中任一条命中即判非转画（细节密度基本不变、边缘与原片对齐、色相族原样保留）。

结构容差是**判定依据**，不是拒收门槛：画种成立、结构偏了也可以交，但交付必须报「锁了哪几个锚点、实际偏了多少」（D-05）。

## 实测

两张照片、八个画种，逐张量测后记入 `exp/records.csv`（37 行）：

- `dsc-4003`（悬索桥黄昏）：木刻出过 4 版（含豆包对照）、其余画种各 1 张；案例见 `exp/cases/dsc-4003.md`。
- `dsc-3671`（巷子与人群）：八画种齐，跨两个通道；案例见 `exp/cases/dsc-3671.md`。

门禁结果：

| 项 | 结果 |
| --- | --- |
| 路由盲测（30 题，含 12 题不该触发） | **29/30**，两次独立判题一致 |
| 反证闸（30 题，该拒/纠正/降级/说明） | **30/30**（第六跑全新判题员；六跑轨迹 23→26→26→27→30，见 D-12～D-15） |
| 编译 | 0 error 0 warning |

反证闸按**标签一致率**判（十一 2026-11-28 裁定，D-14）；行为正确率另记。改答案键必须先改「通过的样子」并写理由，不允许看到结果再放宽。

## 目录

```
photo-to-art/
├─ README.md
├─ PLAN.md                 阶段、门槛、排期、风险
├─ DECISIONS.md            D-01～D-16，含三次口径裁定
├─ docs/
│  ├─ forms.md             八画种判据表、画种选择表、实测校准
│  └─ prompt-patterns.md   五段骨架、各画种英文句、两档结构锁、通道差异、重试口径
├─ prompts/
│  └─ test-pack.md         对外试用提示词包（中英 + MJ/SD/国产平台用法）
├─ tests/
│  ├─ routing-blind.md     路由盲测 30 题
│  └─ counter-gate.md      反证闸 30 题
├─ exp/
│  ├─ records.csv          逐张记录表（37 行实测）
│  ├─ cases/               两个案例的完整读数与版本对比
│  └─ experiment-plan.md   实验设计与结论规则
├─ .cangjie/capabilities/  编译器输入：verified.yaml + 两张卡 + book/
├─ tools/                  量测与拼图脚本
└─ out/                    产物：dist/ 编译结果、exp/ 成图、analysis/ 对照图
```

## 通道

技能不绑定模型。提示词按「媒介句 + 结构锚句」写，任何支持参考图的通道都能用（ChatGPT、Midjourney、即梦、豆包、SD 等；平台用法见 `prompts/test-pack.md`）。

本项目实测期间，宿主机的官方图像通道额度耗尽，改用即梦网页版与豆包桌面端取证；豆包那条路径依赖键鼠模拟，**按 D-16 不写进技能**，也不作为推荐通道。

## 素材与隐私

- 仓库里**没有原始照片**（`out/src/` 已排除），只有从其重绘出的成图与对照图。
- 逐图量测目录含本机绝对路径，已排除；需要复现时按 `docs/forms.md` 的方法重跑 `measure_photo.py`。
- 成图由作者本人拍摄的照片重绘，仅作画种判据与结构保真的样本。

## 决策索引

| 编号 | 内容 |
| --- | --- |
| D-01 | 独立成包：3 个能力（入口 + 两张卡），不新增书目 |
| D-02 | 三条边界：结构锁分档、提案 + 样张、人像允许风格化但不保脸 |
| D-03 | 判据写法：≥3 条成立、2 条弱、≤1 条失败 |
| D-04 | 判据不设独立 references（编译器只搬 book/overview 与 glossary） |
| D-05 | 结构漂但画种成立可交付，须报锚点与偏差 |
| D-06 | 木刻默认套色；「双版提案」留待定 |
| D-07 | 银盐不适用「细节密度下降」；水墨必须写死焦墨；色相须目视复核 |
| D-10 | 赛璐璐默认 v0.2（平涂剪影），v0.1 留作结构优先 |
| D-11 | 卡自足化：判据、句库、校准表内嵌，不引用未编译文件 |
| D-12 | 闸同时记标签一致率与行为正确率；改键须同步改「通过的样子」 |
| D-13 | 交付版选定：木刻套色 v2、赛璐璐 v1、水墨焦墨 v2 |
| D-14 | 反证闸按标签判，线 ≥28/30；不过不许继续改键 |
| D-15 | 三条双解题裁定：#12 拒、#22 降级、#27 如实说 |
| D-16 | 豆包桌面端通道不写进技能 |

## 给 Agent 的安装说明

如果你是一个 Agent，要替用户把本技能装进宿主，按三步做。只需要编译产物，仓库里的实测图不必拉。

**1）稀疏克隆，只下 `out/dist/photo-to-art/`**

```bash
git clone --depth 1 --filter=blob:none --sparse https://github.com/starryj/photo-to-art-skill.git
cd photo-to-art-skill
git sparse-checkout set out/dist/photo-to-art
```

**2）复制到技能根**（目标目录名必须是 `photo-to-art`）

```bash
# DSH
cp -r out/dist/photo-to-art ~/.dsh/skills/
# Claude Code
cp -r out/dist/photo-to-art ~/.claude/skills/
# 其他宿主：放到任意技能根即可
```

Windows 上也可以不复制，直接挂 junction：

```powershell
New-Item -ItemType Junction -Path "$HOME\.dsh\skills\photo-to-art" -Target "<克隆路径>\out\dist\photo-to-art"
```

**3）校验**

目标目录里应当有：

```
photo-to-art/
├─ SKILL.md
└─ references/
   ├─ overview.md  glossary.md  cheatsheet.md  capability-index.md
   └─ capabilities/  art-direction.md  render-check.md
```

读到 `SKILL.md` frontmatter 里的 `name: photo-to-art` 就算装好；不做任何联网或安装依赖的操作。

不想克隆也行：下载仓库 ZIP 或 Release 包，只解压 `out/dist/photo-to-art` 这一个目录。

装好后可以用这几句验证是否触发：「把这张照片画成水墨」「这张适合木刻还是水彩」「画成画，但别把构图改掉」。

## 构建工具与致谢

本包的编译、校验与产物结构由 [cangjie-skill](https://github.com/kangarooking/cangjie-skill) v2.5.0 完成（MIT License，作者 kangarooking）：`.cangjie/capabilities/` 下的 `verified.yaml`、两张卡与 `book/` 由它编译成 `out/dist/photo-to-art` 的 single 变体，并负责 schema 校验、预算检查与原子发布。感谢作者把这套「把长内容蒸馏成可执行技能」的工具链开源。

说明：本仓库**不分发 cangjie-skill 的源代码**，只分发由它生成的产物；要自己重新编译，请按上游仓库的 MIT 许可安装使用。

## 许可

[PolyForm Noncommercial 1.0.0](LICENSE)（`PolyForm-Noncommercial-1.0.0`）。

- 可以：个人学习、研究、试验、爱好项目、教学与非营利组织使用，也可修改与分发（须保留许可与署名）。
- 不可以：任何商业用途，包括拿它做付费服务、产品或商业工作流。
- 商业授权：在仓库开 issue 联系作者。

## 已知限制

- 「只是滤镜」判据对银盐不适用（银盐按定义保留细节），改判颗粒与阶调。
- 淡彩画种下自动色相分类器会读成中性，色相判断需要目视复核。
- 水墨不给焦墨指令会稳定压成高调（实测 span 2.34），必须写死。
- 赛璐璐的风格与结构在此画种上成反比：越平涂，桥越往上漂。
- 出图通道不稳定时按 D-02 降级为只给提示词，不假装出过图。
