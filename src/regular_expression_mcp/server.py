# -*- coding: utf-8 -*-
import json
import sys
from datetime import datetime
from pathlib import Path
from typing import Literal
from fastmcp import FastMCP
from .tools import regex_tools, regex_executions
from .utils.regex_executor import RegexFlag, RegexExecuteOption, RegexExecutor
from .prompts.regex_prompts import *
from .resources import toc, regex_resources
from urllib.parse import unquote

#  创建MCP实例
mcp = FastMCP('Regular Expression MCP',
              """
              这是一个帮助生成、总结分析、执行正则表达式的MCP Server
              The Regular Expression MCP is a tool for generation,summarization and execution of regex.
              """)

@mcp.prompt(name="write_regex", description="生成正则表达式的提示模板。")
def write_regex_prompt(subject: str, samples: list[str]=None, rules: list[str]=None, language: Literal['en','zh'] = 'zh'):
    """
    生成正则表达式的提示模板。

    参数:
    subject (str): 主题。
    samples (list[str]|None): 样例列表。
    rules (list[str]|None): 规则列表。
    language (str): 语言，可选值为'en'和'zh'。

    返回:
    str: 正则表达式提示模板
    """
    if language == 'en':
        return write_regex_prompt_en(subject, samples, rules)
    elif language == 'zh':
        return write_regex_prompt_zh(subject, samples, rules)
    else:
        raise ValueError(f'Invalid language: {language}')

@mcp.prompt(name="summarize_regex", description="生成正则表达式摘要的提示模板。")
def summarize_regex_prompt(regex: str, language: Literal['en','zh'] = 'zh'):
    """
    生成正则表达式摘要的提示模板。

    参数:
    regex (str): 正则表达式文本。
    language (str): 语言，可选值为'en'和'zh'。

    返回:
    str: 正则表达式摘要提示模板
    """
    if language == 'en':
        return summarize_regex_prompt_en(regex)
    elif language == 'zh':
        return summarize_regex_prompt_zh(regex)
    else:
        raise ValueError(f'Invalid language: {language}')

@mcp.prompt(name="generate_regex", description="生成从文本内容中提取指定内容的正则表达式的提示模板。")
def generate_regex_prompt(contents:list[str], descriptions: list[str], explain: bool = True, language: Literal['en','zh'] = 'zh'):
    """
    生成从文本内容中提取指定内容的正则表达式的提示模板。

    参数:
    contents (list[str]): 文本内容列表。
    descriptions (list[str]): 描述列表。
    explain (bool): 是否需要解释。
    language (str): 语言，可选值为'en'和'zh'。

    返回:
    str: 提取正则表达式提示模板
    """
    if language == 'en':
        return generate_regex_prompt_en(contents, descriptions, explain)
    elif language == 'zh':
        return generate_regex_prompt_zh(contents, descriptions, explain)
    else:
        raise ValueError(f'Invalid language: {language}')

@mcp.resource(uri="regex://illustrations", description="获取正则表达式内容的指南", mime_type="text/plain")
def get_regex_illustrations():
    """
    获取正则表达式内容的指南。

    返回:
    str: 正则表达式资源获取步骤。
    """
    return '''
    1. 获取正则表达式指南目录
    2. 根据目录获取正则表达式指南的章节内容
    '''

@mcp.resource(uri="regex://illustrations/toc", description="获取正则表达式指南目录", mime_type="application/json")
def get_regex_illustrations_toc():
    """
    获取正则表达式资源目录。

    返回:
    dict: 正则表达式资源目录。
    """
    titles = [item['title'] for item in toc if item['title'] != '目录']
    return json.dumps( titles, ensure_ascii=False)

@mcp.resource(uri="regex://{title}/illustrations", description="根据标题获取正则表达式指南的章节内容", mime_type="text/markdown")
def get_regex_illustrations_by_title(title: str):
    """
    获取正则表达式资源。

    参数:
    title (str): 资源标题。

    返回:
    str: 正则表达式指南的章节内容。
    """
    try:
        decoded_title = unquote(title)
        return regex_resources.get_regex_chapter_content(decoded_title)
    except ValueError as e:
        return f"{e} Please refer to regex://illustrations/toc for the correct chapter title."
    except Exception as e:
        return f"An error occurred: {e}"

@mcp.tool(name="get_chinese_regex", description="获取匹配中文字符的正则表达式模式。")
def get_chinese_regex(multiple=False, greedy=True, group=False):
    """
    获取匹配中文字符的正则表达式模式。

    参数:
    multiple (bool): 如果为True，则匹配多个中文字符；如果为False，则匹配单个中文字符。
    greedy (bool): 如果为True，则匹配尽可能多的中文字符；如果为False，则匹配尽可能少的中文字符。
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配中文字符的正则表达式模式。
    """
    return regex_tools.get_cn_char_regex(multiple, greedy, group)

@mcp.tool(name="get_email_regex", description="获取匹配邮箱的正则表达式模式。")
def get_email_regex(group=False):
    """
    获取匹配邮箱的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配邮箱的正则表达式模式。
    """
    return regex_tools.get_email_regex(group)

@mcp.tool(name="get_url_regex", description="获取匹配URL的正则表达式模式。")
def get_url_regex(group=False, protocols: list|None = None):
    """
    获取匹配URL的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。
    protocols (list|None): 可选参数，指定URL的协议，例如['http', 'https']。如果不指定，则匹配内置协议。

    返回:
    str: 匹配URL的正则表达式模式。
    """
    return regex_tools.get_url_regex(group, protocols)

@mcp.tool(name="get_ip_regex", description="获取匹配IP地址的正则表达式模式。")
def get_ip_regex(group=False):
    """
    获取匹配IP地址的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配IP地址的正则表达式模式。
    """
    return regex_tools.get_ip_regex(group)

@mcp.tool(name="get_absolute_path_regex", description="获取匹配绝对路径的正则表达式模式。")
def get_absolute_path_regex(group=False):
    """
    获取匹配绝对路径的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配绝对路径的正则表达式模式。
    """
    return regex_tools.get_absolute_path_regex(group)

@mcp.tool(name="get_relative_path_regex", description="获取匹配相对路径的正则表达式模式。")
def get_relative_path_regex(group=False):
    """
    获取匹配相对路径的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配相对路径的正则表达式模式。
    """
    return regex_tools.get_relative_path_regex(group)

@mcp.tool(name="get_ml_phone_regex", description="获取匹配中国大陆手机号的正则表达式模式。")
def get_ml_phone_regex(group=False):
    """
    获取匹配中国大陆手机号的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配中国大陆手机号的正则表达式模式。
    """
    return regex_tools.get_ml_phone_regex(group)

@mcp.tool(name="get_ml_tel_regex", description="获取匹配中国大陆固定电话的正则表达式模式。")
def get_ml_tel_regex(group=False):
    """
    获取匹配中国大陆固定电话的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配中国大陆固定电话的正则表达式模式。
    """
    return regex_tools.get_ml_tel_regex(group)

@mcp.tool(name="get_id_card_regex", description="获取匹配身份证号码的正则表达式模式。")
def get_id_card_regex(group=False):
    """
    获取匹配身份证号码的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配身份证号码的正则表达式模式。
    """
    return regex_tools.get_id_card_regex(group)

@mcp.tool(name="get_car_license_regex", description="获取匹配车辆车牌号的正则表达式模式。")
def get_car_license_regex(group=False):
    """
    获取匹配车辆车牌号的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配车辆车牌号的正则表达式模式。
    """
    return regex_tools.get_car_license_regex(group)

@mcp.tool(name="get_date_regex", description="获取匹配日期的正则表达式模式。")
def get_date_regex(group=False, extend_time=False):
    """
    获取匹配日期的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。
    extend_time (bool): 如果为True，则匹配包括时间在内的日期。

    返回:
    str: 匹配日期的正则表达式模式。
    """
    return regex_tools.get_date_regex(group, extend_time)

@mcp.tool(name="get_timestamp_regex", description="获取匹配时间戳的正则表达式模式。")
def get_timestamp_regex(level="s", group=False):
    """
    获取匹配时间戳的正则表达式模式。

    参数:
    level (str): 时间戳的精度级别，可选值为"s"（秒）、"ms"（毫秒）、"us"（微秒）。
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配时间戳的正则表达式模式。
    """
    return regex_tools.get_timestamp_regex(level, group)

@mcp.tool(name="get_html_tag_regex", description="获取匹配HTML标签的正则表达式模式。")
def get_html_tag_regex(tag: str=None, fuzzy=False, group=False):
    """
    获取匹配HTML标签的正则表达式模式。

    参数:
    tag (str): HTML标签的名称，例如"div"、"p"、"a"等。
    fuzzy (bool): 如果为True，则匹配任意HTML标签。
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配HTML标签的正则表达式模式。
    """
    return regex_tools.get_html_tag_regex(tag, fuzzy, group)

@mcp.tool(name="get_html_content_regex", description="获取匹配HTML内容（非标签）的正则表达式模式。")
def get_html_content_regex(group=False):
    """
    获取匹配HTML内容（非标签）的正则表达式模式。

    参数:
    group (bool): 如果为True，则将匹配结果分组，以便于后续处理。

    返回:
    str: 匹配HTML内容（非标签）的正则表达式模式。
    """
    return regex_tools.get_html_content_regex(group)

@mcp.tool(name="regex_execute", description="执行正则表达式匹配。")
def regex_execute(regex: str,
                  flags: RegexFlag|int,
                  execute_option: RegexExecuteOption|int,
                  text: str,
                  repl: str = None,
                  count: int = 0,
                  pos: int = 0,
                  endpos: int = sys.maxsize):
    """
    执行正则表达式匹配。

    参数:
        regex (str): 正则表达式模式。
        flags (RegexFlag|int): 匹配标志。
        execute_option (RegexExecuteOption|int): 正则表达式执行模式，可选值说明：
        0   # 全文搜索匹配（查找所有出现位置）
        1   # 从文本开头匹配（仅匹配起始位置）
        2   # 完全匹配（必须整个字符串符合模式）
        3   # 替换匹配内容（用指定字符串替换匹配项）
        4   # 移除匹配内容（删除匹配的文本片段）
        5   # 返回第一个匹配的起始索引
        6   # 统计匹配项的数量
        7   # 检查是否存在匹配项（返回布尔值）
        8   # 按匹配项分割文本（返回分割后的列表）
        9   # 查找所有匹配项（返回完整匹配列表）
        10  # 返回所有匹配的起始索引列表
        # fmt: on
        text (str): 待匹配的文本。
        repl (str): 替换字符串，如果指定了该参数，则执行替换操作。
        count (int): 最大替换/分割次数，默认0，即为全部。
        pos (int): 开始匹配的位置。
        endpos (int): 结束匹配的位置。

    例子:
        result = regex_execute(r"\d+", 0, 0, "text") # 全文搜索匹配所有数字
        result = regex_execute(r"\d+", 0, 1, "text") # 从文本开头匹配第一个数字
        result = regex_execute(r"\d+", 0, 2, "text") # 完全匹配整个文本是否为数字
        result = regex_execute(r"\d+", 0, 3, "text", "replacement") # 替换所有数字为"replacement"
        result = regex_execute(r"\d+", 0, 4, "text") # 移除所有数字
        result = regex_execute(r"\d+", 0, 6, "text") # 统计匹配项的数量
        result = regex_execute(r"\d+", 0, 7, "text") # 检查是否存在匹配项
        result = regex_execute(r"\d+", 0, 8, "text") # 按匹配项分割文本
        result = regex_execute(r"\d+", 0, 9, "text") # 查找所有匹配项
        result = regex_execute(r"\d+", 0, 10, "text") # 返回所有匹配的起始索引列表

    返回:
        str|int|list|bool|None: 匹配结果。
    """
    return regex_executions.execute(regex, flags, execute_option, text, repl, count, pos, endpos)

@mcp.tool(name="regex_execute_for_file", description="执行正则表达式匹配并保存结果到文件中。")
def regex_execute_for_file(regex: str,
                           flags: RegexFlag|int,
                           execute_option: RegexExecuteOption|int,
                           file_path: str,
                           save_path: str = None,
                           repl: str = None,
                           count: int = 0,
                           pos: int = 0,
                           endpos: int = sys.maxsize):
    """
    执行正则表达式匹配并保存结果到文件中。

    参数:
        regex (str): 正则表达式模式。
        flags (RegexFlag|int): 匹配标志。
        execute_option (RegexExecuteOption|int): 正则表达式执行模式，可选值说明：
        0   # 全文搜索匹配（查找所有出现位置）
        1   # 从文本开头匹配（仅匹配起始位置）
        2   # 完全匹配（必须整个字符串符合模式）
        3   # 替换匹配内容（用指定字符串替换匹配项）
        4   # 移除匹配内容（删除匹配的文本片段）
        5   # 返回第一个匹配的起始索引
        6   # 统计匹配项的数量
        7   # 检查是否存在匹配项（返回布尔值）
        8   # 按匹配项分割文本（返回分割后的列表）
        9   # 查找所有匹配项（返回完整匹配列表）
        10  # 返回所有匹配的起始索引列表
        # fmt: on
        file_path (str): 待匹配的文件路径。
        save_path (str): 保存结果的文件路径，如果未指定，则使用原文件路径。
        repl (str): 替换字符串，如果指定了该参数，则执行替换操作。
        count (int): 最大替换/分割次数，默认0，即为全部。
        pos (int): 开始匹配的位置。
        endpos (int): 结束匹配的位置。

    例子:
        result = regex_execute_for_file(r"\d+", 0, 0, "text.txt", "result.txt") # 全文搜索匹配所有数字
        result = regex_execute_for_file(r"\d+", 0, 1, "text.txt", "result.txt") # 从文本开头匹配第一个数字
        result = regex_execute_for_file(r"\d+", 0, 2, "text.txt", "result.txt") # 完全匹配整个文本是否为数字
        result = regex_execute_for_file(r"\d+", 0, 3, "text.txt", "result.txt", "replacement") # 替换所有数字为"replacement"
        result = regex_execute_for_file(r"\d+", 0, 4, "text.txt", "result.txt") # 移除所有数字
        result = regex_execute_for_file(r"\d+", 0, 6, "text.txt", "result.txt") # 统计所有数字的数量
        result = regex_execute_for_file(r"\d+", 0, 7, "text.txt", "result.txt") # 检查是否存在数字
        result = regex_execute_for_file(r"\d+", 0, 8, "text.txt", "result.txt") # 按数字分割文本
        result = regex_execute_for_file(r"\d+", 0, 9, "text.txt", "result.txt") # 查找所有数字
        result = regex_execute_for_file(r"\d+", 0, 10, "text.txt", "result.txt") # 返回所有数字的起始索引列表

    返回:
        str|int|list|bool|None: 匹配结果。
    """
    return regex_executions.execute_for_file(regex, flags, execute_option, file_path, save_path, repl, count, pos, endpos)

@mcp.tool(name="regex_multi_execute", description="一次性执行多个正则表达式匹配操作。")
def regex_multi_execute(executor: RegexExecutor,
                  context: str|Path,
                  save_path: str|Path = None) -> list[str|int|bool|list|tuple|None]:
    """
    一次性执行执行多个正则表达式匹配操作。
    1. 使用单个RegexExecutor实例管理多个正则表达式
    2. 通过RegexExecutor的regexes字段批量传入正则表达式
    3. 统一使用execute_option=指定模式
    4. 支持结果合并输出到单一文件

    参数:
        executor (RegexExecutor|Dict): 包含以下字段的字典或RegexExecutor实例：
            - regexes (List[str]): 正则表达式列表
            - repls (List[str]): 替换字符串列表
            - flags (int): 正则标志位
            - execute_option (RegexExecuteOption|int): 正则表达式执行模式，可选值说明：
                0   # 全文搜索匹配（查找所有出现位置）
                1   # 从文本开头匹配（仅匹配起始位置）
                2   # 完全匹配（必须整个字符串符合模式）
                3   # 替换匹配内容（用指定字符串替换匹配项）
                4   # 移除匹配内容（删除匹配的文本片段）
                5   # 返回第一个匹配的起始索引
                6   # 统计匹配项的数量
                7   # 检查是否存在匹配项（返回布尔值）
                8   # 按匹配项分割文本（返回分割后的列表）
                9   # 查找所有匹配项（返回完整匹配列表）
                10  # 返回所有匹配的起始索引列表
                # fmt: on
        context (str|Path): 待处理文本或文件路径
        save_path (str|Path): 结果保存路径

    例子:
        # 找出字符中的所有数字、字母字串
        executor = {
             "regexes": ["\d+", "\w+"],
             "execute_option": 1
         }
        result = regex_multi_execute(executor, "abc123def")

        # 将文件中的所有邮箱和手机号替换为示例数据
        executor = {
             "regexes": ["[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\\.[a-zA-Z0-9-.]+", "1[3-9]\\d{9}"],
             "repls": ["example@example.com.cn", "13800000000"],
             "execute_option": 3
         }
        result = regex_multi_execute(executor, "text.txt", "result.txt")

        # 将字符串按数字和空格分割
        executor = {
             "regexes": ["\d+", "\s+"],
             "execute_option": 8
         }
        result = regex_multi_execute(executor, "abc123def efg")

    返回:
        list: 每个正则操作的执行结果列表
    """
    return regex_executions.multi_execute(executor, context, save_path)

@mcp.tool(name="escape", description="对字符串进行转义，以便在正则表达式中使用。")
def escape(text: str) -> str:
    """
    对字符串进行转义，以便在正则表达式中使用。

    参数:
        text (str): 待转义的字符串。

    返回:
        str: 转义后的字符串。
    """
    return regex_tools.escape(text)

@mcp.tool(name="convert_timestamp_to_datetime", description="将时间戳转换为日期时间对象。")
def convert_timestamp_to_datetime(timestamp: str, level: Literal["s", "ms", "us"] = "s", tz = None):
    """
    将时间戳转换为日期时间对象。

    参数:
    timestamp (str): 时间戳字符串。
    level (str): 时间戳的精度级别，可选值为"s"（秒）、"ms"（毫秒）、"us"（微秒），默认"s"。
    tz (tzinfo): 时区信息，默认为None，表示使用本地时区。

    返回:
    datetime: 日期时间对象。
    """
    if level == "s":
        return datetime.fromtimestamp(int(timestamp), tz)
    elif level == "ms":
        return datetime.fromtimestamp(int(timestamp) / 1000, tz)
    elif level == "us":
        return datetime.fromtimestamp(int(timestamp) / 1000000, tz)
    else:
        raise ValueError("Invalid timestamp level")

@mcp.tool(name="convert_datetime_to_timestamp", description="将日期时间对象转换为时间戳。")
def convert_datetime_to_timestamp(dt: datetime|str, level: Literal["s", "ms", "us"] = "s"):
    """
    将日期时间对象转换为时间戳。

    参数:
    dt (datetime|str): 日期时间对象。
    level (str): 时间戳的精度级别，可选值为"s"（秒）、"ms"（毫秒）、"us"（微秒），默认"s"。

    返回:
    int: 时间戳。
    """
    if isinstance(dt, str):
        dt = datetime.fromisoformat(dt)
    if level == "s":
        return int(dt.timestamp())
    elif level == "ms":
        return int(dt.timestamp() * 1000)
    elif level == "us":
        return int(dt.timestamp() * 1000000)
    else:
        raise ValueError("Invalid timestamp level")

@mcp.tool(name="get_now_timestamp", description="获取当前时间戳。")
def get_now_timestamp(level: Literal["s", "ms", "us"] = "s"):
    """
    获取当前时间的时间戳。

    参数:
    level (str): 时间戳的精度级别，可选值为"s"（秒）、"ms"（毫秒）、"us"（微秒），默认"s"。

    返回:
    int: 当前时间的时间戳。
    """
    from datetime import UTC
    if level == "s":
        return int(datetime.now(UTC).timestamp())
    elif level == "ms":
        return int(datetime.now(UTC).timestamp() * 1000)
    elif level == "us":
        return int(datetime.now(UTC).timestamp() * 1000000)
    else:
        raise ValueError("Invalid timestamp level")

@mcp.resource(uri="mcp://version", name="version", description="获取当前版本号。")
def get_version():
    """
    获取当前版本号。

    返回:
    str: 当前版本号。
    """
    import tomllib

    with open("pyproject.toml", "rb") as f:
        data = tomllib.load(f)
        version = data["project"]["version"]
        return {"version":version}


if __name__ == "__main__":
    mcp.run(transport="stdio")


