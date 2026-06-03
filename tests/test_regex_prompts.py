import pytest
from src.regular_expression_mcp.prompts.regex_prompts import (
    write_regex_prompt_en,
    write_regex_prompt_zh,
    summarize_regex_prompt_en,
    summarize_regex_prompt_zh,
    generate_regex_prompt_en,
    generate_regex_prompt_zh
)

test_cases_write_regex = [
    (write_regex_prompt_en, {
        "subject": "test",
        "samples": ["test_sample1", "test_sample2"],
        "rules": ["rule1", "rule2"]
    }, "Subject: test\nRequirements: ['rule1', 'rule2']\nYour can refer to the following samples to help you write the regex pattern:\n['test_sample1', 'test_sample2']"),
    (write_regex_prompt_zh, {
        "subject": "测试",
        "samples": ["测试样例1", "测试样例2"],
        "rules": ["规则1", "规则2"]
    }, "主题：测试\n规则：['规则1', '规则2']\n你可以参考以下样本来帮助你编写正则表达式：\n['测试样例1', '测试样例2']")
]

test_cases_summarize_regex = [
    (summarize_regex_prompt_en, {"regex": r"\d+"}, "Regex: \\d+"),
    (summarize_regex_prompt_zh, {"regex": r"\d+"}, "正则表达式：\\d+")
]

test_cases_generate_regex = [
    (generate_regex_prompt_en, {
        "contents": ['e-mail address：somebody@example.com', 'e-mail：some-one@example.com.cn'],
        "descriptions": ['Extract e-mail address.'],
        "explain": True
    },
    """You are a helpful regex expert. 
    You are given some long text and some requirements. 
    Generate the regex pattern from the text that matches the following requirements, 
    and explain the pattern.
    Text: ['e-mail address：somebody@example.com', 'e-mail：some-one@example.com.cn']
    Descriptions: ['Extract e-mail address.']
    """),
    (generate_regex_prompt_zh, {
        "contents": ['邮箱地址：somebody@example.com', '邮箱：some-one@example.com.cn'],
        "descriptions": ['提取邮箱地址'],
        "explain": False
    },
    """你是一个有用的正则表达式专家。
    给你一些长文本，请你从中生成出符合以下描述的正则表达式,请直接输出结果不作解析。
    文本：['邮箱地址：somebody@example.com', '邮箱：some-one@example.com.cn']
    描述：['提取邮箱地址']
    """)
]

@pytest.mark.parametrize("func, params, expected", test_cases_write_regex)
def test_write_regex_prompt(func, params, expected):
    prompt = func(**params)
    assert isinstance(prompt, str)

@pytest.mark.parametrize("func, params, expected", test_cases_summarize_regex)
def test_summarize_regex_prompt(func, params, expected):
    prompt = func(**params)
    assert isinstance(prompt, str)
    assert expected in prompt

@pytest.mark.parametrize("func, params, expected", test_cases_generate_regex)
def test_generate_regex_prompt(func, params, expected):
    prompt = func(**params)
    assert isinstance(prompt, str)
    assert expected.strip('\n').strip() == prompt.strip('\n').strip()