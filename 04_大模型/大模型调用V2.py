'''
流式返回
'''

import requests
import json
from requests.exceptions import RequestException, Timeout
import time

def qianfan_multi_round_chat():
    # -------------------------- 1. 基础配置 --------------------------
    API_URL = "https://qianfan.baidubce.com/v2/chat/completions"   # 已去空格
    API_KEY = "bce-v3/ALTAK-4IMWLk7PzJbQiS8b0mQGk/c9092ee46179182351ce6a770dd89edc82756b7a"
    MODEL_ID = "ernie-4.5-turbo-128k"
    MAX_RETRIES = 2
    CONNECT_TIMEOUT, READ_TIMEOUT = 10, 30   # 连接 10 s，读 30 s

    messages = [{"role": "system",
                 "content": "你是专业且耐心的对话助手，基于历史上下文回复，简洁易懂，避免重复。"}]
    print("=" * 50)
    print("多轮对话已启动（输入「退出」结束对话）")
    print("=" * 50 + "\n")

    # -------------------------- 2. 多轮循环 --------------------------
    while True:
        user_input = input("请输入你的问题：").strip()
        if not user_input:
            print("❌ 提示：输入不能为空，请重新输入！\n")
            continue
        if user_input.lower() in ["退出", "quit", "exit"]:
            print("\n助手：对话结束，期待下次交流！")
            break

        print(f"\n你：{user_input}")
        messages.append({"role": "user", "content": user_input})
        print("助手：", end="", flush=True)   # 流式前缀

        # -------------------------- 3. 流式请求 --------------------------
        headers = {"Content-Type": "application/json",
                   "Authorization": f"Bearer {API_KEY}"}
        payload = {"model": MODEL_ID,
                   "messages": messages,
                   "temperature": 0.6,
                   "max_tokens": 1024,
                   "stream": True}

        reply_chunks = []
        for retry in range(MAX_RETRIES + 1):
            try:
                with requests.post(API_URL, headers=headers, json=payload,
                                   timeout=(CONNECT_TIMEOUT, READ_TIMEOUT),
                                   stream=True) as resp:
                    resp.raise_for_status()
                    
                    
                    for line in resp.iter_lines(decode_unicode=True):
                        # print(f'原始返回内容：{line}\n')
                        # print('*'*50)
                        if line.startswith("data: "):
                            chunk = line[6:]
                            if chunk == "[DONE]":
                                break
                            try:
                                delta = json.loads(chunk)["choices"][0]["delta"].get("content", "")
                                print(delta, end="", flush=True)
                                reply_chunks.append(delta)
                            except Exception:
                                continue
                assistant_content = "".join(reply_chunks)
                print("\n")          # 流式结束换行
                break                # 成功则跳出重试循环
            except Exception as e:
                if retry == MAX_RETRIES:
                    print(f"\n❌ 已达最大重试次数，跳过本轮。")
                    messages.pop()   # 去掉刚才的用户消息
                    assistant_content = None
                    break
                print(f"⏳ 请求异常（第{retry+1}/{MAX_RETRIES+1}次），1 秒后重试…")
                time.sleep(1)
        if assistant_content is None:
            continue

        # -------------------------- 4. 收尾 --------------------------
        messages.append({"role": "assistant", "content": assistant_content})

        # 历史回顾
        print("📜 历史对话回顾：")
        print("-" * 30)
        for msg in messages:
            if msg["role"] == "user":
                print(f"你：{msg['content']}")
            elif msg["role"] == "assistant":
                print(f"助：{msg['content']}    ")
        print("-" * 30 + "\n")

        # Token 消耗（流式接口同样返回 usage，在最后一个 chunk 前）
        # 这里简单估算，如需精确可把 resp.text 拼起来再解析
        print("📊 本次对话完成，Token 消耗请略估（流式未回显精确值）\n")

# -------------------------- 启动 --------------------------
if __name__ == "__main__":
    qianfan_multi_round_chat()