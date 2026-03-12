import os
import dotenv
import subprocess
from fastmcp import FastMCP
import asyncio
import litellm
from litellm import completion

mcp_server = FastMCP("terminal_server")

ALLOWED_COMMANDS = [
    "dir",  # list files
    "echo",  # print text
    "whoami",  # current user
    "ping",  # test connection
    "cd",  # change/show directory
    "cat",  # show file contents (Windows cat)
    "systeminfo",  # system information
    "tasklist",  # running processes (safe, read only)
    "date",  # current date
    "time",  # current time
]


@mcp_server.tool()  # ← this decorator says "register this as an MCP tool"
def run_command(command: str) -> str:
    """Runs a terminal command safely"""
    # cmd = command.split()[0]   "dir" — just for checking and subprocess.run(command, ...)  ✅ runs "dir C:\Users\..\Documents" is correct! it lists that specific folder
    cmd = command.split()[0]
    if cmd not in ALLOWED_COMMANDS:
        return f"Command not allowed: {cmd}"
    result = subprocess.run(
        command, shell=True, capture_output=True, text=True, timeout=10
    )
    return result.stdout


if __name__ == "__main__":
    mcp_server.run(transport="streamable-http", host="localhost", port=8000)

# dotenv.load_dotenv()
# litellm.api_key = os.getenv("OPENAI_API_KEY")

# response = completion(
#     model="gpt-3.5-turbo", messages=[{"role": "user", "content": "Hello, how are you?"}]
# )

# print(response)
