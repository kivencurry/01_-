# 安装依赖（使用国内源）：pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn pandas openpyxl
# 或者使用阿里云源：pip install -i https://mirrors.aliyun.com/pypi/simple/ fastapi uvicorn pandas openpyxl
# 或者使用豆瓣源：pip install -i https://pypi.douban.com/simple/ fastapi uvicorn pandas openpyxl
from fastapi import FastAPI
import pandas as pd

app = FastAPI(title="Excel MCP Server")

# 定义MCP接口：接收Excel文件路径和查询条件，返回数据
@app.get("/get_excel_data")
def get_excel_data(file_path: str, sheet_name: str = "Sheet1"):
    # 读取Excel
    df = pd.read_excel(file_path, sheet_name=sheet_name)
    # 格式化为JSON（AI模型易理解）
    return {"status": "success", "data": df.to_dict("records")}

# 启动Server：uvicorn main:app --reload（本地端口8000）