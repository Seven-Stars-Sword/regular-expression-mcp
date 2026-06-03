# 正则表达式MCP服务器

## 项目简介
本项目提供基于[Model Context Protocol (MCP)](https://github.com/modelcontextprotocol/spec)的正则表达式处理服务，支持以下核心功能：
- 中文字符匹配 `\u4e00-\u9fa5`
- 邮箱/URL/IP地址验证
- HTML标签解析
- 日期时间格式转换
- 车牌号/身份证号校验

## 可用工具
### 正则生成工具
- `get_chinese_regex`：生成中文字符匹配模式
- `get_email_regex`：生成邮箱验证模式
- `get_url_regex`：生成URL匹配模式
- `get_ip_regex`：生成IP地址匹配模式
- `get_absolute_path_regex` : 生成绝对路径匹配模式
- `get_relative_path_regex` : 获取相对路径匹配模式
- `get_ml_phone_regex` : 生成手机号匹配模式
- `get_ml_tel_regex` : 生成电话号码匹配模式
- `get_car_license_regex`：生成车牌号匹配模式
- `get_id_card_regex`：生成身份证号匹配模式
- `get_date_regex`：生成日期匹配模式
- `get_timestamp_regex` : 生成时间戳匹配模式
- `get_html_tag_regex`：生成HTML标签匹配模式
- `get_html_content_regex` : 生成HTML内容匹配模式

### 执行工具
- `regex_execute`：执行正则匹配/替换/分割操作
- `regex_execute_for_file`：处理文件内容的正则操作
- `escape`：对特殊字符进行转义处理

### 时间转换工具
- `convert_timestamp_to_datetime`：时间戳转日期
- `convert_datetime_to_timestamp`：日期转时间戳
- `get_now_timestamp` ：获取当前时间戳

## 模板与资源
- **中文正则指南**：提供完整的正则表达式教学文档（见[regex_zh.md](src/regular_expression_mcp/resources/regex_zh.md)）
- **提示词模板**：支持生成正则表达式提示模板
  - `write_regex_prompt`：生成正则编写模板
  - `summarize_regex_prompt`：生成正则解析模板
  - `generate_regex_prompt`：生成正则生成模板
- **资源**： 提供正则表达式指南内容
  - `get_regex_illustrations` : 获取正则表达式指南内容的向导
  - `get_regex_illustrations_toc` : 获取正则表达式指南内容的目录
  - `get_regex_illustrations_by_title` : 根据标题获取正则表达式指南的章节内容
  - `get_version` : 获取mcp的版本信息

## 安装指南
1. 首先克隆项目
2. 然后运行以下命令安装依赖
- 通过 pip 安装
```bash
# 安装Python依赖
pip install -e 项目路径
```
- 通过 uv 安装
```bash
# 先生成dist文件夹
uv build
# 进入项目文件夹
cd path/to/server
# 安装依赖
uv pip install .\dist\regular_expression_mcp-0.1.0-py3-none-any.whl
```

## 配置说明
在你的 Claude/Lingma/Cline/Copilot/Cursor 配置文件中添加配置：
### 使用 uv 启动MCP服务器（推荐）
使用 uv 时可以直接运行regular-expression-mcp
```json
{
  "mcpServers": {
    "regular-expression-mcp-uv": {
      "command": "regular-expression-mcp"
    }
  }
}
```
或者你也可以使用 uv run regular-expression-mcp 命令来启动MCP服务器
  
### 使用python启动MCP服务器
```json
{
  "mcpServers": {
    "regular-expression-mcp": {
      "command": "python",
      "args": [
        "-m",
        "regular_expression_mcp"
      ]
    }
  }
}
```

### 其他启动方法
可以通过python或者uv来运行server.py来启动MCP服务器，注意： server.py要使用绝对路径

## 调试指南
您可以使用 MCP 检查器来调试服务器。对于 python 或 uv 或 uvx 安装：
```bash
# 使用python
npx @modelcontextprotocol/inspector python -m regular_expression_mcp
```

```bash
# 使用uv
npx @modelcontextprotocol/inspector uv run regular-expression-mcp
# 或者省略 uv run 命令
npx @modelcontextprotocol/inspector regular-expression-mcp
```

```bash
# 使用uvx
npx @modelcontextprotocol/inspector uvx regular-expression-mcp
```
如果您已将包安装在特定目录中或正在开发该包：
```bash
cd path/to/servers/src/regular-expression-mcp
npx @modelcontextprotocol/inspector uv run regular-expression-mcp
```
或者进入项目，直接使用fastmcp
```bash
fastmcp dev server.py
```
## 许可证
本项目采用 [MIT License](LICENSE) 开源协议