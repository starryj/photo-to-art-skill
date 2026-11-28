# P1 关键实验设计 · v0.1

> 一个问题：**这个技能该做成「直接出图」还是「只给提示词」？**
> 一次跑完，不边跑边改设计。记录表：`exp/records.csv`；记录规矩：跑完一张就填一行，不补记。
> 前提：等 seedream 额度 2026-11-30 23:59:59 重置。dashscope 欠费，不用。

---

## 一、素材

| 代号 | 文件 | 画幅 | 选它的理由 |
| --- | --- | --- | --- |
| A | `photo-vision\out\analysis\dsc-7326\source.webp` | 竖 | 竖向构图，主体与地平线关系明确，最适合看结构锁有没有生效 |
| B | `photo-vision\out\analysis\blue-hour-village-v2\source.webp` | 横 | 冷调、低反差、大面积渐变，最容易暴露「画种失真」与「糊成一片」 |

两张都有现成 `measure.json`，不必重跑原图量测（需要时再跑，命令见第四节）。

---

## 二、矩阵（15 张）

| 组 | 照片 | 画种 | 通道 | 次数 |
| --- | --- | --- | --- | --- |
| A1–A6 | A | 水墨 / 水彩 / 木刻 × 2 | `generate_image` | 各 2 次 = 6 |
| A7–A12 | A | 水墨 / 水彩 / 木刻 × 2 | `edit_image` | 各 2 次 = 6 |
| B1–B3 | B | 水墨 / 水彩 / 木刻 | 取 A 里更好的那个通道 | 各 1 次 = 3 |

**为什么两个通道都跑**：`edit_image` 带参考图，结构锁应该更稳，但容易退化成滤镜；`generate_image` 结构锁不住，但画种更像。这个对照决定卡的默认路径。

**为什么只 3 个画种**：黑白银盐与钢笔线描更像「处理」，油画笔触太吃模型能力；先跑最像画、也最容易互相混淆的三个（水墨／水彩／木刻）。跑完若有余额，再补黑白与钢笔各 1 张作旁证，计入备注不入阈值。

---

## 三、每张记录什么

| 字段 | 怎么取 |
| --- | --- |
| `accept` | 只看「能不能交给人看」，`yes` / `no`，配一句理由 |
| `crit_hits` | 对 `docs/forms.md` 该画种的判据逐条判，记命中条数（0–5） |
| `horizon_dy_pct` | 成品与原图 `main_horizontal_line` 的 y 差，按画高归一化，取绝对值 |
| `centroid_shift_pct` | `subject_candidates` 主候选质心位移，按对角线归一化 |
| `tone_gap` | 成品与原图明暗跨度（p95/p5）之差，记「档」，≤1 档算过 |
| `fail_mode` | `structure` / `filter` / `style-drift` / `face` / 空 |
| `retries` | 该张重出次数（总预算 2 次，超过记 `over`） |
| `notes` | 一句话，写「哪一句提示词起的作用」 |

**判定纪律**：`accept` 先判，判完再量数值。不要先看图量数据再回头改「能不能交」。

---

## 四、量测做法

```powershell
# 原图（若已有 measure.json 可跳过）
& python G:\AI_Workspace\04-MadeMySkills\photo-vision\tools\measure_photo.py `
  G:\AI_Workspace\04-MadeMySkills\photo-vision\out\analysis\dsc-7326\source.webp `
  --out G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\exp\a-src --max-side 1400

# 成品（每张一条）
& python G:\AI_Workspace\04-MadeMySkills\photo-vision\tools\measure_photo.py `
  G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\exp\a-ink-gen-1.png `
  --out G:\AI_Workspace\04-MadeMySkills\photo-to-art\out\exp\m-a-ink-gen-1 --max-side 1400
```

对照口径：只看两个数（地平线 y、主候选质心）与一个档（明暗跨度），不做全字段比对——成品是画，纹理类字段本来就会变。

**注意**：段内不要用管道重定向给外部程序（会报 `\\.\pipe\LOCAL\dotnet_...` denied），直接 `& python ...`。

---

## 五、结论怎么下

| 观测 | 结论 | 后续动作 |
| --- | --- | --- |
| 可接受率 ≥60% 且结构合格 ≥8/12 | 成图型 | 默认交付样张；`render-check` 做成完整验收卡 |
| 40–60% | 维持「提案 + 1 张样张」 | D-02 口径不变，`render-check` 保留但写「样张仅供参考」 |
| <40% | 提案型 | 出图降为可选；卡的主产出改成提示词 + 结构锁清单 + 验收清单 |

**另外三个必须回答的问题**（写进 P1 结论）：
1. 哪个通道更适合默认？——看 A 组同画种下 `structure` 失败率与 `filter` 失败率的差。
2. 哪个画种最稳、哪个最差？——决定是否砍画种（砍了要重跑盲测）。
3. 「只是滤镜」出现频率多高？——高于 1/3 就在卡里加一条硬判据。

---

## 六、跑之前的检查

- [ ] seedream 额度已重置（打一次最小请求确认，不拿正式样张试额度）
- [ ] 六画种英文句已按实际模型反馈校准过一遍（至少改一处措辞）
- [ ] `out\exp\` 已清空，旧图不留（十一要求临时目录用完即删）
- [ ] `records.csv` 表头与字段和本文件第三节一致
