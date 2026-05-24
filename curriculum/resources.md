# 推荐学习资源与使用方式

这个文件不是“全部学完”的书单，而是为 24 周路线服务的资源地图。原则是：每个阶段只取对当前项目有用的部分。

## 总体地图类

### CS 自学指南

链接：https://csdiy.wiki/

用途：中文课程索引，用来查找优质公开课。

使用方式：

- 第 1 月看“必学工具”里的 Git、GitHub、Docker。
- 第 2 月看“数据结构与算法”里的 CS61B 或 Princeton Algorithms。
- 第 3 月看“计算机系统基础”和“操作系统”目录，只做选读。
- 不要从头到尾刷完，把它当课程导航。

### OSSU Computer Science

链接：https://github.com/ossu/computer-science

用途：完整 CS 自学路线参考。

使用方式：

- 只取 CS Tools、Core Programming、Core Systems、Core Applications 中与当前项目有关的部分。
- 不按 OSSU 完整顺序学习，否则会偏离你的研究目标。

### roadmap.sh

链接：https://roadmap.sh/

用途：查知识结构，理解前端、后端、SQL、软件架构分别包含什么。

使用方式：

- 第 4 月看 Backend、SQL、Software Design and Architecture。
- 只用于查漏补缺，不作为打卡清单。

## 工具与工程化

### MIT Missing Semester

链接：https://missing.csail.mit.edu/

重点内容：

- Shell
- Command-line Environment
- Development Environment and Tools
- Debugging and Profiling
- Version Control and Git
- Packaging and Shipping Code
- Agentic Coding
- Code Quality

使用方式：

- 第 1 月主资源。
- 每看一讲都要在本项目里做一个对应操作，例如 Git 提交、调试、打包、写测试。

### Python venv 官方文档

链接：https://docs.python.org/3/tutorial/venv.html

重点内容：虚拟环境、依赖隔离、`pip`。

使用方式：第 1 月完成一次干净环境安装和测试运行。

### Python Packaging User Guide

链接：https://packaging.python.org/en/latest/tutorials/packaging-projects/

重点内容：`pyproject.toml`、包结构、可安装项目。

使用方式：第 1 月理解当前项目为什么采用 `src/rcw` 结构。

## 数据结构、算法与项目学习

### Coding Interview University

链接：https://github.com/jwasham/coding-interview-university

用途：系统梳理数据结构和算法。

使用方式：

- 第 2 月只看复杂度、数组、哈希表、栈/队列、树、图、排序、搜索。
- 不做高强度面试刷题，不追求题量。

### Build Your Own X

链接：https://github.com/codecrafters-io/build-your-own-x

用途：通过“造一个小版本”理解底层系统。

使用方式：

- 第 3 月选 Command-Line Tool、Database、Web Server 相关小项目。
- 目标是理解原理，不是复制完整教程。

### Project Based Learning

链接：https://github.com/practical-tutorials/project-based-learning

用途：寻找小项目练手。

使用方式：当某个概念只看文字不明白时，找一个小项目补手感。

## Web、后端、数据库

### FastAPI

链接：https://fastapi.tiangolo.com/

用途：第 4 月构建最小 API。

重点内容：

- Path/query/body 参数
- Pydantic 模型
- 错误处理
- 自动文档

### System Design Primer

链接：https://github.com/donnemartin/system-design-primer

用途：建立系统设计语言。

使用方式：

- 第 4 月看数据库、缓存、队列、负载均衡的概念。
- 只学“为什么需要这些东西”，不做大厂面试题。

### freeCodeCamp

链接：https://github.com/freeCodeCamp/freeCodeCamp

用途：补 Web、Python、数据库的基础练习。

使用方式：

- 如果 JavaScript/HTML/CSS 薄弱，第 4-6 月只取 Responsive Web Design、JavaScript、Relational Database 相关内容。

## 科学计算与光学

### SciPy Optimize

链接：https://docs.scipy.org/doc/scipy/tutorial/optimize.html

用途：第 5 月学习优化器、目标函数、约束、最小二乘。

使用方式：先用数学函数做 demo，再迁移到光学指标优化。

### prysm

链接：https://github.com/brandondube/prysm

用途：物理光学、波前、PSF/MTF、相位恢复等计算光学建模参考。

使用方式：第 5 月开始作为参考库，不急着深入源码。

### POPPY

链接：https://github.com/spacetelescope/poppy

用途：Python 物理光学传播、Fraunhofer/Fresnel 衍射、PSF 模拟。

使用方式：第 5-6 月用来理解物理光学仿真和高保真光学软件的边界。

### diffractio

链接：https://github.com/aocg-ucm/diffractio

用途：衍射和干涉光学仿真。

使用方式：作为傅里叶光学和波传播的补充工具。

### Ansys Zemax ZOS-API Python 入门

链接：https://optics.ansys.com/hc/en-us/articles/42661756633619-Getting-started-with-Python

用途：第 3 月后开始接触 Zemax 自动化。

重点内容：

- Python 与 ZOS-API 通信方式
- Python.NET 和 pywin32/COM 的差异
- 示例文件位置
- IDE 调试 API 对象

使用方式：先跑官方示例，再把代码包进本项目的 `rcw.optics.zemax` 适配层。

## 取舍原则

优先级从高到低：

1. 能帮助你维护 Research Computing Workbench 的内容。
2. 能帮助你审查 AI 代码质量的内容。
3. 能帮助你做科研数据处理和光学计算的内容。
4. 只在未来可能有用但当前不能落地的内容。

遇到资源过多时，先问：这周的项目交付需要它吗？如果不需要，先跳过。
