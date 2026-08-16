import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

np.random.seed(66)
random.seed(66)

city_list = ["北京","上海","广州","成都","杭州","武汉"]
age_group = ["18-22学生","23-28职场新人","29-35中青年"]
income_level = ["3k-6k","6k-12k","12k-20k","20k以上"]
consume_type = ["餐饮探店","奶茶甜品","电影演出","户外露营","健身运动","桌游剧本杀","逛街购物"]
partner_type = ["独自","双人约会","朋友多人","家庭出行"]

# 生成全部周末日期
start = datetime(2025,3,1)
end = datetime(2025,8,31)
weekend_dates = []
current = start
while current <= end:
    if current.weekday() in [5,6]:
        # 全部使用普通英文减号 "-"
        weekend_dates.append(current.strftime("%Y-%m-%d"))
    current += timedelta(days=1)

row_count = 520
data_list = []
for i in range(1, row_count+1):
    cid = f"C{i:04d}"
    city = random.choice(city_list)
    age = random.choice(age_group)
    income = random.choice(income_level)
    ctype = random.choice(consume_type)
    cdate = random.choice(weekend_dates)
    money = round(np.random.normal(loc=220, scale=160),2)
    money = max(15, min(1200, money))
    partner = random.choice(partner_type)
    score = random.randint(1,5)
    repurchase = random.randint(0,1)
    data_list.append({
        "消费ID": cid,
        "所在城市": city,
        "年龄段": age,
        "月收入水平": income,
        "消费类型": ctype,
        "消费日期": cdate,
        "消费金额": money,
        "同行人数": partner,
        "评分": score,
        "是否复购": repurchase
    })

df_raw = pd.DataFrame(data_list)

# 手动制造脏数据（模拟真实业务，有缺失、异常）
dirty_idx = np.random.choice(df_raw.index, size=12, replace=False)
df_raw.loc[dirty_idx[:6], "消费金额"] = 2000
df_raw.loc[dirty_idx[6:], "消费金额"] = 5

nan_index = np.random.choice(df_raw.index, size=8, replace=False)
df_raw.loc[nan_index, "消费类型"] = np.nan

df_raw.to_excel("青年消费原始数据.xlsx", index=False)
print("✅520行原始数据集生成完成！输出文件：青年消费原始数据.xlsx")
print(f"数据集总行数：{len(df_raw)}")
print("⚠️已内置脏数据：消费金额异常值、消费类型空值，后续清洗脚本会过滤处理")
