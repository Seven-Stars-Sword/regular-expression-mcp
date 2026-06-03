import pytest
from src.regular_expression_mcp.utils.regex_executor import RegexExecuteOption, RegexFlag, RegexExecutor
from src.regular_expression_mcp.tools.regex_executions import execute, execute_for_file, multi_execute

def test_execute_search():
    result = execute(r'\d+', RegexFlag(0), RegexExecuteOption.Search, "abc123def")
    assert result == "123"

def test_execute_match():
    result = execute(r'\d+', RegexFlag(0), RegexExecuteOption.Match, "123abc")
    assert result == "123"

def test_execute_fullmatch():
    result = execute(r'^\d+$', RegexFlag(0), RegexExecuteOption.FullMatch, "123456")
    assert result == "123456"

def test_execute_replace():
    result = execute(r'\d+', RegexFlag(0), RegexExecuteOption.Replace, "abc123def", "X")
    assert result == "abcXdef"

def test_execute_remove():
    result = execute(r'\s+', RegexFlag(0), RegexExecuteOption.Remove, "Hello   World")
    assert result == "HelloWorld"

def test_execute_index():
    result = execute(r'\d+', RegexFlag(0), RegexExecuteOption.Index, "abc123def")
    assert result == 3

def test_execute_count():
    result = execute(r'\d', RegexFlag(0), RegexExecuteOption.Count, "a1b2c3")
    assert result == 3

def test_execute_split():
    result = execute(r'\s+', RegexFlag(0), RegexExecuteOption.Split, "Hello   World  Test")
    assert result == ["Hello", "World", "Test"]

def test_execute_findall():
    result = execute(r'\d', RegexFlag(0), RegexExecuteOption.FindAll, "a1b2c3")
    assert result == ["1", "2", "3"]

def test_execute_indexes():
    result = execute(r'\d', RegexFlag(0), RegexExecuteOption.Indexes, "a1b2c3")
    assert result == [1, 3, 5]

def test_execute_invalid_option():
    with pytest.raises(ValueError):
        execute(r'\d+', RegexFlag(0), RegexExecuteOption(999), "test")  # 使用无效的执行选项

def test_execute_for_file(tmpdir):
    # 创建临时测试文件
    test_file = tmpdir.join("test.txt")
    test_file.write("Hello World 123")
    
    # 测试文件读取和替换功能
    result = execute_for_file(r'\w+', RegexFlag(0), RegexExecuteOption.Replace, str(test_file), repl="TEST")
    assert isinstance(result, str) and result == "TEST TEST TEST", f"Expected 'TEST TEST TEST' but got {result}"

    # 测试保存功能
    save_file = tmpdir.join("save.txt")
    execute_result = execute_for_file(r'\w+', RegexFlag(0), RegexExecuteOption.Replace, str(test_file), str(save_file), "REPLACED")
    assert isinstance(execute_result, str), f"Expected return value to be a string but got {type(execute_result)}"
    assert save_file.read() == "REPLACED REPLACED REPLACED", f"Expected 'REPLACED REPLACED REPLACED' but got {save_file.read()}"

def test_multi_execute_basic():
    patterns = [r'\d+', r'[a-z]+']
    executor = RegexExecutor(regexes = patterns,
                             execute_option = RegexExecuteOption.Search
                             )
    results = multi_execute(executor, "abc123def")
    assert len(results) == 2
    assert results[0] == "123"
    assert results[1] == "abc"

def test_multi_execute_with_flags():
    patterns = [r'PYTHON', r'\d+']
    executor = RegexExecutor(regexes=patterns,
                             execute_option=RegexExecuteOption.Search,
                             flags=RegexFlag.IGNORECASE)
    results = multi_execute(executor, "pythonSCRIPT123")
    assert len(results) == 2
    assert results[0] == "python"
    assert results[1] == "123"


def test_multi_execute_no_match():
    patterns = [r'XYZ', r'\d+']
    executor = RegexExecutor(regexes=patterns,
                             execute_option=RegexExecuteOption.Search)
    results = multi_execute(executor, "abc-def")
    assert len(results) == 2
    assert results[0] is None
    assert results[1] is None


def test_multi_execute_file_operation(tmpdir):
    # 创建测试文件
    test_file = tmpdir.join("test.txt")
    test_file.write("Hello World 123")
    
    # 配置执行器
    patterns = [r'\w+', r'\d+']
    executor = RegexExecutor(regexes=patterns,
                             execute_option=RegexExecuteOption.Replace,
                             repls=["TEST","TEST"])
    
    # 执行文件操作
    save_file = tmpdir.join("save.txt")
    result = multi_execute(executor, str(test_file), str(save_file))
    
    # 验证结果
    assert isinstance(result, str)
    assert result == "TEST TEST TEST"
    assert save_file.read() == "TEST TEST TEST"
