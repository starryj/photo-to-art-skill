# 入口卡正文草稿（P2 转 verified.yaml 用）

> 状态：草稿。P2 时把下面的字段搬进 `.cangjie/capabilities/verified.yaml`，再跑 compile。
> 未决：photo-rx 的 `book:` 块在本包无对应书目，compile 是否允许缺 `book` 未验证——先按「无 book 块」写，编译失败再补一个说明性 book 块。

---

## entry

```yaml
entry:
  name: photo-to-art
  description: 把一张照片重做成画：先读四个量（明暗跨度、细节密度、边缘软硬、色彩角色）判该走哪个画种、
    为什么不是别的，再定结构锁档（骨架档：地平线/主体质心/主分割线/亮池不动；重排档：只保题材可辨与明暗基调），
    给出可复现的中英文提示词与一张样张，最后按画种判据验收。覆盖六个画种：黑白银盐、水墨写意、水彩、钢笔线描、
    木刻版画、油画笔触。不评照片本身好坏（photo-rx），不保留原图做拼贴（photo-abstract-editorial），
    不做滤镜预设、不做批量自动化、不承诺「保脸」。
  core_principles:
  - 转画的第一步不是选风格，是读四个量；口味是结果，不是依据。
  - 先结构锁，后画种。顺序反了，模型先重排画面，结构就没了。
  - 判据必须能指认「在成品上看哪里」；形容词不进判据。
  - 色彩本身是内容时，去色画种一律不选，哪怕其它三项都指向它。
  - 结构锁分两档：默认骨架档，用户说「画意为主」才切重排档，档位由用户的话触发，不由模型猜。
  - 两个通道不可互换：edit 的结构锁有效但易退化成滤镜；gen 画种更像但锁不住结构。
  - 生图通道不可用时，先交提示词并说明出不了图，不假装出过。
  - 每张最多 2 次；第 3 次必须换画种或停下来问，不许静默连刷。
  - 验收只判「能不能交、结构跑没跑、画种成不成立」，不打分、不评内容。
  - 失败模式是卡要主动纠正的东西，不是拒收理由。
  out_of_scope:
  - 照片本身的诊断、打分与选片（photo-rx 的 frame-critique / cull-select）。
  - 保留原图加抽象面板、拼贴与海报排版（photo-abstract-editorial 与排版类工具）。
  - 滤镜预设、修图软件参数、批量自动化与批量改名。
  - 影像真伪鉴别、色彩管理工程、器材评测。
  - 完全脱离原片的纯创作（那是通用生图）。
  - 承诺「和真人一模一样」或「脸部保真」。
  stop_conditions:
  - 用户只要「好看不好看」且不接受判据时，给一句结论后停。
  - 画面信息不足（截图过小、压缩严重、只有文字描述）时，先声明判断不可靠，只给相对建议。
  - 生图额度不可用且用户要成品时，交提示词并说明原因，不承诺出图时间。
  - 同一张图已重试 2 次仍不过时，停，换画种或问用户。
router_entry:
  name: photo-to-art
  description: 当用户问「把这张照片做成画／改成油画／水墨／水彩／木刻／钢笔／黑白」「这张能画成什么样」，
    或要一段能拿到别的平台跑的转画提示词，或问「哪种画种更适合这张」时使用。做法是先读四个量定画种与结构锁档，
    再给提示词与一张样张，最后按判据验收。不适用于照片诊断与打分（用 photo-rx）、保留原图的拼贴（用
    photo-abstract-editorial）、滤镜预设与批量自动化，也不适用于完全脱离原片的纯创作。
promotion_budget: 3
```

---

## capabilities

```yaml
- capability_id: cap.photo-to-art.art-direction
  revision: 1
  status: draft
  slug: art-direction
  title: 定画种与结构锁档
  importance: critical
  importance_rationale: 转画真正难的是「先判该走哪条路、锁到多死」，不是滤镜数量；它承接六画种判据表、
    选择表与两档结构锁，缺它则所有请求都会退化成「随手挑一个风格词」。
  one_liner: 读四个量 → 匹配画种与硬冲突 → 定档 → 选通道 → 五段提示词。
  intents:
  - 判断一张照片适合改成哪个画种
  - 要一段可复现的转画提示词
  - 决定结构锁到哪一档
  - 在 edit 与 gen 两个通道之间选
  keywords:
  - 转画
  - 油画
  - 水墨
  - 水彩
  - 木刻
  - 钢笔
  - 黑白
  - photo to art
  - restyle
  also_read:
  - render-check
  card: cards/art-direction.md
  frontmatter:
    description: 当用户说「把这张照片做成画」「改成油画／水墨／水彩／木刻／钢笔／黑白」，或要一段能拿去别的
      平台跑的提示词，或问哪种画种更适合这张时使用。先读明暗跨度、细节密度、边缘软硬、色彩角色四个量定画种与
      硬冲突，再定结构锁档（默认骨架档，说「画意为主」切重排档），选通道并给五段提示词。不适用于照片诊断打分、
      保留原图的拼贴、滤镜预设与批量自动化。
    tags:
    - photo
    - restyle
    - art
    - prompt

- capability_id: cap.photo-to-art.render-check
  revision: 1
  status: draft
  slug: render-check
  title: 成图验收
  importance: critical
  importance_rationale: 没有验收，转画就只剩「看起来还行」；它把结构容差、画种判据命中与「只是滤镜」三条
    固定成可复算的口径，并给出只改一句的修法，是成图型路径的必要一半。
  one_liner: 先判能不能交，再量结构三数，再对画种判据，最后归因五类之一并只改一句。
  intents:
  - 判断一张生成图能不能交
  - 检查结构有没有跑
  - 判断画种成不成立
  - 判断是不是只做了滤镜
  keywords:
  - 验收
  - 结构保真
  - 画种判据
  - 滤镜
  - render check
  - 结构跑了
  also_read:
  - art-direction
  card: cards/render-check.md
  frontmatter:
    description: 当用户问「这张画得行不行／能不能用／像不像水墨／结构还在不在」，或 art-direction 出图后要
      验收时使用。顺序固定：先判能不能交，再量地平线、主体质心、明暗跨度与原图的差，再按画种判据记命中条数，
      最后查「只是滤镜」三条并归因五类之一，只给一句修法。不打分、不评内容、不做色彩管理与修图。
    tags:
    - photo
    - review
    - quality
    - structure
```

---

## 搬迁清单（P2 逐项打勾）

- [ ] 确认 `book:` 块缺失是否可编译；不可则补说明性条目
- [ ] `verified.yaml` 写入 entry / router_entry / promotion_budget / 两条 capabilities
- [ ] 两张卡移到 `cards/`（已在位），检查首行格式 `# slug — 标题` 与 `## R / I / A1 / A2 / E / B` 节名
- [ ] `python cangjie.py doctor` 先过，再 `compile`
- [ ] 编译后核对 `out/dist/photo-to-art/SKILL.md` 是否带出六画种速查（若被截断，把速查表挪进 `book/overview.md`）
