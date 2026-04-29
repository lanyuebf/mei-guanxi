# 有没关系？(mei-guanxi)

一个计算两件事情之间**相关性**的小工具。

灵感来自 [Spurious Correlations](https://www.tylervigen.com/spurious-correlations) 网站。

⚠️ 核心提醒：本项目旨在探索数据中的相关性，但请牢记：相关 ≠ 因果。两个变量一起变化，可能只是巧合，或受第三个隐藏变量影响。

## 功能

- 计算两个变量之间的皮尔逊相关系数
- 支持从 CSV 文件读取数据
- 输出结果 + 趣味解读

## 依赖安装

```bash
pip install pandas numpy
```

## 快速开始

该项目目前只完成了起步阶段，还无法正式使用

## 文件结构

```bash
mei-guanxi/
├── module0_test_data.py   # 测试数据生成器
├── module1_correlation.py # 相关系数计算核心
├── module2_formatter.py   # 数据格式转换（待完成）
├── module3_data_source.py # 数据获取（待完成）
├── main.py                # 主程序（待完成）
├── data/                  # CSV 数据文件存放处
├── tests/                 # 单元测试
└── README.md              # 本文件
```

## 免责声明

 ⚠️ 相关性 ≠ 因果关系。本工具仅供娱乐和学习使用。
