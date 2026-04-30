# module2_formatter.py
"""
数据格式转换模块
支持：CSV, Excel (.xlsx, .xls), JSON, TSV
"""

import pandas as pd
import json
import os


def load_data_to_df(file_path):
    """
    自动识别文件格式并加载为 DataFrame
    
    支持格式：
        .csv  : 逗号分隔
        .xlsx : Excel 2007+
        .xls  : Excel 97-2003
        .tsv  : 制表符分隔
        .json : JSON 格式
    
    参数:
        file_path: 文件路径
    
    返回:
        pandas DataFrame
    """
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"文件不存在: {file_path}")
    
    file_ext = os.path.splitext(file_path)[1].lower()
    
    try:
        if file_ext == '.csv':
            return pd.read_csv(file_path)
        
        elif file_ext in ['.xlsx', '.xls']:
            # 需要安装 openpyxl（对于 .xlsx）或 xlrd（对于 .xls）
            return pd.read_excel(file_path)
        
        elif file_ext == '.tsv':
            return pd.read_csv(file_path, sep='\t')
        
        elif file_ext == '.json':
            return pd.read_json(file_path)
        
        else:
            raise ValueError(f"不支持的文件格式: {file_ext}。支持: .csv, .xlsx, .xls, .tsv, .json")
    
    except Exception as e:
        print(f"❌ 读取文件失败: {e}")
        raise


def get_file_info(file_path):
    """
    获取文件的基本信息（用于显示）
    
    参数:
        file_path: 文件路径
    
    返回:
        包含文件信息的字典
    """
    df = load_data_to_df(file_path)
    return {
        "rows": len(df),
        "columns": len(df.columns),
        "column_names": df.columns.tolist(),
        "file_size_kb": os.path.getsize(file_path) / 1024
    }


def csv_to_standard(file_path, x_column, y_column):
    """
    从文件读取数据，返回两个列表（通用版本，支持多种格式）
    
    参数:
        file_path: 文件路径（支持 .csv, .xlsx, .xls, .tsv, .json）
        x_column: 第一个数据的列名
        y_column: 第二个数据的列名
    
    返回:
        (x_list, y_list) 两个数字列表
    """
    df = load_data_to_df(file_path)
    
    # 检查列是否存在
    if x_column not in df.columns:
        raise KeyError(f"列 '{x_column}' 不存在。可用列: {df.columns.tolist()}")
    if y_column not in df.columns:
        raise KeyError(f"列 '{y_column}' 不存在。可用列: {df.columns.tolist()}")
    
    # 转换为列表
    x = df[x_column].tolist()
    y = df[y_column].tolist()
    
    return x, y


# 保留原函数名以保持兼容
def csv_to_standard_csv_only(file_path, x_column, y_column):
    """仅支持 CSV 的原始版本（保留兼容）"""
    df = pd.read_csv(file_path)
    x = df[x_column].tolist()
    y = df[y_column].tolist()
    return x, y


if __name__ == "__main__":
    # 测试代码
    print("测试模块2：多格式文件读取")
    print("-" * 40)
    
    # 这里可以放你的测试代码
    print("✅ 模块2 加载成功，支持 CSV, Excel, JSON, TSV 格式")
if __name__ == "__main__":
    # 测试代码
    print("测试模块2：CSV 读取功能")
    print("-" * 30)
    
    # 测试读取数据
    x, y = csv_to_standard("data/a_b.csv", 
                           "a", 
                           "b")
    
    print(f"读取到的 x 列（a）: {x}")
    print(f"读取到的 y 列（b）: {y}")
    print(f"数据长度: {len(x)} 条")