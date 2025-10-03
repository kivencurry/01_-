#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""演示如何使用 custom_mcp.py 提供的 Excel 分析功能"""

import os
import json

# 由于 custom_mcp.py 已经在后台以 stdio 模式运行，这里提供一个模拟调用的示例
# 在实际使用中，你应该在与大模型对话时使用 analyze_excel 函数

def main():
    print("custom_mcp.py 已在后台运行")
    print("====================================")
    print("在与大模型对话时，你可以使用以下命令来分析本地 Excel 文件：\n")
    
    # 构建文件的绝对路径
    file_path = os.path.abspath("本地销售数据.xlsx")
    
    # 打印使用示例
    print("示例1：分析销量数据")
    print(f"analyze_excel(file_path=\"{file_path}\", target_column=\"销量（件）\")\n")
    
    print("示例2：查看文件基本信息")
    print(f"analyze_excel(file_path=\"{file_path}\")\n")
    
    print("====================================")
    print("返回结果说明：")
    print("返回的是一个JSON字符串，包含以下信息：")
    print("- total_rows: Excel文件的总行数")
    print("- columns: 所有列的名称列表")
    print("- sample_data: 前2行数据的样例")
    print("- column_avg: 目标列的平均值（如果目标列是数值列）")
    print("- column_max: 目标列的最大值（如果目标列是数值列）")
    print("- column_min: 目标列的最小值（如果目标列是数值列）")
    print("- warning: 如果指定的目标列不存在，会返回警告信息")
    
    # 模拟一个返回结果的示例
    print("\n\n模拟返回结果示例：")
    sample_result = {
        "total_rows": 4,
        "columns": ["产品类型", "销量（件）"],
        "sample_data": {
            "产品类型": {"0": "手机", "1": "平板"},
            "销量（件）": {"0": 1000, "1": 600}
        },
        "column_avg": 625.0,
        "column_max": 1000.0,
        "column_min": 100.0
    }
    
    print(json.dumps(sample_result, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()