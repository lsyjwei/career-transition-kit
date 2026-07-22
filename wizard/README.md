# 画像向导 · 试用说明

> 现阶段（M5）无云端后台 · 纯静态 HTML · 数据不上传

---

## 隐私承诺（可转述给试用者）

**你填写的内容仅保存在本机浏览器，不会上传云端或任何后台；关闭浏览器后，向导步骤间的预览缓存将清除。** 下载的 `profile.json` 与 PDF 只在你自己选择的本地路径。

---

## 方式一：打包文件夹发给对方（推荐）

1. 将 `wizard/` 目录打成 zip（至少包含）：
   - `profile-wizard.html`
   - `profile-preview.html`
   - `assets/images/wizard-bg-atmosphere.webp`
2. 发给试用者，解压到任意目录
3. 试用者 **双击** `profile-wizard.html` 用浏览器打开（Chrome / Edge / Firefox 均可）
4. 完成五步 → **下载 profile.json** 或 **在线预览** → **保存为 PDF**

无需安装 Python、无需账号。

---

## 方式二：本地起一个临时网页（避免部分浏览器 file:// 限制）

若对方双击打开后预览/跳转异常，在 `wizard/` 目录执行：

```bash
# Python 3
python -m http.server 8765
```

浏览器访问：`http://localhost:8765/profile-wizard.html`

同一 WiFi 下他人试用（可选）：

```bash
python -m http.server 8765 --bind 0.0.0.0
```

对方访问：`http://你的电脑IP:8765/profile-wizard.html`  
**注意**：这只是把静态页通过局域网共享，**仍然没有后台存数据**；关掉命令行服务即停止。

---

## 方式三：从试验田仓库路径直接打开

若对方已有 `08-coding试验田` 仓库：

```
projects/career-transition-guide/wizard/profile-wizard.html
```

用浏览器打开即可。

---

## 向导操作提示（试用反馈已改）

- 界面为 Daylight Studio 明亮产品风（珊瑚橙强调 + 氛围底图）；步骤⑤只显示友好校验文案，不展示原始 JSON
- 顶部「步骤 1–5」可点击跳转（不必连点下一步）；跳到第 5 步会刷新校验提示
- 步骤②经历翻译、步骤③证据：用「添加一条 / 添加证据」增行，行内「删除」减行（至少保留 1 空行/空槽）

---

## 试用者需要准备什么

| 项 | 说明 |
|----|------|
| 浏览器 | 现代 Chromium / Firefox / Safari |
| 时间 | 约 15 分钟 |
| 素材 | 大致想清楚：目标岗位、原行业、自定证据项（作品集/项目/证书等）、城市与薪资底线 |
| 不需要 | Cursor、账号、联网（除方式二局域网外可完全离线） |

---

## 试用后你可以收集什么反馈

- 五步是否过长 / 哪步最难填
- 「画像结论」是否准确、有无帮助
- PDF 排版是否满意
- 是否愿意用导出的 `profile.json` 进入下一步（M6 评估）

**请勿要求对方把含真实信息的 profile.json 发回给你**——若需调试 schema，请让对方用虚构数据或自行脱敏后再分享。

---

## 本地工作台（M7c）

双击或经本地服务打开 [`workbench.html`](workbench.html)：

- 加载 `docs/examples/sample-workbench-jobs.json` 或「内嵌 Demo」
- 亦可加载你自己的 `workspace/jobs-seed.json`（仅本机；勿提交真实库）
- 支持筛选与 `applyStatus` 追踪（localStorage）

获客导入见 [`../docs/intake-guide.md`](../docs/intake-guide.md)。

---

## 关联

- 字段说明：[`../docs/profile-guide.md`](../docs/profile-guide.md)
- 隐私分层：[`../docs/data-layers.md`](../docs/data-layers.md)
