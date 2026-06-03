from ..utils.regex_executor import *
from ..utils.regex_executor import _multi_execute


def execute(regex: str,
            flags: RegexFlag,
            execute_option: RegexExecuteOption,
            text: str,
            repl: str = "wywtr",
            count: int = 0,
            pos: int = 0,
            endpos: int = sys.maxsize):
    """
    执行正则表达式

    参数：
        regex: 正则表达式
        flags: 正则表达式标志
        execute_option: 执行选项
        text: 要执行的正则表达式文本
        repl: 替换文本
        count: 替换次数
        pos: 开始位置
        endpos: 结束位置

    返回：
        Any: 执行结果
    """
    tool = RegexTool(regex, flags)
    return tool.execute(execute_option, text, repl, count, pos, endpos)

def execute_for_file(regex: str,
                    flags: RegexFlag,
                    execute_option: RegexExecuteOption,
                    file_path: str,
                    save_path: str = None,
                    repl: str = "wywtr",
                    count: int = 0,
                    pos: int = 0,
                    endpos: int = sys.maxsize):
    """
    执行正则表达式文件处理操作

    参数:
        regex (str): 正则表达式模式字符串
        flags (RegexFlag): 正则表达式标志位枚举值
        execute_option (RegexExecuteOption): 执行操作类型选项
        file_path (str): 输入文件的路径
        save_path (str, optional): 处理结果保存路径. 默认为None
        repl (str, optional): 替换字符串. 默认为None
        count (int, optional): 替换次数限制. 默认为0（全部替换）
        pos (int, optional): 匹配起始位置. 默认为0
        endpos (int, optional): 匹配结束位置. 默认为sys.maxsize

    返回:
        Any: 返回正则表达式工具类执行文件操作的结果
    """
    tool = RegexTool(regex, flags)
    return tool.execute_for_file(execute_option, file_path, save_path, repl, count, pos, endpos)

def multi_execute(executor: RegexExecutor,
                  context: str|Path,
                  save_path: str|Path = None) -> list[str|int|bool|list|tuple|None]:
    """
    执行多个正则表达式文件处理操作

    参数:
        executor (RegexExecutor): 正则表达式工具类实例
        context (str|Path): 输入文件或目录路径
        save_path (str|Path, optional): 处理结果保存路径。默认为None，填充路径后自动保存结果
    返回:
        Any: 返回正则表达式工具类执行文件操作的结果
    """
    return _multi_execute(executor, context, save_path)


