'''
大模型调用--多轮次
'''

import requests
import json
from requests.exceptions import RequestException, Timeout
import time

def qianfan_multi_round_chat():
    # -------------------------- 1. 基础配置（需替换为你的信息） --------------------------
    API_URL = "https://qianfan.baidubce.com/v2/chat/completions"# 固定请求地址
    # API_KEY = "bce-v3/ALTAK-E4GTE6Lxxxxxxxxxxxxxxxxxxx 你的API Key
    API_KEY = "bce-v3/ALTAK-4IMWLk7PzJbQiS8b0mQGk/c9092ee46179182351ce6a770dd89edc82756b7a"

    MODEL_ID = "ernie-4.5-turbo-128k"  # 模型ID（可替换为ernie-3.5-turbo等）
    MAX_RETRIES = 2  # 失败重试次数
    TIMEOUT = 30  # 请求超时时间（秒）

    # -------------------------- 2. 初始化历史对话上下文 --------------------------
    messages = [
        {
            "role": "system",
            "content": "你是专业且耐心的对话助手，基于历史上下文回复，简洁易懂，避免重复。"
        }
    ]
    print("=" * 50)
    print("多轮对话已启动（输入「退出」结束对话）")
    print("=" * 50 + "\n")

    # -------------------------- 3. 循环多轮交互（核心：显式展示用户问题） --------------------------
    while True:
        # 3.1 获取用户输入（带验证）
        user_input = input("请输入你的问题：").strip()
        if not user_input:
            print("❌ 提示：输入不能为空，请重新输入！\n")
            continue
        if user_input.lower() in ["退出", "quit", "exit"]:
            print("\n助手：对话结束，期待下次交流！")
            break

        # -------------------------- 显式打印当前用户问题 --------------------------
        print(f"\n你：{user_input}")  # 用户输入后，立即展示问题，避免遗忘
        print("助手：正在思考...\n")  # 加载提示，提升交互体验

        # 3.2 将用户问题追加到历史上下文
        messages.append({"role": "user", "content": user_input})

        # 3.3 发送API请求（带重试机制）
        response = None
        for retry in range(MAX_RETRIES + 1):
            try:
                headers = {
                    "Content-Type": "application/json",
                    "Authorization": f"Bearer {API_KEY}"
                }
                payload = {
                    "model": MODEL_ID,
                    "messages": messages,  # 携带完整历史对话
                    "temperature": 0.6,
                    "max_tokens": 1024,
                    "stream": False,
                    "stop": ["\n你："]
                }

                response = requests.post(
                    url=API_URL,
                    headers=headers,
                    data=json.dumps(payload, ensure_ascii=False).encode('utf-8'),
                    timeout=TIMEOUT
                )
                response.raise_for_status()
                break

            except Timeout:
                print(f"⏳ 提示：请求超时（第{retry+1}/{MAX_RETRIES+1}次），正在重试...\n")
                time.sleep(1)
            except RequestException as e:
                error_msg = f"❌ 请求失败（第{retry+1}/{MAX_RETRIES+1}次）：{str(e)}"
                if response:
                    error_msg += f"\nAPI错误详情：{response.text[:500]}"
                print(f"{error_msg}\n")
                if retry == MAX_RETRIES:
                    print("❌ 提示：已达最大重试次数，本轮对话失败，请重新提问！\n")
                    messages.pop()  # 移除无效的用户输入
                    break
                time.sleep(1)

        if retry == MAX_RETRIES and response is None:
            continue

        # 3.4 解析响应并展示助手回复
        try:
            result = response.json()
            assistant_msg = result["choices"][0]["message"]
            assistant_content = assistant_msg.get("content", "").strip()

            if not assistant_content:
                print("助手：抱歉，未获取到有效回复，请重新提问！\n")
                messages.pop()
                continue

            # -------------------------- 清晰展示助手回复 --------------------------
            print(f"助手：{assistant_content}\n")
            messages.append(assistant_msg)

            # -------------------------- 打印「历史对话回顾」（含所有用户问题） --------------------------
            print("📜 历史对话回顾：")
            print("-" * 30)
            # 遍历历史，只展示用户和助手的消息（过滤system角色）
            for msg in messages:
                if msg["role"] == "user":
                    print(f"你：{msg['content']}")
                elif msg["role"] == "assistant":
                    print(f"助：{msg['content'][:50]}..." if len(msg['content']) > 50 else f"助：{msg['content']}")
            print("-" * 30 + "\n")

            # 3.5 Token消耗提示（保留原有功能）
            usage = result.get("usage", {})
            prompt_tokens = usage.get("prompt_tokens", 0)
            completion_tokens = usage.get("completion_tokens", 0)
            total_tokens = usage.get("total_tokens", 0)
            print(f"📊 Token消耗：提问：{prompt_tokens}个 | 模型回答：{completion_tokens}个 | 总计{total_tokens}个\n")

            # 上下文长度预警（保留原有功能）
            if total_tokens > 7000 and "8k" in MODEL_ID.lower():
                print("⚠️ 提示：当前Token已接近8K模型上限（8192），继续对话可能截断历史！\n")

        except (KeyError, json.JSONDecodeError) as e:
            print(f"❌ 解析响应失败：{str(e)}，API返回：{response.text[:500]}\n")
            messages.pop()
            continue

# 启动对话
if __name__ == "__main__":
    qianfan_multi_round_chat()