import requests
import json

# API URL 和 API Key

API_URL = "https://api.siliconflow.cn/v1/embeddings"
API_KEY = "sk-asuoigwfjoacuhwehjkbanwbuoutwkdlrxkegqwfnohtglzl"  # 替换为你的 API 密钥

# 请求头
headers = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

# 请求体
data = {
    "model": "BAAI/bge-large-zh-v1.5",  # 根据需求选择模型
    "input": "2025-10-20 09:11:45 ERROR Database connection failed at port 3306",  # 传入日志文本
    "encoding_format": "float",  # 返回格式
    # "dimensions": 1024,  # 如果使用 Qwen 系列模型，可以指定维度
}

# 发起 POST 请求
response = requests.post(API_URL, headers=headers, json=data)

# 检查是否请求成功
if response.status_code == 200:
    result = response.json()
    embedding = result['data'][0]['embedding']  # 获取嵌入向量
    print("Embedding:", embedding[:10])  # 打印前 10 个值
else:
    print(f"Error: {response.status_code}, {response.text}")
