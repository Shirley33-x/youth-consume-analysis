import pandas as pd

#读取原始excel
df = pd.read_excel("青年消费原始数据.xlsx")
print("原始数据行数：",len(df))

#1、数据清洗
#消费金额异常过滤，小于10或者大于1200全部删除
df = df[(df["消费金额"] >=10) & (df["消费金额"] <=1200)]
#去除空行
df = df.dropna(subset=["消费ID","消费日期","消费类型"])

#新增衍生字段
df["消费日期"] = pd.to_datetime(df["消费日期"])
df["消费月份"] = df["消费日期"].dt.strftime("%Y‑%m")

#复购文本转换 0=不复购 1=愿意复购
df["复购标签"] = df["是否复购"].map({0:"不复购",1:"愿意复购"})

#单次消费分层
def level_money(val):
    if val <100:
        return "低消费(<100)"
    elif val <300:
        return "中等消费(100‑300)"
    else:
        return "高消费(>300)"
df["消费档次"] = df["消费金额"].apply(level_money)

print("清洗完成行数：",len(df))

#多维度预统计，给网页小程序使用
city_stats = df.groupby("所在城市").agg(
    总消费额=("消费金额","sum"),
    消费次数=("消费ID","count"),
    平均单次消费=("消费金额","mean")
).reset_index()

type_stats = df.groupby("消费类型").agg(
    总消费额=("消费金额","sum"),
    消费次数=("消费ID","count"),
    平均评分=("评分","mean")
).reset_index()

age_stats = df.groupby("年龄段").agg(
    总消费额=("消费金额","sum"),
    消费次数=("消费ID","count")
).reset_index()

#输出清洗后的文件，给PowerBI读取
df.to_csv("青年消费清洗后.csv",encoding="utf‑8‑sig",index=False)
city_stats.to_csv("城市维度统计.csv",encoding="utf‑8‑sig",index=False)
type_stats.to_csv("消费类型统计.csv",encoding="utf‑8‑sig",index=False)

print("✅清洗文件导出完成：青年消费清洗后.csv")
