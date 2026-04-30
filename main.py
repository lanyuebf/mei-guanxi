# main.py
"""
主程序：自动发现数据文件，交互式选择文件和变量进行相关性分析
"""

import os
import glob
import pandas as pd
from module1_correlation import pearson_correlation
from module2_formatter import csv_to_standard
from fun_interpretations import get_fun_interpretation, save_to_history


def discover_data_files(data_dir="data"):
    """自动发现 data 文件夹中的所有支持的数据文件"""
    if not os.path.exists(data_dir):
        os.makedirs(data_dir)
        print(f"📁 已创建 {data_dir}/ 文件夹，请将数据文件放入其中")
        return []
    
    # 支持的文件扩展名
    extensions = ['*.csv', '*.xlsx', '*.xls', '*.tsv', '*.json']
    files = []
    for ext in extensions:
        pattern = os.path.join(data_dir, ext)
        files.extend(glob.glob(pattern))
    
    return files


def list_available_files():
    """列出所有可用的数据文件，并让用户选择"""
    files = discover_data_files()  # 改这里
    
    if not files:
        print("\n❌ data 文件夹中没有找到支持的文件")
        print("💡 支持格式: .csv, .xlsx, .xls, .tsv, .json")
        return None
    
    print("\n📁 发现以下数据文件：")
    for i, f in enumerate(files, 1):
        size_kb = os.path.getsize(f) / 1024
        ext = os.path.splitext(f)[1].upper()
        print(f"  {i}. {os.path.basename(f)} ({ext}, {size_kb:.1f} KB)")
    
    while True:
        try:
            choice = input(f"\n请选择文件 (1-{len(files)})，或输入 0 退出: ")
            if choice == "0":
                return None
            idx = int(choice) - 1
            if 0 <= idx < len(files):
                return files[idx]
            else:
                print(f"请输入 1-{len(files)} 之间的数字")
        except ValueError:
            print("请输入有效的数字")


def select_columns(data_file):
    """显示所有列，让用户选择要分析的两列（支持多种格式）"""
    from module2_formatter import load_data_to_df
    
    df = load_data_to_df(data_file)  # ✅ 自动识别格式
    columns = df.columns.tolist()
    
    print(f"\n📋 文件 {os.path.basename(data_file)} 包含以下列：")
    for i, col in enumerate(columns, 1):
        sample = df[col].iloc[0] if len(df) > 0 else "无数据"
        if isinstance(sample, str) and len(str(sample)) > 30:
            sample = str(sample)[:27] + "..."
        dtype = df[col].dtype
        print(f"  {i}. {col} (类型: {dtype}, 示例: {sample})")
    
    while True:
        try:
            print("\n请选择要分析的两个变量：")
            col1_idx = int(input(f"第一个变量 (1-{len(columns)}): ")) - 1
            col2_idx = int(input(f"第二个变量 (1-{len(columns)}): ")) - 1
            
            if 0 <= col1_idx < len(columns) and 0 <= col2_idx < len(columns):
                col1 = columns[col1_idx]
                col2 = columns[col2_idx]
                
                if col1 == col2:
                    print("⚠️ 不能选择同一个变量，请重新选择")
                    continue
                
                if not pd.api.types.is_numeric_dtype(df[col1]):
                    print(f"⚠️ 警告：'{col1}' 不是数值类型，可能无法计算相关性")
                if not pd.api.types.is_numeric_dtype(df[col2]):
                    print(f"⚠️ 警告：'{col2}' 不是数值类型，可能无法计算相关性")
                
                confirm = input(f"\n确认分析 '{col1}' 和 '{col2}' 的相关性？(y/n): ").lower()
                if confirm == 'y':
                    return col1, col2
                else:
                    print("请重新选择")
            else:
                print(f"请输入 1-{len(columns)} 之间的数字")
        except ValueError:
            print("请输入有效的数字")


def analyze_single_file(csv_file, col1, col2):
    """分析单个文件中的两列数据"""
    print(f"\n📊 分析文件: {os.path.basename(csv_file)}")
    print(f"📈 变量1: {col1}")
    print(f"📈 变量2: {col2}")
    print("-" * 40)
    
    try:
        x, y = csv_to_standard(csv_file, col1, col2)
        
        if len(x) == 0:
            print("❌ 数据为空")
            return None
        
        r = pearson_correlation(x, y)
        
        if r is None:
            print("❌ 无法计算相关系数（数据可能无效）")
            return None
        
        # 输出相关系数
        print(f"🔢 相关系数: {r:.4f}")
        
        # 输出趣味解读（两行）
        interpretation = get_fun_interpretation(r, col1, col2)
        print(interpretation)
        
        # 额外信息：数据点数量
        print(f"📊 基于 {len(x)} 个数据点计算")
        
        # 保存到历史记录（供以后匹配使用）
        save_to_history(col1, col2, r)
        
        return r
        
    except FileNotFoundError:
        print(f"❌ 错误：找不到文件 {csv_file}")
        return None
    except KeyError as e:
        print(f"❌ 错误：找不到列名 {e}")
        return None
    except Exception as e:
        print(f"❌ 错误：{e}")
        return None


def main():
    """主程序入口"""
    print("=" * 55)
    print("🎯 相关性分析工具 - 有没关系？")
    print("   一个帮你发现数据中荒诞相关性的小工具")
    print("=" * 55)
    print("\n💡 提示: 将数据文件(CSV/Excel/JSON/TSV)放在 data/ 文件夹中，程序会自动识别")
    print("⚠️ 提醒：相关性 ≠ 因果关系，请勿据此做出重要决策")
    
    total_analyses = 0
    high_correlations = 0
    
    while True:
        csv_file = list_available_files()
        if csv_file is None:
            if total_analyses > 0:
                print(f"\n📊 本次会话共分析了 {total_analyses} 组关系")
                if high_correlations > 0:
                    print(f"✨ 其中发现了 {high_correlations} 个高度相关性")
            print("\n👋 再见！")
            break
        
        col1, col2 = select_columns(csv_file)
        r = analyze_single_file(csv_file, col1, col2)
        
        if r is not None:
            total_analyses += 1
            if abs(r) > 0.7:
                high_correlations += 1
        
        print("\n" + "-" * 40)
        again = input("\n是否继续分析其他文件？(y/n): ").lower()
        if again != 'y':
            if total_analyses > 0:
                print(f"\n📊 本次会话共分析了 {total_analyses} 组关系")
                if high_correlations > 0:
                    print(f"✨ 其中发现了 {high_correlations} 个高度相关性")
            print("\n👋 再见！")
            break
        print("\n" + "=" * 55)


if __name__ == "__main__":
    main()