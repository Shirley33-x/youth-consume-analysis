import streamlit as st
import pandas as pd

st.set_page_config(page_title="青年周末消费分析小程序",layout="wide")
st.title("📊城市青年周末消费分析小程序")
st.markdown("数据集：城市年轻人周末休闲消费记录，PowerBI完成深度BI看板，本页面为轻量化网页小程序")

#读取清洗完成数据
df = pd.read_csv("青年消费清洗后.csv",encoding="utf‑8‑sig")

#侧边栏筛选器（小程序交互）
with st.sidebar:
    st.header("🔍筛选条件")
    select_city = st.multiselect("选择城市",options=sorted(df["所在城市"].unique()),default=sorted(df["所在城市"].unique()))
    select_age = st.multiselect("选择年龄段",options=sorted(df["年龄段"].unique()),default=sorted(df["年龄段"].unique()))

df_filter = df[df["所在城市"].isin(select_city) & df["年龄段"].isin(select_age)]

#核心KPI卡片
col1,col2,col3,col4 = st.columns(4)
col1.metric("总消费金额",round(df_filter["消费金额"].sum(),2))
col2.metric("消费总次数",len(df_filter))
col3.metric("平均单次消费",round(df_filter["消费金额"].mean(),2))
rep_rate = round(df_filter["是否复购"].sum() / len(df_filter) *100,2)
col4.metric("复购占比(%)",rep_rate)

st.divider()

st.subheader("📈各城市消费统计")
city_df = df_filter.groupby("所在城市").agg(
    总消费额=("消费金额","sum"),
    订单数=("消费ID","count")
).reset_index()
st.bar_chart(city_df,x="所在城市",y="总消费额")

st.subheader("🎯各类消费订单分布")
type_df = df_filter.groupby("消费类型")["消费ID"].count().reset_index()
type_df.columns = ["消费类型","订单数量"]
st.bar_chart(type_df,x="消费类型",y="订单数量")

st.subheader("📅月度消费趋势")
month_df = df_filter.groupby("消费月份")["消费金额"].sum().reset_index()
st.line_chart(month_df,x="消费月份",y="消费金额")

st.divider()
st.subheader("原始明细数据预览")
st.dataframe(df_filter.head(100))

st.caption("项目技术栈：Excel原始数据｜PyCharm(Pandas)数据清洗｜PowerBI交互式BI看板｜Streamlit网页小程序")
