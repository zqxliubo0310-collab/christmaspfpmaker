# christmaspfpmaker.com — 现状与上线说明

## 现在是什么

9 个内容页 + 46 张示例图（PNG）+ 6 个透明 PNG 素材的静态站。纯前端、无后端、无 API 成本。
**全部页面图片都是栅格 PNG，站里没有任何 `.svg` 图片文件。** 桌面优先，手机端暂不做（见文末）。

| 路径 | 内容 |
|---|---|
| `/` | 生成器（单张 + 合拍双图）、3 步说明、24 选 4 风格入口、平台尺寸表、6 条 FAQ |
| `/christmas-pfp/` | 24 个样例（cute / cats / anime / discord / aesthetic / funny 各 4），每种 3 条编辑器内操作建议 + 深链 |
| `/matching-christmas-pfp/` | 6 组合拍（情侣 / 闺蜜 / 女生 / 男生 / 宠物 / 二次元）、4 步教程、FAQ |
| `/santa-hat-png/` | 6 个透明 PNG 素材（800×800 RGBA）、使用场景、Canva 5 步、授权说明 |
| `/christmas-pfp-for-discord/` | 128px 渲染、圆形裁切、服务器图标、全服统一 |
| `/christmas-pfp-with-name/` | 名字横幅、24 字符限制、6 个名字模板 |
| `/ai-christmas-photo-generator/` | 贴纸 vs AI 重绘、3 条路径、3 条可复制 prompt、对比表；本站不做生成 |
| `/faq/`、`/privacy/` | 12 条问答；照片不出本机、无 cookie、Google Fonts 说明 |

## 图片格式：为什么全站 PNG

- 页面里所有内容图（示例、素材预览）都是 `<img src="...png">`，没有 SVG。
- 示例图：640×640 PNG，256 色调色板优化，单张约 17 KB，40 张共 681 KB。
- 素材下载：800×800 RGBA 透明 PNG，共 6 个，143 KB。
- 分享图 `assets/img/og.png`：1200×630 PNG。
- favicon 也是 PNG（`assets/favicon.png`）。
- **唯一还在用 SVG 的地方是编辑器内部的合成层**（帽子/边框/头像 = 内联 `<svg><use>`），它不是一张图片文件，而是实时渲染的画布；导出给用户的仍是 PNG。去掉它编辑器就不存在了。

图片的生成管线（产物已提交，日常不需要跑）：

```
_build/make_examples.py   →  _build/examples-src/*.svg   （只在本机，不部署）
_build/render_pngs.py     →  assets/examples/*.png + assets/png/*.png   （需要本机 Chrome）
_build/optimize_pngs.py   →  压缩 PNG（调色板量化，681 KB）
```

## 内容深度（对比参考站 christmaspfp.org）

他们 6 页 / 30 个样例 / 14 对合拍；我们 9 页 / 24 个样例 / 6 对合拍，但多出：素材下载页（6 个 PNG）、名字横幅页、AI 导流页、12 条 FAQ、隐私说明。全站约 9,700 词。

转化机制照对手做了：每个样例都是深链 `/?style=cute#maker`，打开时帽子、边框、文字已选好。

## 技术结构

```
_build/              生成器（Python，无依赖）
  components.py      外壳、导航、生成器组件、FAQ/表格/样例网格
  content_*.py       9 个页面的文案（改字改这里）
  symbols.svg        编辑器用的内联矢量素材（构建时内嵌进页面）
  examples.py        示例图合成引擎
  make_examples.py   生成 _build/examples-src/
  render_pngs.py     SVG → PNG（本机 Chrome）
  optimize_pngs.py   PNG 压缩
assets/
  style.css          全站样式
  maker.js           编辑器：单图 / 合拍 / 预设深链 / 导出
  examples/          40 张 640×640 示例 PNG
  png/               6 张 800×800 透明 PNG
  img/og.png         分享图
  favicon.png
```

改文案 → `python _build/build.py`（检查内链、图片、锚点、title/desc 长度，并自动把页面里的 `<img>` 写进 image sitemap）。

## 上线

```powershell
cd christmaspfpmaker
npx vercel --prod
```

- `_build/`、`_dev/`、`shots/`、`*.md`、`*.py` 在 `.vercelignore` 里，不会上传；部署目录里没有任何 SVG 文件。
- 域名绑好后，把 `_build/components.py` 顶部 `DOMAIN` 改成 `https://christmaspfpmaker.com`，重新 build 一次（canonical / OG / sitemap 会一起变）。
- 现在 `DOMAIN` 暂写 `https://christmaspfpmaker.vercel.app`；先部署看效果的话，记得之后改回正式域名。

## 上线后 48 小时

1. Search Console 提交 sitemap（image sitemap 已自动生成 69 条图片记录）。
2. 目录站提交：TAAFT、Futurepedia、IndieTools、AI Tool Hunt（对手就是这么起来的）。
3. Pinterest 铺示例图，每条链到对应 `?style=`；TikTok 发 15 秒换头像视频。
4. Reddit r/InternetIsBeautiful、r/SideProject。

## 已知取舍

- **手机端暂时不做**：CSS 里保留了窄屏断点，避免直接撑破，但没做专门适配和验证；页面按桌面宽度（1440）设计。
- 示例图是插画不是真人照片（版权干净，代入感弱）。
- 素材是扁平矢量渲染的 PNG，不是照片级圣诞帽。
- 名字横幅在圆形裁切下会切掉两端，页面里已写明并建议短名字。
