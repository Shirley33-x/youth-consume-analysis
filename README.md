# 城市青年周末休闲消费分析系统
技术栈：Python(Pandas、Numpy)、PowerBI、Streamlit、Anaconda

## 项目简介
模拟城市青年周末吃喝玩乐消费数据分析实战项目。
1. Python生成520条包含空值、金额异常的模拟业务数据集
2. Pandas完成脏数据清洗、异常过滤、业务字段衍生
3. PowerBI制作交互式BI看板，编写DAX度量值，切片器多维度联动筛选
4. Streamlit搭建本地网页小程序，实现筛选、图表、明细查看

## 运行方式
启动网页时要在Anaconda Prompt中，千万不能在Pycharm中运行
pip install pandas numpy openpyxl streamlit
python main.py               #生成原始数据集
python consume_analyse.py     #数据清洗
streamlit run web_app.py      #启动网页