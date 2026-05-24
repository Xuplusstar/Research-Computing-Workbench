# Month 4: 数据库、API 与软件架构

目标：把科研脚本升级为可维护系统，理解数据模型、接口和模块边界。

## Week 13: SQL 与 SQLite

学习内容：

- 表、行、列、主键、外键。
- SELECT、INSERT、UPDATE、DELETE。
- SQLite 为什么适合本地科研工具。

推荐资源：

- roadmap.sh SQL
- freeCodeCamp Relational Database 基础内容

项目任务：

- 阅读 `src/rcw/storage.py` 的 SQLite 表设计。
- 新增一个命令：列出最近运行记录。
- 为数据库读写补测试。

光学迁移：

- 设计光学任务表：设计文件、变量、评价指标、图表路径、运行状态。

验收标准：

- 你能解释为什么结果不能只散落在文件夹里。
- 你能写出最基本的 SQL 查询。

## Week 14: 数据模型与科研可复现性

学习内容：

- 数据模型不是数据库语法，而是对真实对象关系的抽象。
- 一次实验/仿真至少需要保存：输入、代码版本、环境、输出、日志。
- 可复现性比“临时跑出结果”重要。

推荐资源：

- System Design Primer: Database 相关章节
- 本项目 `docs/project-spec.md`

项目任务：

- 扩展 artifacts：区分 summary、report、plot、raw_data、config_snapshot。
- 每次运行保存一份配置快照。
- 写一个查询函数，按任务名筛选历史记录。

光学迁移：

- Zemax 优化结果必须能追溯到原始设计文件、变量范围和 merit/评价指标。

验收标准：

- 你能回答：三个月后如何知道某张图是用哪个参数跑出来的？

## Week 15: FastAPI 与接口设计

学习内容：

- API endpoint、request、response。
- Pydantic schema 的作用。
- 错误状态码和错误信息设计。

推荐资源：

- FastAPI: First Steps、Path Parameters、Request Body
- roadmap.sh Backend: APIs、Authentication 可先了解

项目任务：

- 为 `/runs` 增加按状态筛选。
- 增加 `/runs/{run_id}` 查询单次运行详情。
- 写 API 手动测试记录。

光学迁移：

- 后续可以把光学任务提交、状态查询、报告下载都做成 API。

验收标准：

- 你能区分内部函数接口和对外 HTTP API。
- AI 写 API 时，你能检查输入校验和错误响应。

## Week 16: 软件架构、模块边界与重构

学习内容：

- 模块边界：CLI、runner、storage、optics、report 各自负责什么。
- 依赖方向：上层调用下层，避免互相缠绕。
- 重构不是重写，是在测试保护下改善结构。

推荐资源：

- MIT Missing Semester: Code Quality
- roadmap.sh Software Design and Architecture

项目任务：

- 画出当前项目模块依赖图。
- 找一个函数做小规模重构，并保持测试通过。
- 写一份“AI 代码审查 checklist”。

光学迁移：

- 光学公式、Zemax 接口、数据清洗、报告生成不能混在一个大脚本里。

验收标准：

- 你能指出一个“能跑但不可维护”的 AI 代码结构问题。
- 你知道何时该抽模块，何时不该过度设计。
