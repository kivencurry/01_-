# 安装依赖：pip install requests openai
import requests
from openai import OpenAI

# 1. 调用MCP Server获取Excel数据
def fetch_from_mcp_server(file_path):
    mcp_server_url = "http://localhost:8000/get_excel_data"
    params = {"file_path": file_path, "sheet_name": "Sheet1"}
    response = requests.get(mcp_server_url, params=params)
    return response.json()["data"]  # 提取结构化数据

# 2. 将MCP获取的数据传给AI模型，生成分析结果
def ai_analyze_data(excel_data):
    # 配置DeepSeek API
    client = OpenAI(
        #api_key="你的DeepSeek API密钥",
        api_key="sk-c6990xxxxxxxx7ddec2",
        base_url="https://api.deepseek.com"
    )
    prompt = f"分析以下销售数据，总结TOP3热销产品：{excel_data}"
    response = client.chat.completions.create(
        model="deepseek-reasoner",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content

# 3. 执行流程
if __name__ == "__main__":
    excel_data = fetch_from_mcp_server("本地销售数据.xlsx")
    ai_result = ai_analyze_data(excel_data)
    print("AI分析结果：", ai_result)