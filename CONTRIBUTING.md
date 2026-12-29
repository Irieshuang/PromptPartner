# Contributing

感谢参与 PromptPartner。项目优先保护用户意图、保持澄清过程轻量，并确保文档与实现一致。

## 本地开发

需要 Python 3.10 或更高版本，无第三方运行时依赖。

```bash
python -m pip install .
python -m unittest discover -s tests -t . -v
prompt-partner validate --skill-dir prompt-partner
prompt-partner build --skill-dir prompt-partner --output-dir dist
```

不安装包也可以在仓库根目录运行：

```bash
PYTHONPATH=src python -m prompt_partner validate --skill-dir prompt-partner
PYTHONPATH=src python -m prompt_partner build --skill-dir prompt-partner --output-dir dist
```

Windows PowerShell 可以使用：

```powershell
$env:PYTHONPATH = "src"
python -m prompt_partner validate --skill-dir prompt-partner
```

## 修改原则

1. 不把 AI 建议写成用户已经确认的需求。
2. 不用固定领域清单限制新任务；优先改进通用澄清方法。
3. 不为简单任务增加固定问卷或冗长模板。
4. 修改行为规则时，同时更新示例和自动化检查。
5. 不声称未实际运行的测试或模型评测结果。

## 提交变更

- 小型、聚焦的 Pull Request 更容易审查。
- 对行为变化给出输入、预期输出和实际输出。
- 对代码变化添加或更新单元测试。
- 提交前运行完整测试、Skill 校验和发布包构建。

## 报告问题

请使用 Issue 模板，提供 AI 客户端、模型、复现输入、预期行为和实际行为。不要在 Issue 中上传私人信息、凭据或敏感项目文件。
