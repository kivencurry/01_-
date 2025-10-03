import json
import requests
import time
TIME_OUT = 30
MAX_TRIES = 3
def mul_round_chat():
    API_URL = "https://qianfan.baidubce.com/v2/chat/completions"# 已去空格
    API_KEY = "bce-v3/ALTAK-4IMWLk7PzJbQiS8b0mQGk/c9092ee46179182351ce6a770dd89edc82756b7a"
    MODEL_ID = "ernie-4.5-turbo-128k"
    headers = {
        'Content_Type':'application/json',
        'Authorization':f'Bearer {API_KEY}'
    }
    mess = [] # 记录历史对话
    message = {
            'role':'system',
            'content':'你是一个AI助理，请认真回答用户问题'
        }
    
    mess.append(message)
    while(True):
        q = input('请输入问题:').strip()
        if not q:
            print('输入问题不可以为空，请重新输入')
            continue
        elif q.lower() in ['exit','bye','再见']:
            break
        message = {
            'role':'user',
            'content':q
        }
        mess.append(message)
        payload = {
            'model':MODEL_ID,
            'stream':True,
            'messages':mess
        }
        reply_chunk = []
        for retry in range(MAX_TRIES+1):
            try:
                with requests.post(API_URL,headers=headers,json=payload,stream=True) as resp:
                    resp.raise_for_status()
                    for line in resp.iter_lines(decode_unicode=True):
                        if line.startswith('data: '):
                            chunk = line[6:]
                            if chunk == '[DONE]': 
                                break
                            try:
                                delta = json.loads(chunk)['choices'][0]['delta'].get('content','')
                                print(delta,end='',flush=True)
                                reply_chunk.append(delta)
                            except Exception:
                                continue
                    assists_reply = ''.join(reply_chunk)
                    print('\n')
                    break
            except Exception as e:
                if retry == MAX_TRIES:
                    print(f'\n 已经最大重试{MAX_TRIES}次')
                    mess.pop()
                    assists_reply = None
                    break
                print(f'请求异常，正在第{retry}/{MAX_TRIES}次，1s后重试')
                time.sleep(1)
        if assists_reply is None:
                continue
        mess.append({'role':'assistant','content':assists_reply})
        print('='*50)
        for m in mess:
            print(m)
if __name__ =='__main__':
    mul_round_chat()
                                