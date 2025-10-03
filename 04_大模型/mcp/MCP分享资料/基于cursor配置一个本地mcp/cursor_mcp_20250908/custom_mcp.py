# custom_mcp.py
from mcp.server.fastmcp import FastMCP
import pandas as pd
import os

mcp = FastMCP()

@mcp.tool()
def analyze_excel(file_path: str, target_column: str = "Sales") -> str:
    """
    读取本地 Excel 文件并分析指定列
    :param file_path: Excel 文件的绝对路径（必须）
    :param target_column: 要分析的列名（默认 Sales）
    :return: 分析结果的 JSON 字符串
    """
    try:
        # 检查文件是否存在
        if not os.path.exists(file_path):
            return f"❌ 文件不存在: {file_path}"
        
        # 读取 Excel（自动处理 .xls/.xlsx）
        df = pd.read_excel(file_path)
        
        # 基础分析
        result = {
            "total_rows": len(df),
            "columns": list(df.columns),
            "sample_data": df.head(2).to_dict(),
        }
        
        # 目标列分析（如果存在）
        if target_column in df.columns:
            result.update({
                "column_avg": float(df[target_column].mean()),
                "column_max": float(df[target_column].max()),
                "column_min": float(df[target_column].min())
            })
        else:
            result["warning"] = f"⚠️ 列 '{target_column}' 不存在！可用列: {list(df.columns)}"
        
        return str(result)  # Cursor MCP 要求返回字符串
    
    except Exception as e:
        return f"🚨 处理失败: {str(e)}"

if __name__ == "__main__":
    mcp.run(transport='stdio')