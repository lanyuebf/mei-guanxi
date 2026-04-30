# main.py
"""
主程序：整合所有模块，分析两个变量的相关性
"""

from module1_correlation import pearson_correlation
from module2_formatter import csv_to_standard

def analyze_correlation(csv_file, col1, col2):
    """
    分析 CSV 文件中两列数据的相关性
    
    参数:
        csv_file: CSV 文件路径
        col1: 第一个变量的列名
        col2: 第二个变量的列名
    """
    print(f"\n📊 分析文件: {csv_file}")
    print(f"📈 变量1: {col1}")
    print(f"📈 变量2: {col2}")
    print("-" * 40)
    
    try:
        # 1. 读取数据
        x, y = csv_to_standard(csv_file, col1, col2)
        
        # 2. 计算相关系数
        r = pearson_correlation(x, y)
        
        # 3. 输出结果
        print(f"🔢 相关系数: {r:.4f}")
        
        # 4. 趣味解读
        if r > 0.8:
            print("✨ 高度正相关！它们像是在跳双人舞~")
        elif r < -0.8:
            print("✨ 高度负相关！一个上升另一个就下降~")
        elif abs(r) < 0.2:
            print("🤔 几乎不相关，可能只是巧合哦~")
        else:
            print("📊 中等相关，需要更多证据判断")
            
        return r
        
    except FileNotFoundError:
        print(f"❌ 错误：找不到文件 {csv_file}")
        return None
    except KeyError as e:
        print(f"❌ 错误：找不到列名 {e}")
        print(f"   请检查 CSV 文件的列名是否正确")
        return None
    except Exception as e:
        print(f"❌ 错误：{e}")
        return None


def show_csv_columns(csv_file):
    """显示 CSV 文件的列名，方便用户知道有哪些列可选"""
    import pandas as pd
    try:
        df = pd.read_csv(csv_file)
        columns = df.columns.tolist()
        print(f"\n📋 {csv_file} 中的列名: {columns}")
        return columns
    except Exception as e:
        print(f"无法读取文件: {e}")
        return []


if __name__ == "__main__":
    print("=" * 50)
    print("🎯 相关性分析工具 - 有没关系？")
    print("=" * 50)
    
    # 显示两个数据文件的列名，方便你确认
    print("\n📁 检测到的数据文件：")
    
    # 检查并显示 ice_cream_drowning.csv 的列名
    try:
        show_csv_columns("data/ice_cream_drowning.csv")
    except:
        print("⚠️ 未能读取 data/ice_cream_drowning.csv")
    
    # 检查并显示 a_b.csv 的列名
    try:
        show_csv_columns("data/a_b.csv")
    except:
        print("⚠️ 未能读取 data/a_b.csv")
    
    print("\n" + "=" * 50)
    print("开始分析...")
    
    # 分析第一个文件：冰淇淋 vs 溺水
    analyze_correlation(
        "data/ice_cream_drowning.csv",
        "ice_cream_sales",
        "drowning_accidents"
    )
    
    # 分析第二个文件：a vs b
    analyze_correlation(
        "data/a_b.csv",
        "a",   # 替换成实际的列名
        "b"    # 替换成实际的列名
    )