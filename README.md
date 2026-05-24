# Research Computing Workbench

这是一个面向光学工程研究生的计算机能力训练项目。目标不是只学会使用 AI 写代码，而是通过一个真实项目逐步补齐计算机工程能力，并把这些能力迁移到光学设计、科研计算、Zemax 自动化和后续计算光学方向。

## 你应该先看什么

如果你是从 Codex 新项目对话进入，请按这个顺序阅读：

1. [CODEX_HANDOFF.md](CODEX_HANDOFF.md)：当前项目背景和上下文交接。
2. [curriculum/README.md](curriculum/README.md)：24 周详细学习路线入口。
3. [curriculum/resources.md](curriculum/resources.md)：推荐学习资源和具体使用方式。
4. [docs/project-spec.md](docs/project-spec.md)：Research Computing Workbench 项目规格。
5. [docs/ai-collaboration.md](docs/ai-collaboration.md)：如何让 AI 先规划、再实现、再测试、再审查。

## 当前项目能做什么

`rcw` 是一个最小可用的科研计算工作台雏形：

- 用 JSON/YAML 配置描述一次科研或光学计算任务。
- 用命令行运行任务并生成结构化结果。
- 用 SQLite 记录运行历史、参数和输出文件。
- 内置基础光学计算，例如 F-number、NA、视场像高、Airy 半径、RMS spot radius。
- 预留 Zemax ZOS-API、FastAPI 和 AI 协作扩展位置。

## Quick Start

```powershell
cd "C:\Users\Opticdesign_JX\Desktop\Research Computing Workbench"
$env:PYTHONPATH="src"
python -m rcw.cli run examples/demo_run.json
python -m unittest discover -s tests
```

运行后会生成：

- `outputs/demo/report.md`
- `outputs/demo/summary.json`
- `outputs/rcw.sqlite`

## Project Layout

```text
Research Computing Workbench/
  curriculum/            24 周详细学习路线、资源链接、每周任务
  docs/                  项目规范、AI 协作、光学应用路线、复盘模板
  examples/              示例配置
  src/rcw/               Python 包源码
  tests/                 unittest 测试
  outputs/               本地运行输出，默认不纳入版本管理
```

## 学习原则

这不是单纯的课程资料夹，而是一个边学边做的工程项目。每周都应该有一个小交付：一段可运行代码、一个测试、一个报告、一个自动化脚本，或者一次技术复盘。

每次使用 AI 改代码前，先要求它输出：需求理解、实现计划、风险点和测试计划。每次改完后，必须运行测试并人工审查核心逻辑。
