# module2_formatter.py
"""
数据格式转换模块
"""

import pandas as pd

def csv_to_standard(csv_file_path, x_column, y_column):
    """
    从 CSV 文件读取数据，返回两个列表
    
    参数:
        csv_file_path: CSV 文件路径
        x_column: 第一个数据的列名
        y_column: 第二个数据的列名
    
    返回:
        (x_list, y_list) 两个数字列表
    """
    df = pd.read_csv(csv_file_path)
    x = df[x_column].tolist()
    y = df[y_column].tolist()
    return x, y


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