from src import helpers
import json

data = {}
with open(str(helpers.project_dir) + '\conversation.json', 'r', encoding='utf-8') as file:
    data = json.load(file)

# Initialize chat with system prompt
chat = []
name = input('请输入对话名称：')
chat = (data.get(name) or {}).get('chat') or [{"role":"assistant", "content":"你好！我是FreeCode，有什么可以帮你的吗？"}]

agent = (data.get(name) or {}).get('agent') or 'main'

print(helpers.PrintChat(chat), end=('\n' if chat else ''))
helpers.SetAgentName(agent)

try:
    while True:
        # Get user input
        user_input = input(">>> ")
        chat.append({"role": "user", "content": user_input})

        message = [{"role" : "system", "content" : helpers.GetSystemPrompt()}]
        message.extend(chat)

        # Get response from model
        answer = helpers.askmodel(message)
        print(answer)

        # Process tool use responses
        while answer.partition("\n")[0] != "tool_use":
            commands_list = helpers.extract_commands(answer)

            if len(commands_list) == 0:
                break

            # Execute commands
            result = ""
            for command in commands_list:
                result += helpers.execute_command(command)

            if len(result) == 0:
                print("Error: Empty result!")

            print("返回: " + result)

            # Update chat history
            chat.append({"role": "assistant", "content": answer})
            chat.append({"role": "user", "content": result})

            message = [{"role" : "system", "content" : helpers.GetSystemPrompt()}]
            message.extend(chat)

            # Get next response
            answer = helpers.askmodel(message)
            print(answer)

        # Add final answer to chat
        chat.append({"role": "assistant", "content": answer})
except KeyboardInterrupt:
    data[name] = {'agent':agent, 'chat':chat}
    with open(str(helpers.project_dir) + '\conversation.json', 'w', encoding='utf-8') as file:
        json.dump(data, file, indent=1)