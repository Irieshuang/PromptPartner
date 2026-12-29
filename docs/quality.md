# 测试、CI 与质量边界

## 本地质量检查

需要 Python 3.10 或更高版本：

```bash
python -m pip install .
python -m unittest discover -s tests -t . -v
prompt-partner validate --skill-dir prompt-partner
prompt-partner build --skill-dir prompt-partner --output-dir dist
```

核心工具没有第三方运行时依赖。

## 测试覆盖

当前单元测试覆盖：

| 范围 | 验证内容 |
| --- | --- |
| frontmatter | 必需字段、额外字段、名称与目录一致性 |
| 引用 | 丢失的 references 文件会阻止通过 |
| 行为契约 | 关键意图边界、身份开场和启动规则存在 |
| 错误处理 | 非法输入返回失败，不生成发布包 |
| CLI | validate / build 成功与失败退出码 |
| 归档 | 文件集合、CRC、根目录、两个格式内容一致 |
| 可复现性 | 相同输入产生相同字节和 SHA-256 |

## GitHub Actions

`.github/workflows/ci.yml` 在以下事件运行：

- 推送到 `main`
- Pull Request
- 手动触发

CI 安装工具、运行全部单元测试、校验 Skill、构建归档，并上传 `prompt-partner-dist` 构建产物。

## 发布前检查

1. 全部单元测试通过。
2. Skill 校验通过。
3. 两个归档构建成功且校验一致。
4. README 中的安装 URL 已替换为真实仓库地址。
5. 示例与实际行为一致。
6. 在至少一个目标 AI 客户端完成真实安装和对话测试。
7. 发布说明不包含未经验证的模型质量声明。

## 尚未覆盖的质量维度

- 所有 AI 客户端的安装兼容性。
- 所有模型上的指令遵循稳定性。
- 长对话与上下文压缩后的状态保持。
- 大规模用户任务上的行为评测与质量提升比例。

这些维度需要独立的真实环境测试，不能由结构校验或单元测试替代。
