# 目标：学会流式处理 API 返回的 chunks
import openai

client = openai.OpenAI(api_key="...")#创建客户端实例，需要填入API，实际开发一般从环境变量读取

response = client.chat.completions.create(#发起聊天补全请求调用大模型生成回复
    model="gpt-3.5-turbo",#指定要使用的模型
    messages=[{"role": "user", "content": "你好"}],#传递对话历史
    stream=True,  # 关键点：流式开启，api不会等全部生成后再返回，是返回一个generator生成器，随模型生成不断吐出chunks（数据块）
)

print("Bot: ", end="", flush=True)#打印Bot提示符表示下面为机器人回复，end=“”表示不换行紧接着打印，flush强制立即将缓存区内容输出，避免某些环境下文字先攒够一定数量在内存里才显示
for chunk in response:#遍历api返回的生成器
    content = chunk.choices[0].delta.content#获取当前数据块第一个选项；delta是增量即相比于上一次新增内容；content则会提取实际的文本内容
    if content:#检查提取到的内容不为空则打印
        print(content, end="", flush=True) # 核心：实时打印
print()