# 1hour.guide 增长路线图 · 2026-12-31
目标：让用户一小时内交付真实成果。北极星：每周完成成果验证的独立学习者（自报和自动验证分开；无可靠去重时只报次数）。

## 产品主线（优先于下方增长实验）
1. Agent Native：Claude Code、Codex CLI 先行。复用课程生成元数据与机器可读指南，提供通用 1hour 教学 SKILL.md 和中英 Learn with AI 可复制提示词。教练不代做，操作先授权，不收密钥。
2. 可验证学习：逐步检查点 → 独立挑战 → 本地验证 → 进度报告，区分自报与实测。
3. 技能图谱：标注先修关系，组织学习路径，根据已验证进度推荐下一课，仅展示真实统计。
4. 社区：GitHub 贡献、个人主页、作品展示、投票和排行榜。

## 第 1 周 P0 — 建立基线
- [ ] 静态 SEO 巡检 → 线上复核 → 修复 canonical、标题、描述、H1、语言互链、站点地图问题。运行 `python3 scripts/audit-seo.py`。
- [ ] GSC 近 28 天对比前期，按语言、查询、页面找高曝光低点击机会；小批测试标题，保留对照。
- [ ] 学习漏斗：浏览、主动开始、步骤、完成、成果验证、下一课。测试刷新不重复计数；采集 2–4 周再定目标。
- [ ] 移动端性能、教程实测日期、版本、成本、样例与失效链接抽查。

## 第 2 周 P0 — 首次学习
- [x] 双语首页按真实路径成果选目标、首屏复用搜索。
- [ ] 成果预览；对比开始率。
- [x] 教程专注模式：60 分钟暂停/继续、退出、到时不限读，沿用学习进度（按课程本地保存截止时间或暂停余量，刷新恢复，退出清除）。
- [ ] 卡点帮助；看首步及完成率。

2026-12-31 本地验证：静态构建通过，路线图中英分别 3/2 条路径，均进入 sitemap；移动、桌面 Playwright 各 49 项通过。未部署。
- [x] 双语成果自验卡片：完成步骤后展示，仅用户点击下载 PNG，不自动发送。
- [x] 完成教程时一次性满屏碎纸片庆祝：CSS 轻量实现，支持关闭、减少动效，并避免刷新重复触发。
- [ ] 下一课、One Hour Weekly 自愿订阅；跟踪分享与订阅。

## 第 3 周 P1 — 内容复利
- [ ] AI Coding、Agents、独立开发优先，试做 3 个主题页、3 条路径、10 篇实测教程、5 个示例；补速查表、FAQ、引用和内链。后续扩至自动化和开发基础。
- [x] 课程列表本地学习面板：复用阅读及验收记录，逐课显示完成步骤并支持返回课程。
- [ ] 人格测试推荐首课；看测试转开课及 7 日回访。

## 第 4 周 P1 — 分发与复盘
- [ ] 七天挑战、首期周报、GitHub 示例索引、自动生成分发草稿，人工审核后发布。
- [ ] 按语言和来源复盘漏斗，优先修复最大流失点。

## P2 — 商业验证
- [ ] 免费教程保留；小范围验证模板、相关自有产品及披露式联盟推荐。暂缓账号、社区、在线 IDE 和付费墙。

### 第一轮执行记录
- [x] 本地 82 个教程页基础标签、英中 alternate、x-default、JSON-LD 语法、sitemap 覆盖检查通过，110 个 sitemap URL 均有本地目标。线上 sitemap 112 条，多出英中 roadmap。发布前须重新构建并核对，不能直接发布旧 out。
- [x] 补 lesson_completed 和本地里程碑去重；模块模拟通过，浏览器回归待完成。
- [ ] GSC 域名资源返回 HTTP 403，待授予读取权限。

## One Hour Weekly 接入建议
当前 Wrangler 仅配置静态资源，未找到订阅后端。暂不展示邮箱表单、不收集邮箱。后续先确认服务商及隐私条款，再通过服务端接口限流、双重确认订阅、提供一键退订和删除；密钥仅服务端保存，分析事件不含邮箱。

第三阶段本地验证：Next.js 静态构建通过；Playwright 桌面 1440×900、移动 390×844 各 51/51 通过，覆盖中英计时恢复、退出、成果卡下载与面板链接。未部署。

## UI 第一阶段 · Editorial Learning OS

- 本地新增 framework/docs/design-system.md 和双语 /[locale]/design-lab/，复用路径与教程卡片，覆盖桌面与移动端；未发布。
- 下一步：评审双语、暗色与键盘焦点，再将样式逐步迁移至首页和课堂。

## 2026-12-31 上线后下一阶段
- [ ] 等待 GSC 授权：`zoe-seo-bot@zoe-seo-ops.iam.gserviceaccount.com`（受限用户），拉取近 28 天 query/page 数据；本轮仅记录缺口，未冒充线上数据（见 `docs/cold-start-2027-01.md`）。
- [ ] 验证线上学习漏斗：首页进入、教程开始、首步、全课完成、成果自验、下一课；观察 7–14 天基线。
- [ ] 复核线上完成庆祝：全步骤 + 自验后触发满屏碎纸片；刷新不重复；移动端不遮挡；减少动效生效。
- [ ] 依据数据优化首页 CTA 和教程首屏，不再凭感觉大改 UI。
- [ ] 建设 AI Coding / AI Agents / Indie Hacking 三个内容集群（主题页、路线、FAQ、速查表、实战教程）。
- [ ] 选择并接入 Newsletter 后端，再上线真实订阅表单；未接通前不收集邮箱。
- [ ] Ego-lite 浏览器：当前环境未发现；待 Zoe 启动或提供准确浏览器 ID 后继续 GSC 操作。

### 已部署版本
- 1hour.guide Worker version: `9ed3c41d-c2d4-4279-9f89-da41eada9646`
- 已部署：Editorial Learning OS 视觉升级、Design Lab、搜索/专注模式/持久化进度/成果卡片、完成碎纸片效果。

### Phase 2 — 本地学习报告（已实现）
- [x] 中英文首页按当前 challenge 版本汇总自评，支持继续学习、复制文本，不上传、不作为实测。
- [x] Chrome 回归：安装 playwright-core 后运行 `node scripts/report.cjs https://1hour.guide`（或静态预览地址）。

### Phase 2 — 独立本地测试
- [x] Codex CLI 计时器与 Claude Code 天气项目 .env Git 排除检查（不覆盖实时天气或历史），双语可审阅源码、Agent JSON、自评隔离。构建后运行 `node scripts/check-local.cjs` 和浏览器报告回归。

### Phase 3 · 第一批
- [x] Git 中英文隔离练习、独立合并挑战和 Agent JSON。`node scripts/check-local.cjs` 验证未合并、正确合并、工作区改错。
- [x] 复用 roadmap 成果路径，增加 Git → Codex，按课程显示下一小时建议；构建检查两种语言的路径引用与跨路径环。无必修课程边。
- [ ] 根据可验证进度个性化推荐；当前为静态建议，不将自评视作通过。

### 2027-01-01 · AI CLI / Agent Skills 扩展
- [x] 新增双语 `opencode-basics`：官方文档链接、审批边界、可复现 bug、独立 `node --test` 验收、正反例与下一课。
- [x] 新增双语 `agent-skills-basics`：Agent Skills 规范、SKILL.md frontmatter、正反例、本地验证器、可审阅 Agent JSON 与副作用审批。
- [ ] 构建后运行 `node scripts/check-local.cjs`、Playwright 桌面/移动回归并部署；本轮尚未验证线上。
- 下一小时推荐：先完成 OpenCode（AI Coding），再完成 Agent Skills（AI Agents）；两课互链，均不把自评当作实测。

### 本地工具路径 · 2027-01-01 补充验收
- [x] OpenCode → Agent Skills → MCP Server 双语路径；六课正反例通过。Skills 仅验证模板，不代表授权审查。MCP 通过 SDK stdio 实测发现、调用、拒绝非法输入和错误实现。
- [x] `pnpm build` 后，`deps=$(mktemp -d); npm install --prefix "$deps" @modelcontextprotocol/sdk@1.26.0 zod@3 playwright-core; export NODE_PATH="$deps/node_modules"`，执行 `node scripts/check-local.cjs` 和 `node scripts/course-smoke.cjs http://127.0.0.1:8137`（先在此端口提供 out/，本机安装 Chrome）。390/1440 双语挑战与 JSON 一致。
- [x] MCP → AI Agent Development → Cloudflare Workers 双语实战：固定策略、真实 stdio、两轮退出、复用策略的本地 HTTP 接口；八课正反例回归。
## 2027 年 1 月压缩 Sprint
- 1 日：首页目标选择、回访继续学习、交互技能图谱、本地按路径推荐及已会跳过。
- 2 日：回归已有 Focus Mode，逐课审计八课的操作、挑战、验收与双语一致性。
- 3 日：隐私友好埋点、SEO 巡检与本地成果卡。
- 4 日：准备测试招募材料和复盘模板，不对外发布。
- 5 日：初步复盘；真实观察持续至 14 日，无样本不推断留存。

## 八课质量复核
静态检查见 scripts/audit-courses.cjs（前置仅关键词、链接仅 Markdown 路径/协议、验证器仅语法）。待逐课人工执行：空环境核对版本和依赖 → 逐条运行命令并打开外链 → 独立完成挑战 → 保存失败及成功证据、实际耗时和双语差异。无真人学习结论。

阶段三：本地自评 PNG、分享文案与可关闭的标签页漏斗计数已实现。尚无线上漏斗样本；真实任务成功率、留存与搜索收录需独立验证。

- 2027-01-01：LangChain 双语课加入本地提示词链，ALTI 分享加来源参数；文章助手改为离线摘录与关键词引用（不含网页抓取、模型或对话记忆），双语挑战与 Agent JSON 已构建，Python 3.12.9 / langchain-core 1.9.8 断言通过；待复测搜索点击率。
