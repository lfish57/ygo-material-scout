# 游戏王弱智吧选材 · YGO Material Scout

一个用于 Codex 的中文选材 Skill。按贴吧、B 站、抖音的讨论现场寻找游戏王素材，回查原话、上下文和直接回复，整理成供人工审查的候选。不会自动发帖。

## 安装

将 [skills/ygo-material-scout](skills/ygo-material-scout) 整个目录复制到 Codex 用户技能目录（默认是 `~/.codex/skills/`）。安装后应能找到 `~/.codex/skills/ygo-material-scout/SKILL.md`。如果已有旧版，先对比本地修改。

## 使用

在能访问目标网页的 Codex 会话中输入：

> 用 $ygo-material-scout 找 10 条游戏王讨论素材。附原文截图、链接和直接回复，把疑似反串与待核实的内容分开，做成 HTML 审查页。

采集依赖当前会话的联网、浏览和截图能力。遇到登录限制或缺少原文时标注缺证。历史示例仅用于说明选材思路，不代表对发言人的评价。

## 文件与离线检查

- [选材流程](skills/ygo-material-scout/SKILL.md)
- [实帖标尺与反例](skills/ygo-material-scout/references/examples.md)
- [搜索方法与 JSON 输入字段](skills/ygo-material-scout/references/search.md)

用 Python 3 在仓库根目录运行以下命令，检查已核读批次的必填字段、截图文件与同源重复：

```sh
python -X utf8 skills/ygo-material-scout/scripts/triage.py batch.json
```

脚本只做离线分流，不抓取网页，也不替代图文核对和人工判断。仓库不含登录信息、原图和本地审查记录。

## 开源许可

本项目的原创代码与文档采用 [MIT 许可证](LICENSE)。外部链接指向的第三方内容不在此授权范围内。
