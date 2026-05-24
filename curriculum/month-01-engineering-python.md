# Month 1: 工程化 Python 与 AI 协作

目标：你不再只是会写零散脚本，而是能稳定运行、测试、修改和审查一个 Python 项目。

## Week 1: 命令行、项目结构、运行环境

学习内容：

- Windows PowerShell 常用命令：`cd`、`dir`、`Get-ChildItem`、`Get-Content`、环境变量。
- Python 虚拟环境：为什么要隔离依赖，`venv`/conda 的作用。
- 项目结构：为什么源码放在 `src/rcw/`，测试放在 `tests/`。
- `pyproject.toml` 的作用。

推荐资源：

- MIT Missing Semester: Course Overview + Introduction to the Shell
- Python venv 官方文档
- Python Packaging User Guide

项目任务：

- 在本项目根目录运行测试：`python -m unittest discover -s tests`。
- 运行 demo：`python -m rcw.cli run examples/demo_run.json`。
- 打开 `src/rcw/runner.py`，画出配置文件如何流向报告输出。

光学迁移：

- 检查 `examples/demo_run.json` 里的光学参数单位。
- 用手算验证 F-number 和 NA 是否正确。

验收标准：

- 你能解释 `README.md` 里的 Quick Start 每一行命令在做什么。
- 你能说明 `src/`、`tests/`、`examples/`、`outputs/` 分别放什么。

## Week 2: Git、版本管理与可回退开发

学习内容：

- `git status`、`git diff`、`git add`、`git commit`、`git log`。
- 为什么 AI 协作前必须保存干净版本。
- 如何读 diff 审查 AI 改了什么。

推荐资源：

- MIT Missing Semester: Version Control and Git
- CS 自学指南：Git、GitHub

项目任务：

- 如果尚未初始化 Git，在项目根目录运行 `git init`。
- 做一次小改动，例如改 README 的一句话，然后用 `git diff` 查看。
- 写一次规范 commit message。

光学迁移：

- 给一次光学计算任务建立版本记录：输入参数、输出结果、代码版本同时保存。

验收标准：

- 你能在 AI 改代码前后用 Git 判断它到底改了哪些文件。
- 你知道哪些文件不应该提交，例如 `outputs/rcw.sqlite`、缓存文件、密钥文件。

## Week 3: 调试、日志、异常处理

学习内容：

- traceback 怎么读。
- `print`、日志、调试器分别适合什么情况。
- 异常处理：什么时候抛出异常，什么时候捕获异常。

推荐资源：

- MIT Missing Semester: Debugging and Profiling
- Python logging 官方文档可作为查询材料

项目任务：

- 故意把 `examples/demo_run.json` 里的 `aperture_diameter_mm` 改成 `0`，观察错误。
- 改进错误提示，让用户知道是哪一个参数不合法。
- 为异常路径补测试。

光学迁移：

- 建立“单位错误检查”意识：mm、um、nm、m 混用是光学计算里最常见的软件错误之一。

验收标准：

- 你能从 traceback 判断错误在哪一层发生。
- 你能要求 AI 不只修 bug，还要补充测试覆盖异常路径。

## Week 4: 测试、AI 协作规范与月度复盘

学习内容：

- 单元测试、集成测试、手动验收测试的区别。
- 测试文件命名和测试函数命名。
- AI 生成代码的最小审查流程。

推荐资源：

- MIT Missing Semester: Code Quality
- 本项目 `docs/ai-collaboration.md`

项目任务：

- 为 `src/rcw/optics/geometry.py` 再补 2 个测试：非法负数、字段缺失。
- 创建 `docs/reflections/month-01.md`，写本月复盘。
- 整理一个“以后给 AI 的标准提示词”。

光学迁移：

- 写一段说明：为什么光学计算软件必须重视单位、边界条件和可复现配置。

验收标准：

- 测试全部通过。
- 你能用自己的话解释：AI 写代码时，测试为什么是约束而不是装饰。
