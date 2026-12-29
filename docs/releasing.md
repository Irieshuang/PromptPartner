# 发布维护指南

## 1. 发布前检查

```bash
python -m unittest discover -s tests -t . -v
PYTHONPATH=src python -m prompt_partner validate --skill-dir prompt-partner
PYTHONPATH=src python -m prompt_partner build --skill-dir prompt-partner --output-dir dist
```

确认：

- 所有测试通过。
- README、安装文档和示例均使用真实仓库地址 `https://github.com/Irieshuang/PromptPartner`。
- `pyproject.toml`、`src/prompt_partner/__init__.py` 与 `CHANGELOG.md` 版本一致。
- `.skill` 与 `.zip` 的内容及 SHA-256 一致。
- 至少在目标 AI 客户端完成一次真实安装测试；未测试的平台不得标为已验证。

## 2. 初始化与提交

```bash
git init -b main
git add .
git diff --cached --check
git status
git commit -m "Initial release"
```

提交前检查暂存区不包含截图、用户附件、缓存、测试临时目录、凭据或私人文件。

## 3. 推送 GitHub

目标空仓库为 `https://github.com/Irieshuang/PromptPartner`，不要重复初始化 README、LICENSE 或 `.gitignore`。然后运行：

```bash
git remote add origin https://github.com/Irieshuang/PromptPartner.git
git push -u origin main
```

## 4. 创建 Release

推荐 tag：`v0.1.0`，目标分支：`main`。

上传：

- `dist/prompt-partner.skill`
- `dist/prompt-partner.zip`
- `dist/SHA256SUMS`

Release notes 应包含核心能力、验证结果、安装方式、兼容限制和校验值。不要声称未实际完成的模型评测或客户端兼容性。

## 5. 发布后验证

1. 检查仓库首页图片、徽章和本地链接。
2. 下载 Release 附件并核对 SHA-256。
3. 从新会话运行 README 中的安装指令。
4. 验证启动、渐进提问、建议隔离、身份开场和部分采纳迭代。
5. 在文档中如实记录已验证客户端与模型。
