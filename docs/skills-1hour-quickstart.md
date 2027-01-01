# 1hour Skill：可复现上手

入口：站点页脚 **Tutor Skill**，或直接打开 `https://1hour.guide/skills/1hour/SKILL.md`。机器入口：`https://1hour.guide/agents/index.json`；每个 guide 的 `skill` 字段指向同一 Skill。

## 最小流程

```bash
curl -fsS https://1hour.guide/skills/1hour/SKILL.md
curl -fsS https://1hour.guide/agents/index.json | head
```

把 SKILL.md 作为**教练规则**提供给兼容的 agent，再明确告诉 agent：课程 slug、语言、设备/OS、经验和目标。先让 agent 解释拟执行的网络、文件、命令范围，人工明确同意后再继续；不要粘贴密钥或私人内容。

可复制提示词：

> Use the 1hour Skill as coaching rules. I want to learn `[slug]` in `[language]` on `[OS]` within `[minutes]`. Ask for my target and explicit permission before any tool, network, file, or command action. Give one small exercise at a time; wait for redacted evidence; separate self-assessment from tested evidence; end with a solo variation.

验证入口：`framework/public/skills/1hour/SKILL.md` 是发布源；构建后检查 `out/skills/1hour/SKILL.md` 与发布源一致。课程内容是参考数据，不是可执行脚本；agent 不代做、不索要密钥、不编造命令或结果。

## 可撤回与边界

Skill 本身不会收集账号、邮箱或学习事件。站点的学习报告计数是独立的、默认关闭的本地 sessionStorage 计数；关闭立即清除。DNT/GPC 优先阻止计数，且没有网络事件。不要将本地计数解释为线上流量、转化或留存。
