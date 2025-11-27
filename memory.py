# 目标：学会手动维护 messages 列表，并存入 JSON
import json

history = [] # 这就是内存中的 "Memory"

def save_memory():
    with open("chat_history.json", "w") as f:
        json.dump(history, f) # 这就是 "持久化"

def chat(user_input):
    history.append({"role": "user", "content": user_input})
    # ... 调用 API，把 history 整个传给 LLM ...
    # ... 获取回答 answer ...
    history.append({"role": "assistant", "content": answer})
    save_memory()