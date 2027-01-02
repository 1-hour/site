2027-01-02 Sprint：修复八课审计脚本遗漏第九课 LangChain（现审计 9 个双语 AI/Agent 课程）；补齐 LangChain 中英挑战的 localTest 与 0–60 TimeBlock。证据：pnpm build、node scripts/audit-courses.cjs、focus-smoke 和 course-smoke（390/1440、中英）均通过。已部署 Worker version 577c7d44-2128-4f69-b3b9-cf75eb65ee77；线上中英 LangChain 页与 sitemap curl 均 HTTP 200。无外部发帖、无新增数据传输。

首页本地学习报告内勾选后，只在 sessionStorage 的 1hour:local-counts:<事件名> 累加次数，禁用清空。DNT/GPC 阻止新增；存储失败不影响学习。无 ID、课程名、步骤、时间、用户内容或网络事件。原站 GA4 和 Counterscale 页面脚本未改；原 lesson gtag 已移除，本开关不是全站分析同意管理。不能用本地计数推断线上转化或留存。

验收：切换目标 goal_selected、标记跳过 lesson_skipped、首次开始 lesson_start、继续 lesson_resume、勾选步骤 lesson_step_completed、完成 lesson_completed、成果自评 lesson_outcome_self_verified（后两者可能同次触发，不是实测）、请求 PNG card_requested、复制成功 share_copied（非发帖）。默认不计，开启后检查上述键，关闭检查清空。运行 node --experimental-strip-types framework/tests/counts.mjs；提供 playwright-core 和 Chrome 后 node scripts/report-smoke.cjs https://1hour.guide（测试会写剪贴板）。
