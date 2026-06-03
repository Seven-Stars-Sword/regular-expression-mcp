import os
import re
import sys
from re import RegexFlag
from enum import Enum
from pathlib import Path
from pydantic import BaseModel, Field

class RegexExecuteOption(int, Enum):
    # 全文搜索
    Search = 0
    # 从头匹配
    Match = 1
    # 完全匹配
    FullMatch = 2
    # 替换
    Replace  = 3
    # 移除
    Remove = 4
    # 索引
    Index = 5
    # 计数
    Count = 6
    # 存在
    Exist = 7
    # 分割
    Split = 8
    # 查找所有
    FindAll = 9
    # 索引列表
    Indexes = 10

class RegexTool:
    def __init__(self, regex: str, flags: RegexFlag):
        # 初始化正则表达式对象
        self.pattern = re.compile(regex, flags)

    def execute(self,
                execute_option: RegexExecuteOption,
                text: str,
                repl: str = "wywtr",
                count: int = 0,
                pos: int = 0,
                endpos: int = sys.maxsize) -> str|int|bool|list|tuple|None:
        """
        执行正则表达式操作

        参数:
            execute_option: 正则执行选项对象。
            text: 输入文本。
            repl: 替换字符串（用于替换操作）。
            count: 最大替换/分割次数（默认0表示全部替换）。
            pos: 开始搜索位置（默认0）。
            endpos: 结束搜索位置（默认sys.maxsize表示到文本末尾）。

        返回:
            处理后的字符串结果。
        """
        # 根据执行选项执行正则表达式操作
        match execute_option:
            case RegexExecuteOption.Search:
                match = self.pattern.search(text, pos, endpos)
                return (match.group(), match.groups()) if match and match.groups() else match.group() if match else None
            case RegexExecuteOption.Match:
                match = self.pattern.match(text, pos, endpos)
                return (match.group(), match.groups()) if match and match.groups() else match.group() if match else None
            case RegexExecuteOption.FullMatch:
                match = self.pattern.fullmatch(text, pos, endpos)
                return (match.group(), match.groups()) if match and match.groups() else match.group() if match else None
            case RegexExecuteOption.Replace: return self.pattern.sub(repl, text, count)
            case RegexExecuteOption.Remove: return self.pattern.sub("", text, count)
            case RegexExecuteOption.Index:
                match = self.pattern.search(text, pos, endpos)
                return match.start() if match else -1
            case RegexExecuteOption.Count: return len(self.pattern.findall(text, pos, endpos))
            case RegexExecuteOption.Exist: return self.pattern.search(text, pos, endpos) is not None
            case RegexExecuteOption.Split: return self.pattern.split(text, count)
            case RegexExecuteOption.FindAll: return self.pattern.findall(text, pos, endpos)
            case RegexExecuteOption.Indexes:
                items = self.pattern.finditer(text, pos, endpos)
                return [m.start() for m in items] if items else None
            case _: raise ValueError(f"Invalid execute option: {execute_option}")


    def execute_for_file(self,
                         execute_option: RegexExecuteOption,
                         file_path: str,
                         save_path: str = None,
                         repl: str = "wywtr",
                         count: int = 0,
                         pos: int = 0,
                         endpos: int = sys.maxsize):
        """
        执行正则表达式操作并处理文件输入输出

        参数:
            execute_option: 正则执行选项对象
            file_path: 输入文件路径
            save_path: 结果保存路径（可选）
            repl: 替换字符串（用于替换操作）
            count: 最大替换次数（默认0表示全部替换）
            pos: 开始搜索位置（默认0）
            endpos: 结束搜索位置（默认sys.maxsize表示到文本末尾）

        返回:
            处理后的字符串结果
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"File '{file_path}' does not exist.")

        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
            result = self.execute(execute_option, text, repl, count, pos, endpos)

        if save_path is not None:
            if os.path.isdir(save_path) and not os.path.exists(save_path):
                raise FileNotFoundError(f"Directory '{save_path}' does not exist.")
            elif os.path.isfile(save_path) and os.path.dirname(save_path) and not os.path.exists(os.path.dirname(save_path)):
                raise FileNotFoundError(f"Directory '{os.path.dirname(save_path)}' does not exist.")

            if os.path.isdir(save_path):
                save_path = os.path.join(save_path, "save.txt")
            with open(save_path, "w", encoding="utf-8") as f:
                f.write(str(result) or "")  # 防止写入None值

        return result


class RegexExecutor(BaseModel):
    """
    正则表达式执行器
    """
    regexes: list[str] = Field(..., description="正则表达式列表")
    flags: RegexFlag|int = Field(default = RegexFlag.NOFLAG|0, description="正则表达式标志",
                                 examples=[RegexFlag.NOFLAG,
                                           RegexFlag.IGNORECASE,
                                           RegexFlag.MULTILINE])
    execute_option: RegexExecuteOption|int = Field(..., description="正则表达式操作选项",
                                                   examples=[RegexExecuteOption.Search,
                                                             RegexExecuteOption.Match,
                                                             RegexExecuteOption.Replace])
    repls: list[str] = Field(default = None, description="替换字符串列表（用于替换操作）")
    count: int = Field(default = 0, description="最大替换/分割次数（默认0表示全部替换）")
    pos: int = Field(default = 0, description="开始搜索位置（默认0）")
    endpos: int = Field(default = sys.maxsize, description="结束搜索位置（默认sys.maxsize表示到文本末尾）")

def _multi_execute(regex_executor: RegexExecutor,
                   context: str|Path,
                   save_path: str|Path = None) -> list[str|int|bool|list|tuple|None]:
    """
    执行多个正则表达式操作

    参数:
        regex_executor: 正则表达式执行器。
        context: 输入文本或文件路径。
        save_path: 结果保存路径（可选）,填充该路径后自动保存结果。

    返回:
        处理后的字符串结果列表。
    """
    if os.path.exists(context):
        with open(context, "r", encoding="utf-8") as file:
            context = file.read()

    if regex_executor.execute_option == RegexExecuteOption.Split:
        regex_executor.regexes = ["(?:" + ")|(?:".join(regex_executor.regexes) + ")"]

    results = []
    for i, regex in enumerate(regex_executor.regexes):
        tool = RegexTool(regex, regex_executor.flags)
        match regex_executor.execute_option:
            case RegexExecuteOption.Replace:
                if not regex_executor.repls or len(regex_executor.regexes) != len(regex_executor.repls):
                    raise ValueError("The number of regexes and repls must be the same.")
                context = tool.execute(regex_executor.execute_option, context,
                                       regex_executor.repls[i],
                                       regex_executor.count)
            case RegexExecuteOption.Remove:
                context = tool.execute(regex_executor.execute_option, context,
                                       count=regex_executor.count)
            case _:
                results.append(tool.execute(regex_executor.execute_option, context,
                                            count=regex_executor.count,
                                            pos=regex_executor.pos,
                                            endpos=regex_executor.endpos))
    f_result =  results
    match regex_executor.execute_option:
        case RegexExecuteOption.Replace|RegexExecuteOption.Remove:
            f_result = context
        case RegexExecuteOption.Split:
            f_result = results[0]
        case _:
            f_result = results

    if save_path is not None:
        if os.path.isdir(save_path) and not os.path.exists(save_path):
            raise FileNotFoundError(f"Directory '{save_path}' does not exist.")
        elif os.path.isfile(save_path) and os.path.dirname(save_path) and not os.path.exists(os.path.dirname(save_path)):
            raise FileNotFoundError(f"Directory '{os.path.dirname(save_path)}' does not exist.")

        if os.path.isdir(save_path):
            save_path = os.path.join(save_path, "save.txt")
        with open(save_path, "w", encoding="utf-8") as file:
            file.write(str(f_result) or "")  # 防止写入None值

    return f_result


if __name__ == "__main__":
    # 创建临时测试文件
    tmpdir = ""
    test_file = tmpdir.join("test.txt")
    with open(test_file, "w", encoding="utf-8") as f:
        f.write("Hello World 123")

    # 测试文件读取和替换功能
    tool = RegexTool(r'\w+', RegexFlag(0))
    result = tool.execute_for_file(RegexExecuteOption.Replace, test_file,test_file, repl="TEST")
    assert isinstance(result, str) and result == "TEST TEST TEST", f"Expected 'TEST TEST TEST' but got {result}"