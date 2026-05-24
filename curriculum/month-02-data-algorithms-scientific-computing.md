# Month 2: 数据结构、算法与科学数据处理

目标：你能理解数据如何组织，能判断 AI 代码是否低效，能处理真实科研数据。

## Week 5: 复杂度、数组、哈希表

学习内容：

- 时间复杂度和空间复杂度。
- list/array、dict/hash map、set 的适用场景。
- 为什么同样能跑的代码，数据量变大后会完全不可用。

推荐资源：

- Coding Interview University: Big-O、Arrays、Hash Table
- CS 自学指南：数据结构与算法目录

项目任务：

- 新增一个 `src/rcw/data/` 模块。
- 实现读取 CSV/JSON 的基础函数。
- 对比 list 查找和 dict 查找在任务记录查询中的差异。

光学迁移：

- 假设你有 10 万条光线追迹结果，思考 spot 数据应该如何组织。

验收标准：

- 你能解释什么时候用 list，什么时候用 dict，什么时候用 set。
- 你能指出 AI 代码中明显的 O(n²) 风险。

## Week 6: pandas 数据清洗与科研表格

学习内容：

- DataFrame、列选择、缺失值、分组统计、导出。
- 数据清洗和计算逻辑分离。
- 原始数据、处理数据、最终报告三者不要混在一起。

推荐资源：

- freeCodeCamp: Scientific Computing with Python 相关练习
- pandas 官方 getting started 可作为查询材料

项目任务：

- 添加 `examples/sample_spot.csv` 或类似测试数据。
- 实现 spot 数据读取、字段校验、RMS 计算。
- 生成一个简单统计报告。

光学迁移：

- 用表格形式保存视场、波长、RMS spot、MTF 指标。

验收标准：

- 你能处理空值、错误列名、单位列缺失。
- 你能让 AI 为数据清洗函数补测试，而不是只写正常路径。

## Week 7: NumPy 向量化与数值计算习惯

学习内容：

- ndarray、shape、axis、broadcasting。
- 向量化为什么通常比 Python 循环更适合数值计算。
- 数值计算中的 dtype、单位、精度问题。

推荐资源：

- NumPy 官方 quickstart
- freeCodeCamp Scientific Computing with Python

项目任务：

- 把 RMS spot 计算写成 NumPy 版本。
- 对比纯 Python 版本和 NumPy 版本的可读性、性能和测试方式。
- 为二维点数组增加 shape 校验。

光学迁移：

- 用 NumPy 表达 ray intercept、wavefront grid 或 pupil sampling。

验收标准：

- 你能解释 `shape=(N, 2)` 的数据代表什么。
- 你能识别 AI 写出的隐式 broadcasting 错误。

## Week 8: 排序、搜索、树/图的工程直觉

学习内容：

- 排序和二分搜索。
- 树和图的基本概念。
- 依赖关系、任务图、文件引用关系为什么可以看成图。

推荐资源：

- Coding Interview University: Trees、Graphs、Sorting、Searching
- Build Your Own X 中的小型搜索或命令行项目

项目任务：

- 为运行记录实现按时间、状态、任务名排序。
- 设计一个简单的任务依赖模型：任务 B 依赖任务 A 的输出。
- 写出数据结构，不必实现复杂调度器。

光学迁移：

- 把一个光学设计流程看作任务图：导入设计、参数扫描、运行分析、提取指标、生成报告。

验收标准：

- 你能画出一个科研计算 workflow 的依赖图。
- 你能解释为什么任务依赖不能只靠文件名随便拼接。
