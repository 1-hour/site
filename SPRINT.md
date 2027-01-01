## 2027 年 1 月压缩 Sprint
- 1 日：首页目标选择、回访继续学习、交互技能图谱、本地按路径推荐及已会跳过。
- 2 日：回归已有 Focus Mode，逐课审计八课的操作、挑战、验收与双语一致性。
- 3 日：隐私友好埋点、SEO 巡检与本地成果卡。
- 4 日：准备测试招募材料和复盘模板，不对外发布。
- 5 日：初步复盘；真实观察持续至 14 日，无样本不推断留存。

交接：framework 首页 GoalMap 使用已发布路径顺序，目标和可撤销跳过按设备保存；沿用 ContinueLearning 最近课程和步骤记录。跳过不写完成记录，自评不计实测。后续检查课程内推荐与首页规则一致性，分别统计自评、实测及跳过。

1 月 2 日：根 pnpm build 后运行 node scripts/audit-courses.cjs；用 playwright-core + Chrome 运行 node scripts/{focus-smoke,course-smoke}.cjs（分别传站点 URL）。八课双语静态审计、390/1440 挑战展示与 Git 专注暂停/刷新/恢复/退出通过。修复 Skills 时间缺口与环境说明、Agent/Workers 长标题。

1 月 3 日（提前）：首页 #report 双语自评卡及本地计数。补齐 ALTI sitemap；构建后 118 项 canonical 自指、含 x-default、无 noindex；design-lab 继续 noindex。详见 EVENTS.md。

1 月 1 日冷启动材料：`docs/cold-start-2027-01.md`（流量基线核查缺口、5–10 分钟测试脚本、反馈模板、X/V2EX/Reddit/Show HN 双语草稿，均仅本地）；`docs/skills-1hour-quickstart.md`（Skill 入口与可复现上手）。未发帖、未邀请、未导出私有数据。

- 2027-01-01：LangChain 双语课加入本地提示词链，ALTI 分享加来源参数；文章助手改为离线摘录与关键词引用（不含网页抓取、模型或对话记忆），双语挑战与 Agent JSON 已构建，Python 3.12.9 / langchain-core 1.9.8 断言通过；待复测搜索点击率。
