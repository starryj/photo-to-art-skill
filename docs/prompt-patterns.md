# 提示词骨架 · v0.1（P0 工作稿）

> 用途：给入口卡与 `render-check` 供内容。中文说明，提示词正文用英文（模型对英文的画种词更稳）。
> 一条铁律：**先写结构锁，再写画种。** 顺序反了，模型会先按画种重排画面，结构就没了。

---

## 一、五段骨架

```
[画种与媒介] + [结构锁] + [明暗与色阶处理] + [细节密度与留白] + [禁止项]
```

示例（水墨，骨架档）：

```
Chinese ink-wash painting (xieyi) on raw xuan paper, wet bleeding edges with dry-brush
accents. Keep the composition locked: same framing, same horizon height, same subject
position and scale, same placement of the brightest mass. Convert the tonal structure
into 3–4 ink values; leave the sky as bare paper white, not white paint; no outlines.
No text, no watermark, no frame, no signature, no photorealism.
```

---

## 二、六个画种的可复用句

**黑白银盐**
```
black-and-white silver gelatin print, fine even grain, deep blacks with detail, bright
highlights that still hold texture. Keep the composition locked as in the source.
No sepia, no color cast, no digital noise.
```

**水墨**
```
Chinese ink-wash (xieyi) on raw xuan paper: 3–4 ink values from pale wash to scorched
black, wet bleeding edges, dry-brush texture, unpainted paper as mist. Forms are shaped
by ink edges and negative space, not by outlines. Keep the composition locked.
```

**水彩**
```
transparent watercolor on cold-press paper: layered washes where darker values are built
by glazing, one hard drying edge and one soft wet-in-wet edge per shape, highlights left
as bare paper, no opaque white, no impasto. Keep the composition locked.
```

**钢笔线描**
```
black ink pen drawing on white paper: hatching only, three line densities, cross-hatching
in the darks, unmarked paper in the lights, no wash, no grey fill, forms closed by line.
Keep the composition locked.
```

**木刻**
```
woodblock print on washi: at most three flat tones, hard edges, carved white lines inside
black masses, visible gouge direction, slight registration offset. No gradients, no
half-tones. Keep the composition locked.
```

**油画**
```
oil painting with visible brushwork: thin transparent darks, thick impasto in the lights,
broken and dragged edges, color unified toward one temperature, no photographic detail.
Keep the composition locked.
```

---

## 三、结构锁句（两档）

**骨架档（默认）**
```
Keep the composition locked: same framing and aspect ratio, same horizon height, same
subject position and scale, same placement of the brightest mass. Change only the medium,
the marks, the color treatment and the level of detail.
```
中文对照：机位、画幅、地平线高度、主体位置与大小、最亮块位置都不动；只换媒介、笔触、色彩处理与细节密度。

**重排档（用户说「画意为主」「不用像原片」时）**
```
Recompose freely for the painting's sake. Keep the subject recognizable, the tonal key
(high-key or low-key) unchanged, and the main direction of gaze if there is one.
```
中文对照：可以挪地平线、删元素、改比例；只保题材可辨、明暗基调、视线方向。

---

## 四、两个通道的写法差异

| | `edit_image`（带参考图） | `generate_image`（纯文字） |
| --- | --- | --- |
| 首句 | "Repaint the attached photograph as …" | 直接描述场景与画种，不写「这张照片」 |
| 结构 | 可锁：结构锁句有效 | 锁不住：只能描述构图，验收不判结构 |
| 常见失败 | 只做滤镜：细节全留、边缘不变、颗粒是数字噪点 | 题材走样：主体、比例、光线全变 |
| 负向必须加 | `filter, posterize, edge-preserving smoothing, photo` | `photo, photorealistic, 3D render` |
| 适合 | 同一张照片的另一种形态（默认） | 只要一张同题材的画，或提案演示 |

**判「只是滤镜」的三条**：细节密度几乎没降；边缘与原图逐像素对齐；颗粒是均匀数字噪点。命中两条即判失败，不必再看画种判据。

---

## 五、必须写死的四条

1. **纸／媒介**：raw xuan paper / cold-press watercolor paper / washi / canvas / white drawing paper。
2. **边缘性质**：wet bleeding edge、hard drying edge、dry brush、carved edge、broken edge——至少写一个，否则模型给平滑渐变。
3. **明暗阶数**：3–4 ink values、three flat tones、three line densities——给出数字，模型才知道要减。
4. **禁止项**：`no text, no watermark, no signature, no frame, no border, no collage, no split screen, no photorealism`。

**不写在世画家名字**：用画种与技术词（xieyi、ukiyo-e 技法名、impasto），不写「某某风格」。既避免风格模仿争议，也让提示词可复现。

---

## 六、重试口径

每次失败只改一句，别整段重写：

| 失败形态 | 改哪一句 |
| --- | --- |
| 结构塌（主体位移/消失/地平线跑） | 加强结构锁句，补 "do not move or resize the subject" |
| 画种不像（还是照片） | 补媒介与边缘句，负向加 `photo, filter` |
| 细节糊成一片 | 加 "simplify to 3 values"，负向加 `fine detail, texture` |
| 假纹理（贴图感/网点感） | 加 "hand-made marks, irregular"，负向加 `digital noise, halftone, filter` |
| 脸崩（人像） | 先降强度重出一次；仍崩则改剪影/远景，不第三次硬试 |

**预算**：每张最多 2 次生成（1 主 + 1 重试）；第 3 次必须换画种或停下来问用户，不许静默连刷。
