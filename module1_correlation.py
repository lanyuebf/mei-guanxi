# module1_correlation.py
"""
相关系数计算模块
"""

def pearson_correlation(x, y):
    """
    计算皮尔逊相关系数
    
    参数:
        x: 数字列表
        y: 数字列表（长度与x相同）
    
    返回:
        相关系数（-1 到 1 之间）
        如果输入无效，返回 None
    """
    # 检查输入
    if len(x) != len(y):
        print("错误：两个列表长度不一致")
        return None
    
    if len(x) == 0:
        print("错误：列表为空")
        return None
    
    n = len(x)
    
    # 计算平均值
    mean_x = sum(x) / n
    mean_y = sum(y) / n
    
    # 计算分子和分母的各个部分
    numerator = 0
    diff_x_squared_sum = 0
    diff_y_squared_sum = 0
    
    for i in range(n):
        diff_x = x[i] - mean_x
        diff_y = y[i] - mean_y
        
        numerator += diff_x * diff_y
        diff_x_squared_sum += diff_x ** 2
        diff_y_squared_sum += diff_y ** 2
    
    # 避免除以零
    if diff_x_squared_sum == 0 or diff_y_squared_sum == 0:
        print("警告：数据没有变化（方差为零）")
        return 0
    
    denominator = (diff_x_squared_sum ** 0.5) * (diff_y_squared_sum ** 0.5)
    
    return numerator / denominator


# 一个更简单但功能一样的版本（用库）
# def correlation_with_pandas(x, y):
#    """使用 pandas 计算相关系数（需要安装 pandas）"""
#     import pandas as pd
#     df = pd.DataFrame({'x': x, 'y': y})
#     return df['x'].corr(df['y'])


if __name__ == "__main__":
    # 测试代码
    print("测试模块1：相关系数计算")
    print("-" * 30)
    
    # 测试完美正相关
    x = [1, 2, 3, 4, 5]
    y = [2, 4, 6, 8, 10]
    r = pearson_correlation(x, y)
    print(f"完美正相关: {r:.4f} (应该是 1.0)")
    
    # 测试完美负相关
    x = [1, 2, 3, 4, 5]
    y = [10, 8, 6, 4, 2]
    r = pearson_correlation(x, y)
    print(f"完美负相关: {r:.4f} (应该是 -1.0)")
    
    # 测试不相关
    x = [1, 2, 3, 4, 5]
    y = [5, 5, 5, 5, 5]
    r = pearson_correlation(x, y)
    print(f"无变化数据: {r} (应该是 0)")