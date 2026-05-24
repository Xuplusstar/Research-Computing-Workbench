# Month 3: 系统、网络与自动化

目标：你能理解程序运行在操作系统和外部环境中，能写稳定的自动化脚本，并为 Zemax 自动化打基础。

## Week 9: 文件系统、路径、配置文件

学习内容：

- 绝对路径、相对路径、工作目录。
- Windows 路径、空格路径、中文路径的常见问题。
- JSON/YAML 配置文件如何驱动程序。

推荐资源：

- MIT Missing Semester: Shell、Command-line Environment
- Build Your Own X: Command-Line Tool 相关项目

项目任务：

- 改进配置加载错误提示。
- 支持一个更完整的示例配置，包括输入文件、输出目录、任务参数。
- 确保所有路径都通过 `pathlib.Path` 处理。

光学迁移：

- Zemax 文件、导出数据、图表、报告必须有稳定目录规范，避免覆盖或混乱。

验收标准：

- 你能解释“本地能跑，换目录不能跑”的常见原因。
- 项目不依赖硬编码绝对路径。

## Week 10: 进程、外部程序与批处理

学习内容：

- 进程、退出码、标准输出、标准错误。
- 调用外部程序的风险：路径、权限、阻塞、失败恢复。
- 批处理任务的日志设计。

推荐资源：

- CSAPP/OSTEP 选读进程部分
- MIT Missing Semester: Automation 旧课题

项目任务：

- 设计 `rcw batch config_folder` 的接口草案。
- 为批处理任务定义状态：pending、running、completed、failed。
- 记录每个任务的开始时间、结束时间、错误信息。

光学迁移：

- 把 Zemax 批量分析看成外部软件自动化任务，而不是普通函数调用。

验收标准：

- 你能区分 Python 函数错误和外部进程错误。
- 你能要求 AI 为失败任务保留日志和输入配置。

## Week 11: HTTP、API 与本地服务

学习内容：

- HTTP 请求/响应、GET/POST、状态码。
- 本地端口、localhost、服务启动和停止。
- API 与普通脚本的区别。

推荐资源：

- roadmap.sh Backend: Internet、APIs
- FastAPI 官方首页和 First Steps

项目任务：

- 运行本项目的 FastAPI 占位应用。
- 增加 `/health` 和 `/runs` 的手动验证记录。
- 写一段说明：什么时候需要 API，什么时候脚本足够。

光学迁移：

- 如果未来做一个光学设计任务面板，后端 API 可以负责提交任务和查询结果。

验收标准：

- 你能解释浏览器访问 API 和命令行运行脚本的差别。
- 你知道端口占用、服务未启动、路径错误分别是什么表现。

## Week 12: Zemax ZOS-API 边界与自动化设计

学习内容：

- ZOS-API 是外部软件接口，不等同于普通 Python 库。
- Python.NET、COM/pywin32 的基本区别。
- 适配层思想：把商业软件调用隔离在一个模块中。

推荐资源：

- Ansys Zemax: Getting started with Python
- Ansys ZOS-API tutorial series

项目任务：

- 阅读 `src/rcw/optics/zemax.py`。
- 设计真实 Zemax 集成时的输入输出：设计文件、变量、分析类型、导出文件、错误信息。
- 不急着写真实接口，先把边界设计清楚。

光学迁移：

- 明确 Zemax 自动化的最小闭环：打开文件、修改参数、运行分析、导出指标、保存版本。

验收标准：

- 你能向 AI 清楚描述 Zemax 自动化任务，而不是只说“帮我控制 Zemax”。
- 你知道商业软件接口失败时需要记录哪些诊断信息。
