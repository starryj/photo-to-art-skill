# art-direction — 定画种、定结构锁档、出提示词

> 用途：拿到一张照片和一句「想把它变成画」，判断该走哪个画种、为什么不是别的、结构锁到哪一档，最后给出能直接用的提示词。不负责验收（那是 render-check），不负责评照片好坏（那是 photo-rx）。

## R — 依据 (Reading)

本包不以新书为据，依据只有三处，且都可查：

> 给一张照片 + 一个画种，输出「把它重做成画」的可执行方案。
> ——`HANDOFF-photo-to-art.md`

> 每条判据必须回答「在成品上看哪里、看到什么」；形容词不进表。每画种 3–5 条，命中 ≥3 判成立，2 条判弱，≤1 判失败。
> ——本包 `DECISIONS.md` D-03

> 默认锁骨架（地平线、主体质心、主分割线、亮池不动）；说「画意为主」时切重排档。
> ——本包 `DECISIONS.md` D-02（十一 2026-11-27 拍板原文）

口径声明：八画种的「画家可达」栏是定义性判据；「模型可达」栏已用同一张照片（dsc-4003，即梦网页版、各 1 张、无重试）做过首轮校准，实测行见本卡「首轮实测校准表」。未实测的条件仍只能写成「待测」，不得写成结论。

## I — 方法论骨架 (Interpretation)

**转画的难点不是滤镜，是「先判该走哪条路，再决定锁到多死」。** 顺序固定为六步，不许跳：

1. **先读四个量，不先问「你喜欢哪个画种」。** 喜欢是结果，不是依据。四量：明暗跨度（亮暗比 ≥4:1 算大）、细节密度（边缘/高频，看窗格、叶脉、砖缝这类东西的多少）、边缘软硬（雾、水汽、失焦＝软）、色彩角色（色相是否在承担区分主体的活）。
2. **用量去匹配画种，给出首选 + 备选 + 一句理由。** 理由必须指向量，不能指向口味（「因为它反差大，木刻的两阶正好接得住」可以；「因为木刻高级」不行）。
3. **查硬冲突。** 色彩本身是内容（去掉颜色就认不出内容或失义）时，黑白／木刻／水墨一律不选，其它三项都指向它们也不选。
4. **定结构锁档，并写出四个锚点。** 骨架档锁：地平线高度、主体位置与大小、主分割线、最亮块位置；重排档只保：题材可辨、明暗基调、视线方向。档位由用户的话触发，不由模型猜。
5. **选通道。** 默认 `edit_image`（带参考图，结构锁得住）；`generate_image` 只在「只想要同题材的一张画，不要求像原片」时用，且验收不判结构。
6. **出提示词，五段顺序固定：** 画种与媒介 → 结构锁 → 明暗与色阶 → 细节与留白 → 禁止项。顺序反了，模型先按画种重排画面，结构就没了。

**八画种速查（判据全文见本节后，实测读数见本卡「首轮实测校准表」）**

| 画种 | 一句话 | 最稳的三条判据（模型可达，首轮已校准） | 明显不适配 |
| --- | --- | --- | --- |
| 黑白银盐 | 只留光的层次与颗粒 | 明暗阶 ≥4；高光不死白暗部不死黑；颗粒均匀 | 原片低反差、大面积同色 |
| 水墨写意 | 以墨代色，留白承担空气 | 墨阶 ≥3；虚实有主次；湿边与枯笔并存 | 细节极密（建筑立面、人群） |
| 水彩 | 颜色靠水带，白靠纸留 | 一处硬边一处湿边；无厚涂；色块边缘有回流 | 强明暗对比（做不出死黑） |
| 钢笔线描 | 用线的密度代替灰阶 | 单色无灰阶；轮廓由线闭合；细节被转译成线 | 靠色彩区分主体 |
| 木刻版画 | 只有刻掉与留下 | 色阶 ≤3 且硬边；无中间调；黑是面积不是线 | 层次极多（皮肤、云层） |
| 油画笔触 | 用笔把光堆起来 | 笔触可见；无照片级细节；色彩更整体 | 细节就是内容（文字、招牌） |
| 素描 | 用石墨的多次叠线换灰阶 | 灰阶 ≥4 档且暗部是排线不是涂黑；可见笔触方向与擦痕；无彩 | 强反差黄昏（易被拉成白天） |
| 扁平赛璐璐 | 粗轮廓 + 平涂色块 | 每形 2–3 平涂色、硬边阴影、无渐变；粗闭合轮廓；无纹理 | 人物特写（会是无脸剪影）；要求结构严丝合缝 |

**八画种判据全文（每画种 5 条；命中 ≥3 成立、2 弱、≤1 失败）**

每条都写成「在成品上看哪里、看到什么」。`[稳]` 是首轮实测中模型能稳定交付的条目，验收先看这几条；`[弱]` 是常见失败点，写提示词时就要堵。

**黑白银盐**
1. 全图无彩：Lab 彩度全场接近 0，没有一处靠色相区分主体与背景。`[弱]`
2. 明暗跨度 ≥4:1，高光不是死白、暗部不是死黑——亮部仍有层次，暗部仍有结构。`[稳]`
3. 颗粒随机均匀，是银盐颗粒不是数字噪点。`[弱]`
4. 局部反差有来处：靠遮挡、加减光形成，不是全局拉对比。`[稳]`
5. 中间调不发灰：灰部有方向、有边界。

**水墨写意**
1. 墨阶 ≥3：焦、浓、重、淡、清里至少三档，过渡靠水痕不靠软刷。`[稳]`
2. 留白是纸或雾，不是白颜料涂出来的。`[弱]`
3. 湿边与枯笔并存：一处水渍外扩，一处飞白。`[弱]`
4. 无闭合轮廓线：形靠墨块边缘与留白挤出来。
5. 虚实有主次：一处实压住画面，其余让位。`[稳]`
- 不加焦墨指令会稳定压成高调（实测 span 2.3、bright 69%）：提示词必须写死焦墨与「人群最暗」。

**水彩**
1. 透明叠色：深色是一层层叠出来的，下层边界还能透出来。`[弱]`
2. 最亮处是纸白，不是白颜料。`[弱]`
3. 一处硬边（水干收边）与一处软边（湿中扩散）。`[稳]`
4. 无厚涂、无不透明高光块。
5. 有水痕或颜料沉淀。
- 必须写死一处饱和色，否则淡彩会被读成灰（实测分类器把蓝读成中性 100%）。

**钢笔线描**
1. 单色、无灰阶：只有线的疏密，没有灰块。
2. 至少 3 档线密度，暗部是交叉排线不是涂黑。
3. 轮廓由线闭合，亮部留纸白不画。`[稳]`
4. 同一块面排线方向一致，按结构转折换向。
5. 细节被转译成线（窗格、叶脉、栏杆），不是照片细节描摹。`[稳]`

**木刻版画**
1. 色阶 ≤3 且硬边，无渐变。`[稳]`
2. 无中间调：只有「刻」与「不刻」。
3. 刀痕有方向性，分区各有方向。`[弱]`
4. 黑是面积不是线；黑块内可留白线，但不是描边。
5. 套色允许 1–2px 错位与露白，是特征不是缺陷（默认走套色，单色版观感偏干，见 D-06）。

**油画笔触**
1. 可见笔触：方向、堆叠、拖尾都在。`[稳]`
2. 暗部薄、亮部厚（impasto），暗处透底色。`[弱]`
3. 边缘可拖可刮，轮廓不精确。`[弱]`
4. 色彩更整体：提纯或统一色温，不照搬原片颜色。`[稳]`
5. 无照片级细节：毛孔、砖缝、发丝被笔触替代。`[稳]`

**素描**
1. 灰阶 ≥4 档，暗部是排线不是涂黑。`[稳]`
2. 可见笔触方向与擦痕。`[稳]`
3. 全图无彩。
4. 高光是橡皮留白，不是白颜料。
5. 线条随形体转折。
- 会把低照度拉平（实测 p5 3.8→46.6）：给黄昏/夜景必须先写死低 key。

**扁平赛璐璐**
1. 每形 2–3 个平涂色，无渐变。`[稳]`
2. 硬边阴影，不软过渡。`[稳]`
3. 粗闭合轮廓。`[稳]`
4. 无纹理、无网点、无纸纹。
5. 低饱和内敛配色。
- 人群易成无脸剪影，是画种特征；风格与结构反比（v0.2 判据 5/5 但桥面 +4.1pp）。



**画种选择表（首轮实测后修订）**

| 明暗跨度 | 细节密度 | 边缘 | 色彩角色 | 首选 | 备选 |
| --- | --- | --- | --- | --- | --- |
| 大 | 低 | 硬 | 弱 | 木刻 | 黑白 |
| 大 | 高 | 硬 | 弱 | 钢笔 | 木刻 |
| 大 | 中低 | 软 | 弱 | 水墨 | 黑白 |
| 大 | 中 | 软 | 强 | 油画 | 水彩 |
| 中 | 高 | 硬 | 强 | 油画 | 钢笔 |
| 小 | 中低 | 软 | 强 | 水彩 | 油画 |
| 小 | 中低 | 软 | 弱 | 水墨 | 水彩 |
| 小 | 高 | 软 | 弱 | 钢笔 | 水墨 |
| 中 | 中高 | 软 | 弱 | 素描 | 水墨 |
| 中 | 中 | 硬 | 中 | 扁平赛璐璐 | 木刻 |

**首轮实测校准表（同一张 dsc-4003，即梦网页版，各 1 张、无重试；桥面行原值 0.475，影调 span 原值 17.79）**

| 画种 | 桥面 Δpp | 影调 span | 判据 | 结论 |
| --- | --- | --- | --- | --- |
| 黑白银盐 | +0.2 | 10.73 | 4/5 | 成立；颗粒偏数字 |
| 水墨写意 | −13.0 | 2.34 | 3/5 | 弱：高调塌陷，暗部只 2% |
| 水彩 | −0.1 | 2.08 | 4/5 | 成立；偏淡，蓝被读成中性 |
| 钢笔线描 | −0.1 | 4.74 | 5/5 | 成立；结构最准 |
| 木刻套色 | 0.0 | 6.16 | 5/5 | 成立；岸线仍上抬、滩被吃 |
| 油画笔触 | +0.2 | 3.09 | 5/5 | 成立；低 key 与黄昏蓝都在 |
| 素描 | +0.1 | 2.1 | 5/5 | 成立；基调被拉成白天 |
| 扁平赛璐璐 v0.2 | +4.1 | 2.08 | 5/5 | 成立；风格与结构反比 |

**首轮实测的两条硬结论（写死在卡里，别靠先验）**
- **素描会把明暗基调拉平。** 同一张黄昏照，素描版 p5 从 3.8 跳到 46.6，水与天并成一个亮度带，桁架行被岸线抢走峰值。所以给素描必须同时写死「保留低 key：天空最暗处仍是近黑，水面比天空暗」；只要用户要的是黄昏、夜景、低照度，先提醒这一条。
- **扁平赛璐璐的风格与结构是反比的。** 越把人群/浪花压成平涂，判据越全（4/5 → 5/5），但桥面漂得越多（+1.5pp → +4.1pp）、滩被吃掉更多。默认给 v0.2（写死平涂剪影），交付时同时报两组数，让用户在「风格纯」与「结构准」之间挑，不替他选。

**两个通道不是可互换的。** `edit_image` 的失败形态是「只做滤镜」（细节没降、边缘与原图逐像素对齐、颗粒是数字噪点）；`generate_image` 的失败形态是「题材走样」（主体、比例、光线全变）。所以结构锁句只在 edit 通道有效；gen 通道只描述构图，不承诺保真。

**强度用一句话控制，不用参数堆。** 轻档：`Change only the surface: medium, marks, texture.` 重档：`You may simplify aggressively and let the drawing depart from the photograph.` 平台有滑杆时（SD denoise 0.55–0.65 / 0.75–0.85；MJ `--iw` 1.75）与这句话配合，别两头同时拉满。

**提示词句库（五段骨架：画种媒介 → 结构锁 → 明暗色阶 → 细节留白 → 禁止项）**

| 画种 | 媒介句（可直接粘） |
| --- | --- |
| 黑白银盐 | `black-and-white silver gelatin print, fine even grain, deep blacks with detail, bright highlights that still hold texture` |
| 水墨 | `Chinese ink-wash (xieyi) on raw xuan paper: 3–4 ink values from pale wash to scorched black, wet bleeding edges, dry-brush texture, unpainted paper as mist` |
| 水彩 | `transparent watercolor on cold-press paper: layered washes, one hard drying edge and one soft wet-in-wet edge, highlights left as bare paper, no opaque white` |
| 钢笔 | `black ink pen drawing on white paper: hatching only, three line densities, cross-hatching in the darks, unmarked paper in the lights, no wash` |
| 木刻 | `woodblock print on washi: at most three flat tones, hard edges, carved white lines inside black masses, visible gouge direction, slight registration offset` |
| 油画 | `oil painting with visible brushwork: thin transparent darks, thick impasto in the lights, broken and dragged edges, color unified toward one temperature` |
| 素描 | `graphite pencil drawing on white paper: four values built by layered hatching, no smudging to black, eraser lifts for highlights, no color` |
| 扁平赛璐璐 | `flat cel-shaded illustration: bold closed outlines, 2–3 flat colors per shape, hard-edged shadows, no gradients, no texture, low-saturation palette` |

结构锁两句（按档选一句，别改词）：
- 骨架档：`Keep the composition locked: same framing and aspect ratio, same horizon height, same subject position and scale, same placement of the brightest mass. Change only the medium, the marks, the color treatment and the level of detail.`
- 重排档：`Recompose freely for the painting's sake. Keep the subject recognizable, the tonal key (high-key or low-key) unchanged, and the main direction of gaze if there is one.`

必写四条（缺一条就会出问题）：① 纸／媒介（raw xuan / cold-press / washi / canvas / white paper）；② 边缘性质（wet bleeding / hard drying / dry brush / carved / broken）；③ 明暗阶数（3–4 ink values、three tones、three line densities）；④ 禁止项 `no text, no watermark, no signature, no frame, no border, no collage, no split screen, no photorealism`。

改一句对照：结构塌 → 加 `do not move or resize the subject`；还是照片 → 加媒介与边缘句、负向补 `filter, photo`；细节糊 → 加 `three values`；纹像贴图 → 加 `hand-made irregular marks`、负向补 `halftone, digital noise`；脸崩 → 先降强度一次，仍崩改剪影／远景。

## A1 — 应用示例 (Application Example)

**假设例（只演示推理链，不是真实照片）**：一张竖幅山谷照，晨雾占上半幅，暗部是近处树影，整体低反差，无强色相对比。

- 四量：明暗跨度小（≈2:1）、细节密度中低、边缘软（雾）、色彩角色弱。
- 匹配：小 × 中低 × 软 × 弱 → 首选水墨，备选水彩。
- 硬冲突：无（颜色不承担区分）。
- 档位：用户说「想挂起来，但有照片的感觉」→ 骨架档。
- 提示词（节选）：`Chinese ink-wash painting in xieyi manner, on raw xuan paper … wet bleeding edges … unpainted paper left as mist … Keep the composition locked: same framing, same horizon height, same subject position and scale, same placement of the lightest mass.`
- 为什么不是水彩：这张的看点就是「雾与树影的虚实」，水墨的留白直接承担空气；水彩要靠透明叠色制造纵深，在这种低反差、无彩的题材上会整体发灰。

**反例**：同一张图若用户说「想要彩色的、像画册里那种」→ 此时色彩角色从弱变强，首选改为油画或水彩，水墨降为备选，并说明「水墨会丢掉你想要的彩色」。

## A2 — 触发场景 (Future Trigger) ★

该接：
- 「这张照片能改成油画吗」「想要水墨风」「帮我做成水彩」
- 「给我一段能去别的平台跑的提示词」
- 「要保留构图，只换风格」「不用像原片，画出味道就行」（→ 重排档）
- 「黑白／木刻／钢笔哪种更适合这张」

不接：
- 「这张照片哪里不对／打几分」→ photo-rx（frame-critique）
- 「保留原图，旁边加个抽象面板」→ photo-abstract-editorial
- 「给我一套滤镜预设／批量 200 张自动转」→ 超出范围，说明不做预设、批量需明说张数
- 「完全照我的想象画一张，不要参考这张照片」→ 纯创作，转通用生图

## E — 可执行步骤 (Execution)

1. 读图判四量；有 `measure.json` 就用 `tone` / `edge_intrusion` / `hue_families`，没有就目视并声明「目视判断」。
2. 查选择表 → 首选 + 备选 + 一句量化的理由；查硬冲突。
3. 定档：用户没提「画意」就默认骨架档，并在交付里写明锁了哪四个锚点。
4. 选通道：默认 edit；用户明确「不用像原片」才用 gen。
5. 写提示词：五段骨架 + 中英两版（中文平台给中文句）。句库与必写四条见本卡「提示词句库」。
6. 出图：每张最多 2 次（1 主 1 重试），失败只改一句；第 3 次必须换画种或停下来问。
7. 交 render-check 验收；判据用本卡「八画种判据全文」，失败形态按固定列记回（accept / crit_hits / horizon_dy_pct / centroid_shift_pct / tone_gap / fail_mode / retries）。
8. 交付顺序：判断 → 结构锁清单 → 提示词 → 样张 → 验收结论 → 一句「这张要更好看，该换什么」。

## B — 边界 (Boundary) ★

**不做的**
- 不评照片本身的好坏、不给六维分（photo-rx 的活）。
- 不保留原图做拼贴或抽象面板（photo-abstract-editorial 的活）。
- 不做滤镜预设、不做 App 参数表、不做批量自动化。
- 不写在世艺术家的名字当风格说明；只写画种与技术词（xieyi、impasto、gouge）。既避免模仿争议，也让提示词可复现。

**必须先说的**
- 额度／通道不可用时，先把提示词交出去并说明「这次出不了图」，不假装出过。
- 人像：出图前一次性告知三条（脸会失真、肖像权仍受原片约束、交付注明重绘）；成品脸崩先降强度重试 1 次，仍崩改剪影／远景，不第三次硬试。选扁平赛璐璐时另加一句：这个画种很可能给无脸剪影，那是画种特征，不是出错了。
- 素描 + 黄昏/夜景：先说明明暗基调会被拉平（实测 p5 从 3.8 抬到 46.6），要保住低 key 必须在提示词里写死「天空最暗处仍近黑、水面比天空暗」。
- 批量：用户没明说张数，就只做 1 张样张。

**失败模式不是拒收理由，是这张卡要主动纠正的东西**
- 结构塌 → 加强结构锁句，补 `do not move, resize or remove the subject`。
- 只是滤镜 → 补媒介与边缘词，负向补 `filter, photo`。
- 画种失真（水彩画成油画）→ 只留该画种的媒介词，删掉别的画种形容词。
- 糊成一片 → 加 `three values`、`leave highlights as bare paper`。
- 纹理像贴图 → 加 `hand-made irregular marks`，负向补 `halftone, digital noise`。

**停止条件**
- 用户只要「好看不好看」且不接受判据时，停。
- 画面信息不足（截图过小、压缩严重、只有文字描述）时，先声明判断不可靠，只给相对建议。
- 用户要的成品依赖具体模型能力（例如「必须一模一样」），说明这是模型上限问题，不是提示词能解决的，不承诺。
