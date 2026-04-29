# module0_test_data.py
"""
测试数据生成器
用于测试相关系数计算函数
"""

def get_perfect_positive():
    """完全正相关的数据：y = 2x"""
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]
    return x, y

def get_perfect_negative():
    """完全负相关的数据：y = -2x + 12"""
    x = [1, 2, 3, 4, 5]
    y = [10, 8, 6, 4, 2]
    return x, y

def get_no_correlation():
    """不相关的数据：y 全是同一个值"""
    x = [1, 2, 3, 4, 5]
    y = [5, 5, 5, 5, 5]
    return x, y

def get_moderate_correlation():
    """中等正相关（人工构造）"""
    x = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # y 大致跟随 x，但有些波动
    y = [2, 4, 5, 7, 9, 10, 12, 14, 16, 18]
    return x, y

if __name__ == "__main__":
    # 测试：直接运行这个文件，看看数据
    x, y = get_perfect_positive()
    print(f"x: {x}")
    print(f"y: {y}")