# photo-to-art · 对外试用提示词包 v0.1

> 用途：把下面的句子连同原图一起贴到别的平台试，看能不能真的从「照片」变成「画」。
> 一条铁律：**先结构锁，后画种**。句子顺序变了，模型会先按画种重排画面，结构就没了。
> 相关判据：`docs/forms.md`；写法原理：`docs/prompt-patterns.md`。

---

## 一、三步用法

1. **上传原图**，长边 ≥1600px；竖图别裁成横图，画幅一变结构锁就失效。
2. **贴整段英文**（英文对画种词更稳）；中文平台（即梦、豆包、通义）可换第二节的中文句。
3. **强度**：平台有滑杆就按下面调；没有滑杆就靠「轻重一句」控制（第三节）。

| 平台 | 怎么给图 | 用哪版 | 强度 |
| --- | --- | --- | --- |
| ChatGPT / Gemini | 直接上传图片 + 提示词 | 英文 | 无滑杆，靠句子；一次不满意补一句「keep the composition, only change the medium」 |
| Midjourney | 图片先传上去拿 URL，`/imagine prompt: <URL> <句子> --ar 2:3 --iw 1.75 --style raw` | 英文 | `--iw` 1.5 保结构、2.0 更贴原图；`--ar` 必须与原图一致 |
| 即梦 / 豆包 / 通义 | 参考图 / 图生图，权重给高 | 中文 | 参考强度 0.6–0.7 保结构 |
| SD / ComfyUI | img2img | 英文 + 负向 | denoise 0.55–0.65 保结构；0.75–0.85 画意 |

**期望**：保结构档下，地平线高度、主体位置、最亮块位置基本不动；画种特征能指认出来。做不到这两条，就是这次生成不合格，别怪「模型不行」——先看提示词顺序。

---

## 二、六个画种（英文主句 + 中文句）

### 1. 黑白银盐

```
Black-and-white silver gelatin print of the attached photograph. Convert everything to luminance:
deep blacks that still hold detail, bright highlights that still show texture, at least four
distinct tonal steps. Fine even film grain across the whole frame, slightly stronger in the
midtones. Keep the composition locked: same framing and aspect ratio, same horizon height, same
subject position and scale, same placement of the brightest area — change only the medium, the
grain and the contrast curve. No sepia, no colour cast, no posterization, no digital noise, no
text, no watermark, no border, no signature.
```

中文：把这张照片做成黑白银盐照片。全部转成明暗：黑要还看得出细节，亮要还看得出层次，至少四个明暗阶。全幅均匀细颗粒，中间调略强。构图锁死：画幅、地平线高度、主体位置与大小、最亮块位置都不动，只换媒介、颗粒和反差曲线。不要棕褐调、不要偏色、不要色阶断层、不要数字噪点、不要文字水印边框签名。

### 2. 水墨写意

```
Chinese ink-wash painting in xieyi manner, on raw xuan paper. Repaint the attached photograph
with brush and ink: three to four ink values from pale grey wash to scorched black, wet bleeding
edges where water spreads, dry-brush streaks where the brush runs out, unpainted paper left as
mist and sky. Forms are built by ink masses and negative space; no outlines, no flat fills.
Keep the composition locked: same framing and aspect ratio, same horizon height, same subject
position and scale, same placement of the lightest mass. No seals, no calligraphy, no signature,
no frame, no collage, no photorealism.
```

中文：宣纸上的写意水墨。用笔墨重画这张照片：三到四档墨色，从淡灰到焦墨；水会化开的湿边，笔干了留下的枯笔飞白；天空与雾留成不画的纸白。形靠墨块和留白挤出来，不勾线、不填色块。构图锁死：画幅、地平线、主体位置与大小、最亮块位置不动。不要印章、不要题字、不要签名、不要边框、不要拼贴、不要照片感。

### 3. 水彩

```
Transparent watercolor on cold-press paper, of the attached photograph. Build darker values by
glazing thin transparent layers, so the layer beneath still shows at the edges; leave the
brightest passages as bare paper with no paint; give each shape one hard drying edge and one
soft wet-in-wet edge; let pigment settle and bloom at the borders. No opaque white, no gouache,
no impasto, no grey fill. Keep the composition locked: same framing and aspect ratio, same
horizon height, same subject position and scale, same placement of the lightest area.
```

中文：粗纹纸上的透明水彩。深色靠一层层薄透明叠出来，下层色的边还透得出来；最亮处是白色纸面，不画；每个形一处水干后的硬边、一处未干的湿边；颜料在边上沉积、回流。不要不透明白、不要水粉、不要厚涂、不要灰色块。构图锁死：画幅、地平线、主体位置与大小、最亮块位置不动。

### 4. 钢笔线描

```
Black ink pen drawing on white drawing paper, of the attached photograph. Use line only: three
densities of hatching — sparse, medium, cross-hatched — with the darkest areas built by crossing
lines rather than filled black; leave highlights as unmarked paper; close forms with contour
lines; keep the hatching direction consistent within each plane and turn it only at structural
breaks. No wash, no grey tone, no stippling gradient, no halftone dots, no copied photographic
detail. Keep the composition locked: same framing, same horizon height, same subject position
and scale.
```

中文：白纸上的黑色钢笔画。只用线：疏、中、密三档排线，最暗处靠交叉线而不是涂黑；高光是没画的纸；形用轮廓线闭合；同一块面的排线方向一致，只在结构转折处换向。不要淡墨、不要灰调、不要点的渐变、不要网点、不要照抄照片细节。构图锁死：画幅、地平线、主体位置与大小不动。

### 5. 木刻版画

```
Woodblock print on washi paper, of the attached photograph. At most three flat tones — paper
white, one mid tone, solid black — with hard carved edges and no gradients; carve thin white
lines inside the black masses to describe structure; keep the gouge direction visible and
consistent per block; allow slight mis-registration and uneven ink. No halftone, no soft
shading, no airbrush, no photographic detail. Keep the composition locked: same framing, same
horizon height, same subject position and scale.
```

中文：和纸上的木刻版画。最多三个平色：纸白、一个中间调、纯黑；边缘硬，没有渐变；黑块里用刻出来的白线交代结构；刀痕方向看得出，按块区各自一致；允许轻微套色错位和墨不匀。不要网点、不要柔光渐变、不要喷枪、不要照片细节。构图锁死：画幅、地平线、主体位置与大小不动。

### 6. 油画笔触

```
Oil painting on canvas, of the attached photograph, with visible brushwork. Thin transparent
darks that let the ground show, thick impasto in the lights, broken and dragged edges where
shapes meet, colour unified toward a single temperature rather than copied from the photo. No
photographic detail, no airbrush smoothness, no digital filter look, no text. Keep the
composition locked: same framing and aspect ratio, same horizon height, same subject position
and scale.
```

中文：布面油画，笔触可见。暗部薄、透出底色；亮部颜料堆厚；形与形相接处边缘破开、拖刮；颜色往一个色温统一，不照搬照片。不要照片细节、不要喷枪般的平滑、不要数字滤镜感、不要文字。构图锁死：画幅、地平线、主体位置与大小不动。

---

## 三、轻重一句（卡在句尾，不改其它）

**轻档**（保结构，主要换质感）
```
Change only the surface: medium, marks, texture. Keep the original tonal structure nearly intact.
```
中文：只换表面——媒介、笔触、质感；原来的明暗结构基本不动。

**重档**（画意为主，可挪画面）
```
You may simplify aggressively and let the drawing depart from the photograph, as long as the
subject stays recognizable and the high-key or low-key key is unchanged.
```
中文：可以大幅简化、让画离开照片，只保题材可辨、明暗基调不变。

---

## 四、负向词

**支持负向框的**（SD / ComfyUI / 部分国产平台）直接填：

```
photo, photograph, photorealistic, 3d render, filter, posterize, edge-preserving smoothing,
soft gradient, airbrush, halftone, digital noise, text, watermark, signature, frame, border,
collage, split screen, blurry, low contrast
```

**Midjourney** 用 `--no photo, photorealistic, text, watermark, signature, frame`。

**ChatGPT / Gemini / 即梦** 没有负向框：把「不要什么」写成句尾一句，例如
`Do not make it look like a filtered photograph: no photo texture, no text, no border.`

---

## 五、看到问题改哪一句

| 现象 | 只改这一句 |
| --- | --- |
| 主体挪了／地平线跑了 | 结构锁后面补 `do not move, resize or remove the subject` |
| 还是照片，只是加了颗粒 | 补媒介词（raw xuan paper / cold-press paper / washi），负向补 `filter, photo` |
| 糊成一片黑或一片灰 | 加 `three values`、`leave highlights as bare paper` |
| 纹理像贴图、网点、数字噪点 | 加 `hand-made irregular marks`，负向补 `halftone, digital noise` |
| 变成另一个画种（水彩画成油画） | 只留该画种的媒介与边缘词，删掉其它画种的形容词 |
| 脸崩（人像） | 先降强度重出 1 次；仍崩就改剪影／远景，不要第三次硬试 |

**预算**：同一张图同一画种最多 2 次；第 3 次要么换画种，要么停。

---

## 六、最少试 4 张的路线（省额度）

1. 水墨 · 轻档（最容易一次性看出「画种成立不成立」）。
2. 水彩 · 轻档（看透明叠色与留白有没有做对）。
3. 木刻 · 轻档（看色阶能不能压到三档）。
4. 换一张反差更大的图，重复水墨（看是不是「只在某类图上成立」）。

四张里三张能交，这个技能就值得做成图型；只有一张能交，就按提案型做（只给提示词，不承诺样张）。
