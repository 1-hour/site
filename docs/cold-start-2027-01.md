# 冷启动阶段材料（本地草稿，2027-01-01）

本目录只用于内部准备；不发布、不邀请、不上传私有数据。

## 流量基线核查

核查范围：`1hour.guide` 最近 7 天与 28 天（截至 2027-01-01）。

| 来源 | 结果 | 缺口 |
|---|---|---|
| GA4（`G-G6W0CYL4LD`） | 未在本轮读取 | 需要已授权 GA4 Analytics Data API/浏览器登录；本地配置只有 measurement ID，不含报告结果 |
| GSC | 未在本轮读取 | ROADMAP 记录的受限 service account 尚未授予/验证；不得猜测或填写数值 |
| Counterscale | 配置可见：`siteId=1hour-guide`，dashboard URL 为 `https://counterscale.wuma.workers.dev` | 仅凭配置不能冒充 dashboard 数据；需管理员授权后读取并保存导出的聚合数值 |

因此本文件**没有真实流量数字**，不把本地 sessionStorage 计数、构建结果或搜索结果当线上流量。

建议有权限后仅读取：sessions/users/pageviews、按 locale/source 的聚合、GSC clicks/impressions/CTR/position（7d 与 28d 对照），不导出用户标识、查询原始 URL 参数或私密凭据。

## 5–10 分钟测试脚本

1. 打开 `https://1hour.guide/zh/` 或 `/en/`，确认目标卡、继续学习与本地学习报告可见（1 分钟）。
2. 在“本地学习报告”展开前确认计数开关关闭；打开 DevTools `sessionStorage`，应无 `1hour:local-counts*`（1 分钟）。
3. 勾选计数开关，选择目标、打开一课、勾选一个挑战步骤、下载自评卡、复制分享文案；确认只出现对应事件键（2 分钟）。
4. 关闭开关，确认 `1hour:local-counts` 及事件键全部清除；刷新后学习进度仍可读（1 分钟）。
5. 在 DevTools Application 设置 `navigator` 无法直接改写时，用 Playwright/自动化环境分别覆盖 `doNotTrack=1`、`globalPrivacyControl=true`；确认操作仍可学习但不增加计数（2 分钟）。
6. 记录反馈，不发布截图或含个人信息的日志（1 分钟）。

自动检查：`node --experimental-strip-types framework/tests/counts.mjs`；有 Chrome 时再运行 `node scripts/report-smoke.cjs https://1hour.guide`。

## 反馈模板 / Feedback template

- 日期与时区 / Date & timezone:
- 语言、设备、浏览器 / Locale, device, browser:
- 选择的目标与课程 / Goal and lesson:
- 实际耗时（约）/ Approx. time:
- 哪一步卡住 / Where blocked:
- 可复现步骤 / Reproduction steps:
- 看到的证据（请脱敏）/ Evidence (redacted):
- 结果：自评 / 实测 / 未完成 / Result: self-assessed / tested / incomplete:
- 是否同意把这份**脱敏反馈**用于改进：是/否 / Consent to use this redacted feedback: yes/no:
- 不要填写：邮箱、账号、token、完整日志、用户内容 / Do not include email, account, token, full logs, or user content.

## 双语招募草稿（仅本地，不发送）

### X
中文：正在内测一个「一小时完成一个真实小成果」的开源学习站。愿意花 5–10 分钟走一课并反馈卡点吗？不收邮箱、不要求密钥；学习记录默认只在本地。反馈请注明“自评”还是“实测”。（草稿，待人工审核）

English: We are privately testing an open-source learning site designed to help you ship one small, real outcome in an hour. Would you spend 5–10 minutes trying one lesson and report friction? No email or secrets required; learning records stay local by default. Please distinguish self-assessed vs tested results. (Draft for review only.)

### V2EX
中文标题：寻找 5–10 分钟体验者：开源一小时实战学习站（内测草稿）
正文：想验证课程是否能让人独立完成一个小成果，而不是收集注册或营销数据。请任选中英一课，按反馈模板记录卡点。默认不上传学习记录；请勿提交账号、密钥或私人内容。本文为本地草稿，未发布。

English title: Seeking 5–10 minute testers for an open-source one-hour project-learning site (draft)
Body: We are checking whether a learner can independently produce a small outcome, not collecting sign-ups or marketing data. Try one lesson and use the feedback template. Learning records stay local by default; do not submit accounts, secrets, or private content. Local draft, not posted.

### Reddit / Show HN
中文：同上，强调“先征求同意再发布”，不承诺留存、转化或成功率。
English: Same core message; ask for approval before posting and make no claims about retention, conversion, or success rate.
