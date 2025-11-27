# 目标：学会由 LLM 决定 "何时调用函数"
tools = [
    {
        "type": "function",
        "function": {
            "name": "get_weather",
            "description": "获取天气",
            "parameters": {...} 
        }
    }
]

# 在 API 调用时传入 tools 参数
# 检查 response.choices[0].message.tool_calls 是否存在
# 如果存在 -> 暂停输出 -> 运行 Python 函数 -> 把结果塞回 history -> 再次调用 LLM