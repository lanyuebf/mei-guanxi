# 有没关系？(mei-guanxi)

一个计算两件事情之间**相关性**的小工具。

灵感来自 [Spurious Correlations](https://www.tylervigen.com/spurious-correlations) 网站。

⚠️ 核心提醒：本项目旨在探索数据中的相关性，但请牢记：相关 ≠ 因果。两个变量一起变化，可能只是巧合，或受第三个隐藏变量影响。

## 功能

- 计算两个变量之间的皮尔逊相关系数
- 支持多种数据格式：CSV、Excel (.xlsx/.xls)、JSON、TSV
- 自动发现 data/ 文件夹中的所有数据文件
- 交互式选择文件和变量
- 输出结果 + 趣味解读（基于经典案例库和历史记录）

## 依赖安装

```bash
pip install pandas numpy openpyxl xlrd
```

## 快速开始

- 1.将需要分析的数据文件(支持格式CSV/Excel/JSON/TSV)放入 `data/` 文件夹
- 2.运行主main.py:

    ```bash
    python main.py
- 3.跟随引导选择文件以及变量，查看相关系数和趣味解读

- 运行示例：

```bash
🔢 相关系数: 0.9723
✨ 高度正相关！它们像是在跳双人舞~
📖 经典案例：它们的关系像「冰淇淋销量 与 溺水人数」一样（相关系数 0.98）
```

## 文件结构

```bash
mei-guanxi/
├── module0_test_data.py   # 测试数据生成器
├── module1_correlation.py # 相关系数计算核心
├── module2_formatter.py   # 数据格式转换
├── module3_data_source.py # 数据获取（待完成）
├── fun_interpretations.py # 趣味解读模块
├── main.py                # 主程序
├── analysis_history.json  # 历史分析记录（自动生成，用于匹配案例）
├── data/                  # 数据文件存放处
│   ├── ice_cream_drowning.csv
│   ├── a_b.csv
│   ├── excel_test.xlsx          
│   └── *.json             
├── tests/                 # 单元测试
└── README.md              # 本文件
```

## 免责声明

 ⚠️ 相关性 ≠ 因果关系。本工具仅供娱乐和学习使用。
