# fun_interpretations.py
"""
趣味解读库 - 根据相关系数匹配经典案例
"""

import json
import os

# ========== 1. 静态经典案例库（来自 Tyler Vigen 网站）==========
classic_cases = [
    {"name": "尼古拉斯·凯奇电影数量 与 泳池溺水人数", "r": 0.95},
    {"name": "奶酪消费量 与 床单缠绕死亡人数", "r": 0.95},
    {"name": "马苏里拉奶酪消费量 与 土木工程博士学位授予数", "r": 0.96},
    {"name": "美国小姐的年龄 与 被蒸汽/热水烫伤死亡数", "r": 0.93},
    {"name": "离婚率 与 人造奶油消费量", "r": 0.99},
    {"name": "冰淇淋销量 与 溺水人数", "r": 0.98},
    {"name": "巧克力消费量 与 诺贝尔奖得主数量", "r": 0.95},
    {"name": "美国在科技上的支出 与 上吊自杀人数", "r": 0.99},
    {"name": "人均奶酪消费量 与 因床单缠绕死亡的人数", "r": 0.95},
    {"name": "肯塔基州结婚率 与 渔船溺水人数", "r": 0.95},
    {"name": "鸡肉消费量 与 纸制品消费量", "r": 0.996},
    {"name": "麦当劳全球收入 与 非食用渔业产品出口", "r": 0.978},
    {"name": "美国大学入学人数 与 电视砸伤人数", "r": 0.996},
    {"name": "蜜蜂蜂群数量 与 俄罗斯核弹头数量", "r": 0.979},
    {"name": "LEGO收入 与 商业太空发射收入", "r": 0.994},
    {"name": "计算机科学博士数量 与 蜂蜜蜂群数量", "r": -0.83},
    {"name": "游泳池溺水人数 与 尼古拉斯·凯奇电影", "r": 0.95},
    {"name": "美国原油进口 与 高果糖玉米糖浆消费量", "r": 0.885},

    # 中高强度（0.8-0.9）
    {"name": "犹他州土地维护人员数 与 索马里化石燃料使用量", "r": 0.88},
    {"name": "美国原油进口 与 高果糖玉米糖浆消费量", "r": 0.88},
    {"name": "叫Georgia的婴儿数 与 索马里化石燃料使用量", "r": 0.86},
    
    # 中等强度（0.6-0.8）
    {"name": "肯塔基州结婚率 与 渔船溺水人数", "r": 0.78},
    {"name": "电影院收入 与 水库蓄水量", "r": 0.72},
    {"name": "人均奶酪消费量 与 床单缠绕死亡人数", "r": 0.68},
    
    # 中低强度（0.4-0.6）
    {"name": "非商业太空发射次数 与 美国社会学博士数量", "r": 0.55},
    {"name": "墨西哥哈斯鳄梨价格 与 比特币价格", "r": 0.52},
    {"name": "人造奶油消费量 与 缅因州离婚率", "r": 0.50},

    # 负相关案例（-0.9 到 -0.7）
    {"name": "美国蜜蜂蜂群数量 与 青少年因大麻被捕人数", "r": -0.93},
    {"name": "计算机科学博士数量 与 全脂牛奶人均消费量", "r": -0.94},
    {"name": "南达科他州律师人数 与 行人交通事故死亡数(1999-2010)", "r": -0.94},
    
    # 负相关案例（-0.7 到 -0.5）
    {"name": "结婚率 与 糖果消费量", "r": -0.65},
    {"name": "年龄 与 糖果消费偏好", "r": -0.60},
    {"name": "GDP增长率 与 区域蟑螂数量", "r": -0.55},
    
    # 负相关案例（更低强度）
    {"name": "南达科他州律师人数 与 行人交通事故死亡数(2008-2017)", "r": -0.17},
    {"name": "心理学学士学位授予数 与 美国小姐年龄", "r": -0.25},
]

USER_HISTORY_FILE = "analysis_history.json"


def load_user_history():
    """加载用户历史分析记录"""
    if os.path.exists(USER_HISTORY_FILE):
        try:
            with open(USER_HISTORY_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
    return []


def save_to_history(col1, col2, r):
    """保存本次分析到历史记录"""
    history = load_user_history()
    history.append({
        "col1": col1,
        "col2": col2,
        "r": round(r, 4)
    })
    # 只保留最近30条，避免文件过大
    if len(history) > 30:
        history = history[-30:]
    with open(USER_HISTORY_FILE, "w", encoding="utf-8") as f:
        json.dump(history, f, ensure_ascii=False, indent=2)


def find_closest_case(r, current_col1=None, current_col2=None):
    """
    先从动态库找，再从静态库找最接近的案例
    
    参数:
        r: 计算出的相关系数
        current_col1: 当前分析的第一个变量名（用于排除自身）
        current_col2: 当前分析的第二个变量名（用于排除自身）
    
    返回:
        最接近的案例字典，包含 name, r, source
        如果没有接近的（差值>0.15），返回 None
    """
    abs_r = abs(r)
    best_match = None
    best_diff = 1.0
    
    # 1. 先尝试从用户历史中找
    history = load_user_history()
    for record in history:
        # 排除当前正在分析的这对变量
        if current_col1 and current_col2:
            if (record["col1"] == current_col1 and record["col2"] == current_col2) or \
               (record["col1"] == current_col2 and record["col2"] == current_col1):
                continue  # 跳过自己
        
        diff = abs(record["r"] - abs_r)
        if diff < best_diff:
            best_diff = diff
            best_match = {
                "name": f"{record['col1']} 与 {record['col2']}",
                "r": record["r"],
                "source": "history"
            }
    
    # 2. 再从静态经典库中找
    for case in classic_cases:
        diff = abs(case["r"] - abs_r)
        if diff < best_diff:
            best_diff = diff
            best_match = {
                "name": case["name"],
                "r": case["r"],
                "source": "classic"
            }
    
    # 只有差值小于0.15才返回，否则返回None
    if best_match and best_diff < 0.15:
        return best_match
    return None


def get_fun_interpretation(r, col1, col2):
    """
    根据相关系数返回趣味解读（两行格式）
    
    参数:
        r: 相关系数
        col1: 第一个变量名
        col2: 第二个变量名
    
    返回:
        包含两行文本的字符串
    """
    abs_r = abs(r)
    
    # 第一行：程度描述
    if abs_r > 0.8:
        if r > 0:
            line1 = "✨ 高度正相关！它们像是在跳双人舞~"
        else:
            line1 = "✨ 高度负相关！它们像是在玩跷跷板~"
    elif abs_r > 0.5:
        if r > 0:
            line1 = "📊 中度正相关，有点默契但不多~"
        else:
            line1 = "📊 中度负相关，有点反向但也不明显~"
    elif abs_r > 0.3:
        line1 = "🔍 弱相关，也许只是巧合~"
    else:
        line1 = "🤔 几乎不相关，它们大概不认识~"
    
    # 第二行：找最接近的经典案例作为例子
    closest = find_closest_case(r, col1, col2) 
    if closest:
        source_tag = "📚 经典案例" if closest["source"] == "classic" else "📝 你的历史记录"
        line2 = f"{source_tag}：它们的关系像「{closest['name']}」一样（相关系数 {closest['r']}）"
    else:
        # 没有接近的案例，用通用描述
        if abs_r > 0.8:
            line2 = f"💡 这和历史上那些『伪相关性』很像，看似相关实则无关~"
        elif abs_r < 0.2:
            line2 = f"💡 就像 Tyler Vigen 说的：有时候高度相关，纯属巧合"
        else:
            line2 = f"💡 相关性不代表因果，这只是数据的舞蹈~"
    
    return f"{line1}\n{line2}"


if __name__ == "__main__":
    # 测试示例
    print("趣味解读示例：")
    print("-" * 50)
    
    test_results = [0.9723, 0.65, -0.88, 0.12, 0.45]
    for r in test_results:
        print(f"\n相关系数 {r}：")
        print(get_fun_interpretation(r, "变量A", "变量B"))
        print("-" * 40)