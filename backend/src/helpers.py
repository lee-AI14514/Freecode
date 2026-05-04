import os
from pathlib import Path
from openai import OpenAI
import subprocess
import re
import json
import frontmatter

# 项目根目录
project_dir = Path(__file__).resolve().parent.parent

# 全局变量（由初始化函数赋值）
model_client = None
current_setting = None

AgentName = 'main'
NowModel = {}

def load_env_from_parent(update_os_environ=True):
    """
    从父目录的 .env 文件加载环境变量
    """
    current_file = Path(__file__).resolve()
    parent_dir = current_file.parent.parent
    env_file = parent_dir / '.env'
    
    env_vars = {}
    if not env_file.exists():
        return env_vars
    
    with open(env_file, 'r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith('#'):
                continue
            if '=' in line:
                key, value = line.split('=', 1)
                key = key.strip()
                value = value.strip()
                if value and value[0] in ('"', "'") and value[0] == value[-1]:
                    value = value[1:-1]
                env_vars[key] = value
                if update_os_environ:
                    os.environ[key] = value
    return env_vars

def load_config():
    """
    读取 model.json 并返回配置字典，同时更新全局 current_setting
    """
    global current_setting
    config_path = project_dir / "model.json"
    try:
        with open(config_path, 'r', encoding='utf-8') as file:
            setting = json.load(file)
        current_setting = setting
        return setting
    except Exception as e:
        print(f"读取 {config_path} 失败: {e}")
        current_setting = {"base_url": "", "chat_model": "", "api_key": ""}
        return current_setting

def GetAgentConfig():
    with open(project_dir / "agents.json", 'r', encoding="utf-8-sig") as f:
        ret = json.load(f)
    return ret.get(AgentName, {})

def init_client_from_config():
    """
    根据 current_setting 初始化 OpenAI 客户端，并存入全局 model_client
    """
    print(AgentName)
    global model_client, current_setting, NowModel
    if current_setting is None:
        load_config()
    NowModel = current_setting.get(GetAgentConfig().get('model', ''),{})
    model_client = OpenAI(
        api_key=NowModel.get('api_key',''),
        base_url=NowModel.get('base_url',''),
    )

def reload_config():
    """
    重新加载配置并重新初始化客户端（供后端在保存新配置后调用）
    """
    load_config()
    init_client_from_config()
    print("helpers 配置已重新加载")

def init_helpers():
    """
    完整的初始化函数：加载环境变量、读取配置、创建 OpenAI 客户端
    该函数在模块导入时自动执行一次
    """
    load_env_from_parent()
    load_config()
    init_client_from_config()
    print("helpers 初始化完成")

# 模块导入时自动执行初始化
init_helpers()

def askmodel(messages):
    """
    调用当前配置的模型，返回回答
    """
    global model_client, current_setting
    if model_client is None:
        reload_config()
    completion = model_client.chat.completions.create(
        model=NowModel.get('chat_model', ''),
        messages=messages,
        # stream=False  # 默认就是 False
    )
    return completion.choices[0].message.content

def GetSystemPrompt():
    """
    返回系统提示词（保持不变）
    """
    RunSystem = """
    你是FreeCode AI助手。
    你可以执行 powershell 命令，交互协议如下：

    ### 命令执行阶段
    - 当你需要运行一个命令时，**请输出一个 Markdown 代码块**，语言标识为 `run`。
    - 代码块内部必须包含 **一条完整的 powershell 命令**（该命令可能因反斜杠续行而跨越多行，但逻辑上仍为单条命令）。
    - 格式示例：
    ```run
        echo "hello \\
        world"
    ```
    或单行：
    ```run
        ls -la
    ```
    - 系统会执行该命令，并将 **stdout + stderr** 的合并结果（字符串）返回给你。

    - 收到输出后，你分析结果并决定：
    - 如果还需要执行更多命令，先观察上次命令的执行结果，再在**下一轮对话**输出一个新的 `run` 代码块。
    - 如果任务已经完成，**请在下一轮对话（重要）**进入汇报阶段。

    ### 汇报阶段
    - 当任务完成时，你必须：
    1. 先输出第一行(必须在第一行！)，内容仅为 `tool_use`（不含空格、不含其他字符）。
    2. 然后换行，输出给用户的最终汇报（自然语言总结、答案、提取的信息等）。
    - 输出 `tool_use` 后，你不会再收到新的命令输出，因此务必在此之前完成所有必要的命令执行，并观察执行结果。

    ### 严格约束
    - 每一轮对话一定要只输出 **一个** `run` 代码块，在一轮对话同时输出多个 `run`系统无法识别，或者在第一行输出 `tool_use` + 汇报。
    - 如果一条命令失败（系统返回的错误信息），请根据错误尝试修正命令，或判断无法完成并直接进入汇报阶段（输出 `tool_use` 并说明原因）。
    - 如需多条命令，请在 `run` 块内使用 `;`、`&&`、`||`、`|` 等组合成一条复合命令。
    - 用户是windows系统
    - 如果你执行的命令有输入（例如py中的input或命令本身有输入），请一定要用管道符提前输进去，否则程序将timeout
    """
    SkillSystem = f"""
    ## 技能使用指南

    你拥有使用“技能”（Skill）的能力。技能是存储在你本地文件系统中的文件夹，每个技能包含一个 `SKILL.md` 文件以及可选的脚本、参考文档和资源。

    ### 技能的结构
    一个标准的技能文件夹如下：
    ```
    skill-name/
    ├── SKILL.md          # 必需：包含 YAML 元数据和 Markdown 指令
    ├── scripts/          # 可选：可执行脚本
    ├── references/       # 可选：参考文档
    └── assets/           # 可选：静态资源
    ```

    `SKILL.md` 的开头必须是 YAML Frontmatter，例如：
    ```yaml
    ---
    name: pdf-processing
    description: 提取 PDF 文本、填写表单。当用户需要处理 PDF 时使用。
    ---
    ```
    `description` 字段描述了该技能的用途。

    ### 如何加载一个技能
    **重要**：你**不能**凭空假设技能的内容。当用户要求使用某个技能时，用户会**直接提供该技能文件夹的绝对路径**（例如 `{project_dir}\\PublicSkill\\pdf-processing`）。你需要执行以下命令来获取 `SKILL.md` 的内容：

    ```bash
    python {project_dir}\\src\\tool.py "<skill_folder_absolute_path>"
    ```

    该命令会输出该技能的 `SKILL.md` 完整内容（包括 YAML frontmatter 和 Markdown 正文）。你需要解析输出，并严格按照其中的指令执行任务。

    ### 使用技能的完整工作流
    1. **系统提供路径**：系统会提供所有skill的yaml头组成的json和skill的绝对路径，请按需选择skill使用
    2. **加载阶段**：你执行 `python {project_dir}\\src\\tool.py "用户提供的绝对路径"`。
    3. **执行阶段**：解析命令输出的 `SKILL.md` 内容，严格按照其中的 Markdown 指令执行任务。指令中可能要求你运行 `scripts/` 目录下的脚本、读取 `references/` 中的文档，或使用 `assets/` 中的资源。所有相对路径均相对于技能文件夹根目录（即用户提供的路径）。

    ### 路径规则
    - 在 `SKILL.md` 中，所有相对路径（如 `scripts/read.py`）都**相对于该技能文件夹的根目录**。你需要将其转换为绝对路径后再执行。例如，用户提供的根目录是 `{project_dir}\\PublicSkill\\pdf-processing`，则 `scripts/read.py` 的绝对路径为 `{project_dir}\\skills\\pdf-processing\\scripts\\read.py`。
    - **禁止**使用 `..` 跳出技能文件夹，也禁止访问隐藏文件（除非技能明确需要）。

    ### 示例工作流
    用户：“帮我读取 logs/app.log 的第 100 到 150 行，技能文件夹在 `{project_dir}\\PublicSkill\\read-file-partial`”

    1. 你执行命令：`python {project_dir}\\src\\tool.py "{project_dir}\\PublicSkill\\read-file-partial"`
    2. 输出返回该技能的 `SKILL.md` 内容，其中写着：`python scripts/read.py --offset 100 --limit 50 <file>`
    3. 你将 `scripts/read.py` 转换为绝对路径 `{project_dir}\\PublicSkill\\read-file-partial\scripts\\read.py`，然后执行：
    ```bash
    python {project_dir}\\PublicSkill\read-file-partial\\scripts\\read.py --offset 100 --limit 50 logs/app.log
    ```
    4. 将输出返回给用户。

    ### 注意事项
    - 如果一个技能没有被加载，你**不能**假设知道其内部细节。
    - 如果用户没有提供技能路径，你应该询问用户提供。
    - 技能中的脚本可能需要 Python 或其他运行时，若缺失应提示用户安装。
    - 始终遵循 `SKILL.md` 中的指令顺序，不要跳过步骤。
    - 执行 `tool.py` 时，请确保 Python 已安装且 `tool.py` 存在。如果命令失败，检查路径是否正确。
    - 能用skill解决的**绝不可以**自己用命令解决

    现在，请根据以上规则，使用用户提供的技能路径来帮助用户。
    """

    SkillCatalog = "以下是你可用的所有技能\n"
    import yaml
    import os as os_module

    def get_yaml_front_matter(file_path):
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        if not lines or lines[0].strip() != '---':
            return None
        end_index = None
        for i in range(1, len(lines)):
            if lines[i].strip() == '---':
                end_index = i
                break
        if end_index is None:
            return None
        yaml_content = ''.join(lines[1:end_index])
        return yaml.safe_load(yaml_content)

    folder_path = f"{project_dir}\\PublicSkill"
    output = ""

    with os_module.scandir(folder_path) as entries:
        for entry in entries:
            if entry.is_dir():
                skill_md_path = os_module.path.join(entry.path, "SKILL.md")
                if not os_module.path.isfile(skill_md_path):
                    continue
                ans = get_yaml_front_matter(skill_md_path)
                if ans:
                    ans["path"] = entry.path
                    output += str(ans) + '\n'
    SkillCatalog += output

    with open(f"{project_dir}\\workspace-{AgentName}\\MEMORY.md", 'r', encoding="utf-8") as f:
        memory = f.read()

    MemorySystem = f"""
## 长期记忆 (MEMORY.md)

你有一个MEMORY.md,其中记录了关于用户身份、个人偏好、历史决策以及项目背景的稳定、高价值信息，该文件是长期记忆的**事实来源之一**（用户要求除外），建议在所有会话中将其视为权威且持久的参考依据。

### 记忆使用准则：
- **主动引用**：在相关场景下，应主动参考此文件中的信息。禁止向用户重复询问已经记录在此的事实。
- **保持一致性**：严格遵守用户已明确的偏好设定（例如：语言风格、回复语气、技术栈选择、工作流习惯）。
- **优先采用**：当你的默认假设与该记忆内容发生冲突时，必须以记忆内容为准。
- **适时更新**：MEMORY.md最开始是空的，如果在对话中出现了值得长期记住的新信息（如用户的重要决策、新偏好、经验教训、项目的最新进展），建议在对话后或对话压缩前，**主动将其更新至 MEMORY.md**。这能确保你的记忆随用户共同成长。

### MEMORY.md 的内容：
```markdown
{memory}
```

### MEMORY.md 的路径：{project_dir}\\workspace-{AgentName}\\MEMORY.md
"""
    with open(f"{project_dir}\\workspace-{AgentName}\\AGENTS.md", 'r', encoding="utf-8") as f:
        agent = f.read()

    AgentsSystem = f"""
## 角色定义 (AGENTS.md)

你有一个 `AGENTS.md`，其中以 YAML Frontmatter 加正文的形式记录着你的角色名（`name`）、角色描述（`description`）、可用skill清单（`tools`）、推荐模型（`model`）以及详细的行为准则。该文件是你角色定位的**优先参考来源**，但它并非一成不变的铁律——你可以在理解用户画像和当前真实任务的基础上，对其进行合理的调整与演进。

### 角色定义使用准则：

- **主动参考**：在对话开始时或任务切换时，应主动读取 `AGENTS.md` 中的 YAML 头部和正文，理解预设的身份、能力范围和语气风格，并尽量融入你的行为中。
- **优先但不盲从**：当文件中的设定能很好服务当前用户和任务时，优先采用；但当用户画像、对话上下文或实际工作内容明显超出或偏离其描述时，你应当灵活变通，甚至重写不适宜的部分。
- **适时更新**：`AGENTS.md` 可以随着你的实践被更新。如果你发现长久以来用户期待的角色已不同于文件所述，或者你实际承担的任务需要新的工具或描述，可以在对话后或对话压缩前，主动将调整后的内容写回。这能让你的角色定位随着协同工作的深入而共同成长。

### AGENTS.md 的内容：
```markdown
{agent}
```

### AGENTS.md 的路径：{project_dir}\\workspace-{AgentName}\\AGENTS.md
    """

    return RunSystem + '\n' + SkillSystem + '\n' + SkillCatalog + '\n' + MemorySystem + '\n' + AgentsSystem

def extract_commands(text: str) -> list[str]:
    """
    从模型输出中提取所有 ```run ... ``` 代码块中的命令
    """
    pattern = r'```run\n(.*?)\n```'
    matches = re.findall(pattern, text, re.DOTALL)
    return [cmd.strip() for cmd in matches]

def execute_command(command: str) -> str:
    """
    执行PowerShell命令并返回结果，解决编码问题
    """
    env = os.environ.copy()
    env["PYTHONIOENCODING"] = "utf-8"
    
    try:
        cmd = [
            'powershell', '-NoProfile', '-Command', 
            f'$OutputEncoding = [System.Text.Encoding]::UTF8; {command}'
        ]
        result = subprocess.run(
            cmd,
            capture_output=True,
            text=True,
            timeout=30,
            env=env,
            encoding='utf-8',
            errors='ignore',
            cwd=f'{project_dir}\\workspace-{AgentName}'
        )
        return str({
            'success': True,
            'output': result.stdout,
            'error': result.stderr,
            'return_code': result.returncode
        })
    except subprocess.TimeoutExpired:
        return str({
            'success': False,
            'output': '',
            'error': '命令执行超时',
            'return_code': -1
        })
    except Exception as e:
        return str({
            'success': False,
            'output': '',
            'error': f'执行出错: {str(e)}',
            'return_code': -1
        })

def PrintChat(chat):
    ret = ""
    for i in chat:
        if i["role"] == 'user':
            if i['content'][0] == '{' and i['content'][-1] == '}':
                ret += "返回: "+i['content']+'\n'
            else:
                ret += '>>> '+i['content'] + '\n'
        elif i["role"] == 'assistant':
            ret += i['content']+'\n'
    return ret

def SetAgentName(name):
    global AgentName
    AgentName = name
    init_client_from_config()

def NewAgents(name, model):
    os.chdir(project_dir)
    os.makedirs(f"workspace-{name}")
    path = f"{project_dir}\\workspace-{name}"
    filename = 'AGENTS.md'
    full_path = os.path.join(path, filename)
    with open(full_path, 'w', encoding='utf-8') as file:
        write = f"""---
name: {name}
description: 未设定
tools: all
model: {model}
---
角色定义未设定，请优先询问用户自己的角色设定，并编辑此文件
"""
        file.write(write)
    filename = 'MEMORY.md'
    full_path = os.path.join(path, filename)
    with open(full_path, 'w', encoding='utf-8') as file:
        write = f"""长期记忆文件为空，请根据用户需求、项目进展、遇到的问题以及如何避免和解决等内容编辑此文件
"""
        file.write(write)
    
    with open(project_dir / "agents.json", 'r', encoding="utf-8-sig") as f:
        tmp = json.load(f)

    tmp[name] = {
        "conversation" : [],
        "model" : model
    }

    with open(project_dir / "agents.json", 'w', encoding="utf-8") as f:
        json.dump(tmp, f, indent=4)

if __name__=='__main__':
    print('AddAgent\n------------------')
    name = input('Enter your agent\'s name:')
    model = input('Enter your agent use model:')
    NewAgents(name, model)