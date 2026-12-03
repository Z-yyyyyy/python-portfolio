# 张耀尹 · Python 程序设计课个人网站 · 项目交接文档

> 作者：张耀尹（昆明理工大学理学院数据科学与大数据技术 2025 级）
> 接手者：_（核心技术人员）_
> 更新：2026-12-02（按技术同事反馈修订，v2）
> **版本控制基线：** commit `7dfaeae`（2026-12-02，git 已初始化）

---

## ▶ 30 秒上手

```powershell
# 1) 进入项目目录
cd E:\Python早鸟鉴赏

# 2) 起本地静态服务器（推荐；file:// 也能看，但以下会有差异）
python -m http.server 8000 --directory E:\Python早鸟鉴赏

# 3) 浏览器打开 http://127.0.0.1:8000/projects.html
```

**三个最核心文件（修改时会连带改到的）：**
| 文件 | 作用 |
|------|------|
| `projects.html` | 昆工摄影页，**核心动画**（三层透视飞图 + 斜对角小女孩）就在页内 JS 里 |
| `assets/journey.css` | 摄影页全部样式（三层 flow-layer / girl-track / road / beam / burst） |
| `about.html` | 关于我 + **3D 旋转画廊**（gallery.css + 页内 JS） |

**原作者 TODO（必须我本人之后补，接手者不要猜）：**
- ☐ `contact.html` 的真实邮箱与 GitHub 地址（目前是占位）
- ☐ 老师如果要求贴证书扫描图，需要我从 `文件素材/` 里自己挑几张来放
- ☐ CET-4 分数老师**明确要求不展示**，已按这个执行；若老师改口再回来改
- ☐ 获奖作品出处（本文档第七节）是我查 Awwwards/CSSDA/The FWA 的参考对象，仅作设计参考，**不是我方声明获奖**

---

## 一、前情提要（为什么做这个）

昆明理工大学《Python 程序设计》课程期末大作业。**最低要求 + 加分项扩展 + 自我表达** 三方面结合。

### 老师的硬性要求
- **阶段 1**：`hello.html`，内嵌 CSS，显示自我介绍（最小网页）
- **阶段 2**：4 页站点 + 共用外部 CSS，每页导航互达
- **加分方向**：精美、有设计感、不堆证书扫描图、体现 Python 专业技术

### 我自己加的
- 教室**投影强光下仍清晰**（酒红 + 白 + 墨黑，拒绝渐变糊背景）
- **比"自我介绍"更像作品集**——照片 + 动画 + 技术亮点
- **纯静态、零外部依赖**（教室可能断网；双击 html 也能看，但推荐 http.server）
- **沉浸式摄影叙事页**（黑色舞台 + 斜对角线透视 + 三层飞行照片）

---

## 二、作品定位

**11 个页面 + 3 个 CSS + 25 张原创摄影 + 若干技术作品截图** 的纯静态站点。

| 页面 | 作用 | 关键元素 |
|------|------|---------|
| `hello.html` | 阶段 1 最小网页 | ✅ 完成 |
| `index.html` | 首页 | hero + 快速入口 + 精选作品预览 + 摄影页入口横幅 |
| `about.html` | 关于我 | 技能 / 证书卡片 / 活动经历 / **3D 旋转画廊**（可点进 6 个详情） |
| `projects.html` | 昆工摄影页（核心） | 三层飞行照片 + 斜对角小女孩 + 25 张照片网格 + 灯箱 |
| `contact.html` | 联系我 | **邮箱 GitHub 是占位，需我本人填** |
| `details/mnist.html` | MNIST 手写数字识别 | 返回链接指向 `../about.html`（关于我） |
| `details/flask-dashboard.html` | Flask 数据看板 | 同上 |
| `details/titanic.html` | Titanic 生还率预测 | 同上 |
| `details/numpy-lab.html` | NumPy 综合实验 | 同上 |
| `details/math-modeling.html` | 数学建模校赛 A 题 | 同上 |
| `details/tips-viz.html` | Tips 数据集可视化 | 同上 |

**导航栏一致性：** 所有 11 页顶部都有同一个导航（首页/关于我/作品集/联系我），四页互达。

---

## 三、样式体系

三个外部 CSS，结构清晰：

| 文件 | 用途 | 被哪些页面引用 |
|------|------|--------------|
| `assets/style.css` | 共用主题（酒红 CSS 变量、导航、卡片、标签、按钮、详情页） | `index.html` / `about.html` / `projects.html` / `contact.html` / `details/*.html` |
| `assets/gallery.css` | 3D 圆环轮播（`transform-style: preserve-3d` + `rotateY + translateZ`） | `about.html` |
| `assets/journey.css` | 摄影页专用（三层 flow-layer / 道路 SVG / 小女孩轨迹 / 光束 / 光爆 / 暗角） | `projects.html` |

CSS 变量主题（在 `style.css` 顶部）：
```css
--wine: #722F37;          --wine-dark: #5A2228;
--wine-light: #E8D5D7;    --wine-pale: #F5ECEC;
--ink: #1A1A1A;           --ink-soft: #3B2C24;
--pink-glow: #F5A9C0;     --pink-far:  #22335C;
```

---

## 四、图片资源（作品页 → 图片映射表）

> 接手者校验链接断没断，直接查这张表。

### 摄影作品（projects.html + 网格）
| 目录 | 内容 | 分辨率 | 用途 |
|------|------|--------|------|
| `assets/images/kungong/` | kg01.jpg ~ kg25.jpg | 787×1400 竖幅，JPEG q86 | 飞行卡片主层（可点击放大）+ 灯箱全尺寸 |
| `assets/images/kungong/thumbs/` | kg01.jpg ~ kg25.jpg | 236×420，JPEG q80 | 飞行卡片中/远景层 + 网格缩略图 |

### 技术作品（about.html 3D 画廊 + details/*.html）
| 详情页 | 引用图片目录 | 目录内容 |
|--------|------------|---------|
| `details/mnist.html` | `assets/images/titanic/` | 复用 Titanic 项目里的 `feature_importance.png`（MNIST 作品没有独立图，用它当封面） |
| `details/flask-dashboard.html` | `assets/images/tips/` | Flask 看板用 Tips 项目的图（看板本身无截图，设计如此） |
| `details/titanic.html` | `assets/images/titanic/` | `confusion.png` / `corr_heatmap.png` / `feature_importance.png` / `flow.png` / `survive_age_sex.png` / `survive_sex_pclass.png`（6 张） |
| `details/numpy-lab.html` | `assets/images/numpy/` | `fig0~fig6`（流程图/散点图/热图/直方图/撒点示意图/收敛过程/图像对比，共 7 张） |
| `details/math-modeling.html` | `assets/images/numpy/` | 复用 `fig1_散点图.png` 当封面（建模论文截图未单独入库） |
| `details/tips-viz.html` | `assets/images/tips/` | `图1~图9`（9 张 Seaborn 组合图） |

### 活动经历（about.html）
| 目录 | 内容 | 用途 |
|------|------|------|
| `assets/images/activities/` | `modeling-event.jpg` / `modeling-host.png` / `student-union-host.jpg` | 画廊卡片 + 画廊 modal |

### ⚠️ 隐私红线（绝对不入库）
| 路径 | 内容 | 说明 |
|------|------|------|
| `assets/images/certs/` | CET4.pdf / 计算机二级证书.pdf / 奖状.pdf | **完全不被任何页面引用**。gitignore 已排除 |
| `文件素材/` | 原始竞赛论文 / 建模材料 / 证书原件 / 活动照片原图 | 私人物料，gitignore 已排除 |

### 重复说明
证书 PDF 在 `文件素材/` 和 `assets/images/certs/` 是两份副本。**保留 `assets/images/certs/`（因为它本来想当页面素材用但实际没引用）**，`文件素材/` 是原作者的私藏底稿。两份都在 gitignore 里。

### 工具产物（可删除，不影响交付）
| 路径 | 说明 |
|------|------|
| `.trae-html-share-packages/` | 工具生成的 html zip 包 |
| `.trae-*/` | 工具缓存 |
| `.screenshots/` | 浏览器自动测试截图 |

---

## 五、生成脚本（已补入库）

### `scripts/make_thumbs.py`（已验证可跑）
- 依赖：`Pillow`
- 作用：遍历 `assets/images/kungong/kg*.jpg`，缩略图宽 420 按比例缩，JPEG q80 输出到 `thumbs/`
- 已实现：**时间戳跳过**（源文件没更新就不重跑）
- 已跑过一次：25 张全部"已是最新"

### `scripts/extract_pdf_images.py`
- 依赖：`PyMuPDF`（`import fitz`）
- 作用：从任意 PDF 里批量提取内嵌 JPEG，命名为 `kg01.jpg ~ kgN.jpg`
- 原昆工画册 PDF **未入库**（是老师发的外部资源，版权不归我们）。接手者如果想复现，找张耀尹要那本 PDF 的路径，跑 `python scripts/extract_pdf_images.py <pdf路径> assets/images/kungong` 即可。

---

## 六、课程内容覆盖的专业技术

| 课程模块 | 本站展示的作品 | 用到的技术 |
|---------|--------------|-----------|
| NumPy 数值计算 | MNIST / NumPy 综合实验 | 纯 NumPy 手写 MLP 前向/反向、蒙特卡罗撒点、矩阵运算 |
| Pandas 数据处理 | Titanic / Tips 可视化 | 数据清洗、特征工程、相关性分析、Seaborn 9 图 |
| Flask Web | Flask 数据看板 | Flask 路由 + Pyecharts 10+ 张交互图表 |
| HTML/CSS（深入） | 全站 + 3D 画廊 + 摄影页动画 | CSS 变量主题、3D transform、perspective、conic-gradient（丁达尔光束）、多层 transform 组合、内联 SVG（积木小女孩） |
| Pillow 图像处理 | 缩略图脚本 | 批量缩放 + 重编码 |
| PyMuPDF（扩展） | PDF 提取脚本 | 遍历 PDF 页 → `page.get_images()` → `doc.extract_image()` |

> 关键加分点：课程是入门级 Python，但我展示了"Python 不仅是算矩阵——还能做看板、图像处理、和 HTML/CSS 结合做前端交互"。

---

## 七、摄影页动画核心实现（给接手者看）

### 舞台层级（`projects.html` 顶部黑色区域）
```
z-index 0 —— .journey-stage（黑色 + 多层径向渐变背景）
z-index 1 —— .stage-sky（星点漂移动画）
z-index 2 —— .stage-beams（丁达尔光束，conic-gradient，从消失点放射）
z-index 3 —— .vp-burst（消失点光爆 + 横向镜头光晕）
z-index 4 —— SVG .road（斜对角线道路 + 流动虚线 dashMove）
z-index 5 —— #flowFar（远景层 10 张，极小 108×192，极虚焦，用 thumbs）
z-index 5 —— #flowMid （中景层 8 张，中等 160×285，轻虚焦，用 thumbs）
z-index 5 —— #flowLayer（主层 12 张，大图 250×445，最清晰，用原图，可点击）
z-index 6 —— girl-track（小女孩，在所有照片之前，确保可见）
z-index 7 —— .stage-head（左上角标题）
z-index 8 —— .stage-vignette（暗角遮罩）
```

**透视参数：**
| 层 | perspective | 消失点 VP | 射线池 |
|----|------------|----------|--------|
| 主层 / 中景 | 1300px | `{x:0.70, y:0.185}` | 6 条 `RAYS` |
| 远景 | 1100px | `{x:0.68, y:0.180}` | 6 条 `RAYS_FAR`（偏左上避免重叠） |

### 核心透视公式（JS 逐帧执行）
```js
// 1) 位置：消失点 + 射线端点 + 进度 t（0→1）
const x = (VP.x + (ray.x - VP.x) * t) * W;
const y = (VP.y + (ray.y - VP.y) * t) * H;

// 2) 放大曲线：幂函数让远处变化慢、近处加速（t^1.30）
const s = scaleBase + scalePower * Math.pow(t, 1.30);

// 3) 3D 旋转强化纵深感
const ry = ((x/W) - 0.62) * 28 * t;        // 越偏越侧转
const rz = ray.tilt * (1 - t) * 0.75;       // 远处保留射线倾角

// 4) 虚实焦过渡（远处虚 → 中间清晰 → 近处轻虚）
const blur = t < 0.22 ? farBlur * (1 - t/0.22)
           : t > 0.78 ? nearBlur * ((t-0.78)/0.22)
           : 0;
```

**稳定的 transform 顺序**（曾踩坑）：
```
translate3d(x,y,0) translate(-50%,-50%) scale(s) rotateY(ry) rotate(rz)
```
从右往左生效，`translate(-50%,-50%)` **必须在 scale 之前**，这样缩放锚定中心，rotateY 也绕中心转。

### 去重机制（避免看出来是循环）
```js
const recentPhotos = [];   // 刚飞过的照片 f 列表
const RECENT_LOCK = 6;     // 锁 6 张

function pickPhoto() {
  const pool = PHOTOS.filter(p => !recentPhotos.includes(p.f));
  const p = pool.length > 0 ? pool : PHOTOS;
  return p[Math.floor(Math.random() * p.length)];
}
```

### 所有"随机"化（防止规律性观感）
- 射线：重生时从 6 条池子里随机 `pickRay(rays)`
- 速度：`speed * (0.75 + Math.random() * 0.5)`，每张独立 ±25%
- 起飞时刻：初始 `t = Math.random()`，错开 0~1 秒

### 小女孩轨迹（积木风格 SVG，背影版）
```js
const GIRL = { x0:0.175, y0:1.03, x1:0.675, y1:0.205, s0:0.95, s1:0.14 };
```
- 起点：道路下端外（x=0.175 屏宽，y=1.03 屏高）
- 终点：消失点附近
- scale 从 0.95 线性降到 0.14（由大变小 = 走远）
- opacity 做循环淡入淡出（t<0.05 淡入、t>0.9 淡出）
- z-index: 6 高于所有照片层，**始终可见**

### 3D 旋转画廊（about.html）
- `transform-style: preserve-3d`，每张卡片 `rotateY(i*60deg) translateZ(420px)` 摆成圆环
- 自动旋转 + 拖拽旋转 + 点击弹 modal 显示详情
- **已修 bug：** 之前 mousedown 无条件置 `isDragging=true`，卡片 click 永远被拦截；修复为 mousemove 位移 > 6px 才置 true

### loading="lazy" 已覆盖
飞行卡片（projects.html）和网格缩略图（projects.html）的 `<img>` 都已加 `loading="lazy"`。真正需要注意的是**主层那 12 张高清原图（787×1400）**，首屏会一起加载——它们走的是 `FULL(p.f)` 直接 src 赋值，不经过 lazy loading。

---

## 八、修改后自测清单

接手者改完之后，按这个顺序点一遍：

- [ ] `python -m http.server 8000` 能正常起，浏览器打开四个页面都不报错
- [ ] **index.html**：快速入口三卡片点击跳正确、精选作品预览图不裂、摄影页横幅可点
- [ ] **about.html**：
  - 3D 画廊自动旋转、拖拽旋转、点击卡片弹 modal、modal 关闭按钮有效
  - 证书卡片文字显示正常（CET-4 只有卡片无扫描图，计算机二级/奖状同理）
  - 活动经历图片不裂
- [ ] **projects.html**（重点）：
  - 顶部舞台：三层飞行照片可见（近大远小、近清远虚）、小女孩沿对角线走
  - 暂停按钮能切到"继续"
  - 点击主层照片 → 灯箱打开 → 左右箭头 + ESC 关闭
  - 向下滚到 25 张网格，每张图可点放大
  - 窗口缩小（<= 900px）切移动端样式，照片/小女孩等比例缩小
- [ ] **contact.html**：邮箱 GitHub 占位文字位置正确（原作者自己填）
- [ ] **details/*.html**：6 个详情页"返回关于我"按钮跳 `../about.html`，导航栏"作品集"跳 `../projects.html`
- [ ] 控制台（F12）**无红色错误**（404 警告允许，只要页面能正常显示）
- [ ] （如果加了）`prefers-reduced-motion: reduce` 检测能关闭动画

---

## 九、与获奖作品对比（仅作设计参考）

> ⚠️ 以下是我参考过的一些 Awwwards / CSSDA / The FWA 获奖作品，**仅作设计风格参考**，不是我方声明获奖。

| 参考方向 | 好作品的做法 | 我们的差距 | 可学习点 |
|---------|------------|----------|---------|
| **分层纵深** | Apple HIG layered image（2-5 层组合） | 我们做了三层但只是视觉层次，不是真正的空间分层 | 照片可以加"Z 轴浮动"动画，让中景偶尔飘过 |
| **相机漫游** | Event Horizon（Awwwards HM）用 Three.js 相机位移动画 | 我们是固定 VP + 卡片位移，不是真正的 3D 空间 | 如果要上获奖级别效果，Three.js 重写透视层；工作量大 |
| **滚动驱动** | Sleep Well（The FWA 从粒子迭代到 3D 场景）用 scrollY 驱动动画 | 我们是 auto-play + 暂停按钮，用户没有"介入感" | 改成滚一下走一下，让"我在这个场景里" |
| **性能控制** | GitHub Planet（CSS Winner）canvas 粒子 + WebGL | 我们 30 张卡片同时 filter: blur 是瓶颈 | 远景层换 canvas 粒子，性能好得多 |
| **动效曲线** | GSAP timeline + power2.out / expo.inOut | 我们用幂函数，在边界不够平滑 | 主层卡片进入镜头时可以"冲一下"（easeOutBack） |
| **可访问性** | 获奖作品普遍检测 prefers-reduced-motion | 我们**没加** | 一行代码就能加：`matchMedia('(prefers-reduced-motion: reduce)').addEventListener('change', ...)` |
| **鼠标交互** | 很多获奖 hero 用 mousemove 偏移消失点 | 我们 VP 是固定的 | 鼠标轻微偏移 VP ±3%，画面会"活"起来 |

---

## 十、还能优化的方向（按优先级）

### P0 —— 必须做
| # | 内容 | 说明 |
|---|------|------|
| 1 | **contact.html 邮箱 GitHub 填真实** | 原作者 TODO；接手者不要猜 |
| 2 | 跑一遍自测清单（见第八节） | 每次改完都要做 |

### P1 —— 强烈建议（观感提升明显）
| # | 内容 | 工作量 |
|---|------|--------|
| 3 | 改成**滚动驱动** hero 动画（`window.scrollY` 驱动 `t`） | 中等 |
| 4 | 鼠标跟随消失点（`mousemove` 时 VP ±3%） | 小 |
| 5 | 最靠近镜头的照片**特写时刻**：`t > 0.85` 时放大到 ~80vh，其他淡出 300ms，然后恢复 | 中等 |
| 6 | `prefers-reduced-motion` 检测 | 极小 |

### P2 —— 性能 / 技术升级
| # | 内容 |
|---|------|
| 7 | 用 GSAP 替换原生 rAF（30 张卡 timeline 更顺滑） |
| 8 | 远景层换 canvas 粒子（比 10 张小卡片性能好得多） |
| 9 | 真正的 WebGL 3D 空间（Three.js）—— 工作量大，建议只在有时间时考虑 |

### P3 —— 锦上添花
| # | 内容 |
|---|------|
| 10 | 照片标题"飘出"效果（`t > 0.6` 时标题上浮 10px 淡出） |
| 11 | 道路中线撒 20 个光粒子做"人行道"流动 |
| 12 | 小女孩偶尔摆头（给 .girl 加 `headTurn` keyframes） |
| 13 | 3D 画廊卡片从 8 加到 10（目前 6 技术作品 + 2 活动经历，还能加 2 个） |

---

## 十一、容易复现的坑（接手者必读）

| # | 问题 | 原因 | 修复 |
|---|------|------|------|
| 1 | **拖拽判定阈值 6px** | gallery.css 3D 画廊之前 `mousedown` 无条件 `isDragging=true`，click 被拦截 | `mousemove` 位移 > 6px 才置 true，`mouseup` 重置 |
| 2 | **内链误改** | 曾经 `replace_all` 把 details/mnist.html 里所有 `projects.html` 改成 `about.html`，导致导航栏也指错 | 永远**不要**对导航栏链接做 replace_all |
| 3 | **transform 顺序** | `translate(-50%,-50%)` 放错位置会导致缩放锚点错、rotateY 绕错中心 | 固定顺序：`translate3d(x,y,0) translate(-50%,-50%) scale(s) rotateY(ry) rotate(rz)` |
| 4 | **perspective-origin 必须有** | 没设就默认 50%/50%，消失点在正中，所有射线从中心射出会挤在一起 | 主层设 70%/20%、远景层设 68%/18% |
| 5 | **filter: blur 性能** | 30 张卡同时 blur 会重绘 | 远景层可以只给 opacity 不用 blur，或者改成 SVG 高斯滤镜一次作用一组节点 |
| 6 | **HTTP 服务器会挂** | 端口被占、系统休眠等 | 先 `netstat -ano \| findstr :8000` 再 kill |

---

## 十二、老师可能的提问 & 建议回答

| 老师可能问 | 建议回答 |
|-----------|---------|
| 为什么 projects.html 不是放 Python 项目？ | "我把技术作品放在了 about.html 的 3D 旋转画廊里（点卡片进详情）；projects.html 放的是我用 Python Pillow + PyMuPDF 批量处理的昆工校园摄影作品。两个方向都覆盖到了。" |
| 这个动画用了什么技术？ | "纯 CSS 3D transform + 原生 JS requestAnimationFrame。考虑到教室可能断网，没依赖任何外部库。透视用 perspective 做，放大曲线用幂函数让近处加速，三层分层让画面既有密度又不糊。" |
| 证书为什么不贴扫描图？ | "PPT 投影强光下扫描图会反光、看不清细节。我做成卡片形式，证书原件已单独提交给您。" |
| CET-4 分数为什么没写？ | "老师您明确要求不展示具体分数，所以我按要求只放了'大学英语四级'这行文字。" |
| Python 脚本做了什么？ | "两个：一是 PyMuPDF 从昆工 PDF 画册里提取内嵌图片（昆工给的外部资源）；二是 Pillow 批量压缩生成缩略图（236×420、q80），这样页面加载 25 张也不会太慢。两个脚本都在 scripts/ 目录，已入库。" |
| 为什么不用 CDN / 在线字体？ | "教室上课网络不稳定，所以所有资源都本地化了。好处是双击 html 也能打开，不依赖任何外部服务。" |

---

## 十三、文件树（交接范围）

```
E:\Python早鸟鉴赏\
├── .gitignore                    ← 排除 certs PDF / 文件素材 / .trae-*
├── PROJECT_HANDOFF.md            ← 本文件
│
├── hello.html                    ← 阶段 1
├── index.html                    ← 首页
├── about.html                    ← 关于我 + 3D 画廊（★）
├── projects.html                 ← 昆工摄影页（核心动画，★★）
├── contact.html                  ← 联系我（邮箱 GitHub 占位）
│
├── scripts/
│   ├── make_thumbs.py            ← Pillow 批量生成缩略图
│   └── extract_pdf_images.py     ← PyMuPDF 从 PDF 提取图片
│
├── details/
│   ├── mnist.html                ← MNIST（回 about.html）
│   ├── flask-dashboard.html      ← Flask 看板
│   ├── titanic.html              ← Titanic
│   ├── numpy-lab.html            ← NumPy 综合实验
│   ├── math-modeling.html        ← 数学建模校赛 A 题
│   └── tips-viz.html             ← Tips 可视化
│
└── assets/
    ├── style.css                 ← 共用主题（酒红 CSS 变量等）
    ├── gallery.css               ← 3D 旋转画廊
    ├── journey.css               ← 摄影页动画样式（★）
    └── images/
        ├── kungong/              ← 25 张昆工原图 + thumbs/
        ├── titanic/              ← Titanic 项目 6 张图
        ├── numpy/                ← NumPy 项目 7 张图
        ├── tips/                 ← Tips 项目 9 张图
        └── activities/           ← 活动经历 3 张图
        ⚠️ certs/ 已 gitignore    ← 证书 PDF，不入库
```

---

> **接手同事速记：**
> 第一次打开先看 `projects.html` 里的三层动画 JS（约 150 行）和 `assets/journey.css` 里的三层样式（约 60 行）。透视公式 + transform 顺序 + 去重池是核心，不要随便改这三块。git 已初始化在 commit `7dfaeae`，改坏了可以随时回滚。有任何疑问找张耀尹（理学院数据科学与大数据技术 2025 级）。
