# 安装与故障排查

## 1. 从 GitHub 安装并启动

在支持该能力的 AI 应用中发送：

```text
Install PromptPartner (prompt-partner) from https://github.com/Irieshuang/PromptPartner and start helping me refine a prompt.
```

发布后应把 `Irieshuang` 替换为仓库所有者。真实源文件位于仓库的 `prompt-partner/` 子目录。

启动后，如果没有提供具体想法，Skill 应询问你想做什么，而不是直接输出长篇使用手册。

## 2. 手动复制源目录

保留以下结构：

```text
prompt-partner/
├── SKILL.md
└── references/
    ├── clarification-guides.md
    └── examples.md
```

支持通用项目级 Skill 的工具通常可以复制到 `.agents/skills/prompt-partner/`。如果客户端使用专属或受管目录，请按客户端官方说明操作。

复制后新建会话或刷新技能索引，显式调用：

```text
使用 prompt-partner：我想做……
```

## 3. ZIP 文件模式

`dist/prompt-partner.zip` 与 `dist/prompt-partner.skill` 内容相同，仅扩展名不同。ZIP 用于通用的文件传输与解压。

上传文件后可以发送：

```text
请读取我上传的实际文件，不要根据文件名或目录树创建替代内容。

如果你支持 Skills，请按当前环境的真实方式安装，并告诉我安装位置。
如果你不支持持久安装，请明确说明，并在本次对话读取和遵循 SKILL.md 及必要参考文件。
```

## 4. 验证安装

不要只接受“已安装”的文字声明。检查：

1. 是否给出真实安装位置或可读取的文件清单。
2. `SKILL.md` 的 `name` 是否为 `prompt-partner`。
3. 两个 `references` 文件是否存在。
4. 输入“我想做一个游戏网站”时，是否先澄清网站形态，而不是直接虚构完整需求。
5. 最终正式提示词是否包含任务匹配的身份开场，且可选建议未混入。

## 5. 常见问题

### AI 说只有目录树，没有文件

你发送的可能只是文本结构。需要上传真实 ZIP、源文件或提供包含实际文件的公开仓库 URL。

### AI 说安装成功，但无法说明文件内容

它可能创建了替代文件或只模拟安装。要求它逐字读取 frontmatter 和核心规则，无法读取时不应视为验证成功。

### 新会话没有触发

先显式写出 `使用 prompt-partner`。如果仍无法识别，检查技能目录、重新加载会话或刷新客户端技能索引。

### 普通聊天模型是否一定能安装？

不一定。只能读取文件并在当前对话遵循规则时，属于临时文件模式，不是持久安装。
