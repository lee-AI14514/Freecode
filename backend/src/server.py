from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import asyncio
from datetime import datetime
from typing import Dict, List
from src import helpers
import json
import os
import traceback

app = FastAPI()

# 允许跨域
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:8080", "http://127.0.0.1:8080"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------ 读取/写入 model.json 配置 ------------------
MODEL_CONFIG_FILE  = f"{helpers.project_dir}\\model.json"
AGENTS_CONFIG_FILE = f"{helpers.project_dir}\\agents.json"

def load_model_config():
    if not os.path.exists(MODEL_CONFIG_FILE):
        default_config = {}
        with open(MODEL_CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(default_config, f, indent=4)
        return default_config
    try:
        with open(MODEL_CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"读取 {MODEL_CONFIG_FILE} 失败: {e}")
        return {}

def save_model_config(config: dict):
    try:
        with open(MODEL_CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"写入 {MODEL_CONFIG_FILE} 失败: {e}")
        return False

# ------------------ 读取/写入 agents.json 配置 ------------------
def load_agents_config():
    if not os.path.exists(AGENTS_CONFIG_FILE):
        default_config = {}
        with open(AGENTS_CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(default_config, f, indent=4, ensure_ascii=False)
        return default_config
    try:
        with open(AGENTS_CONFIG_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"读取 {AGENTS_CONFIG_FILE} 失败: {e}")
        return {}

def save_agents_config(config) -> bool:
    try:
        with open(AGENTS_CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"写入 {AGENTS_CONFIG_FILE} 失败: {e}")
        return False

# ------------------ 读取/写入 conversation.json ------------------
CONVERSATION_FILE = f"{helpers.project_dir}\\conversation.json"
LAST_CHAT = "main"

def load_conversations():
    if not os.path.exists(CONVERSATION_FILE):
        return {}
    try:
        with open(CONVERSATION_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except Exception as e:
        print(f"读取 {CONVERSATION_FILE} 失败: {e}")
        return {}

def save_conversations(data: dict) -> bool:
    """将完整 conversation.json 写回磁盘"""
    try:
        with open(CONVERSATION_FILE, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=4, ensure_ascii=False)
        return True
    except Exception as e:
        print(f"写入 {CONVERSATION_FILE} 失败: {e}")
        return False

# ------------------ WebSocket 消息处理器 ------------------
async def handle_list_conversations(websocket: WebSocket):
    data = load_conversations()
    conversations = [{"id": key, "title": key, "date": "10:28"} for key in data.keys()]
    await websocket.send_text(json.dumps({"type": "conversations_list", "data": conversations}))

async def handle_get_messages(websocket: WebSocket, conv_id: str):
    data = load_conversations()
    conv = data.get(conv_id, {}).get('chat')
    messages = []
    if conv:
        if isinstance(conv, list):
            messages = conv
        elif isinstance(conv, dict) and "messages" in conv:
            messages = conv["messages"]
    await websocket.send_text(json.dumps({"type": "messages", "conv_id": conv_id, "data": messages}))

async def handle_model_list(websocket: WebSocket):
    config = load_model_config()
    await websocket.send_text(json.dumps({"type": "ModelList", "data": config}))

async def handle_model_set(websocket: WebSocket, data: dict):
    if not isinstance(data, dict):
        await websocket.send_text(json.dumps({"type": "ModelSet", "success": False, "message": "data 必须是 JSON 对象"}))
        return
    success = save_model_config(data)
    if success:
        helpers.reload_config()
    await websocket.send_text(json.dumps({
        "type": "ModelSet",
        "success": success,
        "message": "配置已保存" if success else "保存失败"
    }))

async def handle_get_agents_config(websocket: WebSocket):
    config = load_agents_config()
    await websocket.send_text(json.dumps({"type": "AgentsConfig", "data": config}))

async def handle_save_agents_config(websocket: WebSocket, data):
    if not isinstance(data, (dict, list)):
        await websocket.send_text(json.dumps({
            "type": "SaveAgentsConfig",
            "success": False,
            "message": "data 必须是 JSON 对象或数组"
        }))
        return
    success = save_agents_config(data)
    await websocket.send_text(json.dumps({
        "type": "SaveAgentsConfig",
        "success": success,
        "message": "Agents 配置已保存" if success else "保存失败"
    }))

# ── 新增：获取完整 conversation.json ──
async def handle_get_conversation_json(websocket: WebSocket):
    """把完整的 conversation.json 发回前端"""
    data = load_conversations()
    await websocket.send_text(json.dumps({"type": "ConversationJson", "data": data}))

# ── 新增：覆盖写入完整 conversation.json ──
async def handle_set_conversation(websocket: WebSocket, data):
    """接收前端发来的完整 conversation dict，写入磁盘"""
    if not isinstance(data, dict):
        await websocket.send_text(json.dumps({
            "type": "SetConversationResult",
            "success": False,
            "message": "data 必须是 JSON 对象"
        }))
        return
    success = save_conversations(data)
    await websocket.send_text(json.dumps({
        "type": "SetConversationResult",
        "success": success,
        "message": "对话配置已保存" if success else "保存失败"
    }))

# ------------------ 连接管理 ------------------
class ConnectionManager:
    def __init__(self):
        self.active_connections: Dict[str, WebSocket] = {}
        self.counter = 0

    async def connect(self, websocket: WebSocket) -> str:
        await websocket.accept()
        self.counter += 1
        client_id = f"user_{self.counter}"
        self.active_connections[client_id] = websocket
        print(f"客户端 {client_id} 已连接，当前连接数: {len(self.active_connections)}")
        return client_id

    def disconnect(self, client_id: str):
        if client_id in self.active_connections:
            del self.active_connections[client_id]
            print(f"客户端 {client_id} 已断开，当前连接数: {len(self.active_connections)}")

    async def send_message(self, message: str, client_id: str):
        if client_id in self.active_connections:
            await self.active_connections[client_id].send_text(message)

manager = ConnectionManager()

async def generate_ai_reply(user_message: str, client_id: str):
    global LAST_CHAT
    print("当前对话:" + LAST_CHAT)
    data = load_conversations()
    chat = data.get(LAST_CHAT, {}).get('chat')
    chat = [{"role": "assistant", "content": "你好！我是FreeCode，有什么可以帮你的吗？"}] if chat is None else chat
    chat.append({"role": "user", "content": user_message})
    message = [{"role": "system", "content": helpers.GetSystemPrompt()}]
    message.extend(chat)
    helpers.SetAgentName(data.get(LAST_CHAT, {}).get('agent'))

    answer = helpers.askmodel(message)
    lines = answer.splitlines()
    if lines and lines[0] == 'tool_use':
        lines.pop(0)
    answer = '\n'.join(lines)
    await manager.send_message(answer, client_id)

    while answer.partition("\n")[0] != "tool_use":
        commands_list = helpers.extract_commands(answer)
        if len(commands_list) == 0:
            break

        result = ""
        for command in commands_list:
            result += helpers.execute_command(command)

        if len(result) == 0:
            print("Error: Empty result!")

        await manager.send_message("返回: " + result, client_id)

        chat.append({"role": "assistant", "content": answer})
        chat.append({"role": "user", "content": result})

        message = [{"role": "system", "content": helpers.GetSystemPrompt()}]
        message.extend(chat)

        answer = helpers.askmodel(message)
        lines = answer.splitlines()
        if lines and lines[0] == 'tool_use':
            lines.pop(0)
        answer = '\n'.join(lines)
        await manager.send_message(answer, client_id)

    chat.append({"role": "assistant", "content": answer})

    data[LAST_CHAT]['chat'] = chat
    with open(CONVERSATION_FILE, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4)

# ------------------ WebSocket 主入口 ------------------
@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    global LAST_CHAT
    client_id = await manager.connect(websocket)

    try:
        while True:
            raw_data = await websocket.receive_text()
            print(f"收到来自 {client_id} 的原始消息: {raw_data}")

            try:
                msg    = json.loads(raw_data)
                action = msg.get("action") if isinstance(msg, dict) else None
            except json.JSONDecodeError:
                msg    = None
                action = None

            if action == "list_conversations":
                await handle_list_conversations(websocket)

            elif action == "get_messages":
                LAST_CHAT = msg.get("conv_id", LAST_CHAT)
                print("更新！" + LAST_CHAT)
                conv_id = msg.get("conv_id")
                if conv_id:
                    await handle_get_messages(websocket, conv_id)
                else:
                    await websocket.send_text(json.dumps({"error": "缺少 conv_id"}))

            elif action == "ModelList":
                await handle_model_list(websocket)

            elif action == "ModelSet":
                await handle_model_set(websocket, msg.get("data", {}))

            elif action == "GetAgentsConfig":
                await handle_get_agents_config(websocket)

            elif action == "SaveAgentsConfig":
                await handle_save_agents_config(websocket, msg.get("data", {}))

            # ── 新增两个路由 ──
            elif action == "GetConversationJson":
                await handle_get_conversation_json(websocket)

            elif action == "SetConversation":
                await handle_set_conversation(websocket, msg.get("data", {}))

            else:
                # 默认：聊天消息
                text = msg.get("text", raw_data) if isinstance(msg, dict) else raw_data
                await generate_ai_reply(text, client_id)

    except WebSocketDisconnect:
        manager.disconnect(client_id)
    except Exception as e:
        print(f"WebSocket 错误: {e}")
        traceback.print_exc()
        manager.disconnect(client_id)

# 健康检查
@app.get("/health")
async def health_check():
    return {"status": "ok", "connections": len(manager.active_connections)}

def main():
    uvicorn.run(
        "server:app",
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    )

if __name__ == "__main__":
    main()
