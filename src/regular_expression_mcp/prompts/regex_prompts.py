def write_regex_prompt_en(subject: str, samples: list[str], rules: list[str]):
    return f"""You are a helpful regex expert. 
    You are given a subject and some requirements. 
    Write a regex pattern about the subject obtaining the following rules:
    Subject: {subject}
    Requirements: {rules}
    Your can refer to the following samples to help you write the regex pattern:
    {samples}"""

def write_regex_prompt_zh(subject: str, samples: list[str], rules: list[str]):
    return f"""你是一个有用的正则表达式专家。
    给你一个主题和一些规则，
    请你编写一个正则表达式，以实现对主题的匹配，并满足以下规则：
    主题：{subject}
    规则：{rules}
    你可以参考以下样本来帮助你编写正则表达式：
    {samples}"""

def summarize_regex_prompt_en(regex: str):
    return f"""You are a helpful regex helper. 
    You are given a regex pattern. 
    Summarize the regex pattern and give a brief description of the pattern.
    Regex: {regex}"""

def summarize_regex_prompt_zh(regex: str):
    return f"""你是一个有用的正则表达式助手。
    给你一个正则表达式，请你帮忙总结和简述。
    请总结以下正则表达式，并给出简述。
    正则表达式：{regex}"""

def generate_regex_prompt_en(contents:list[str], descriptions: list[str], explain: bool = True):
    return f"""You are a helpful regex expert. 
    You are given some long text and some requirements. 
    Generate the regex pattern from the text that matches the following requirements, 
    {"and explain the pattern" if explain else "please directly output the result without explanation"}.
    Text: {contents}
    Descriptions: {descriptions}"""

def generate_regex_prompt_zh(contents:list[str], descriptions: list[str], explain: bool = True):
    return f"""你是一个有用的正则表达式专家。
    给你一些长文本，请你从中生成出符合以下描述的正则表达式,{"并作出解析" if explain else "请直接输出结果不作解析"}。
    文本：{contents}
    描述：{descriptions}"""

if  __name__ == "__main__":
    print(generate_regex_prompt_en(
        ["e-mail address：somebody@example.com", "e-mail：some-one@example.com.cn"],
        ["Extract e-mail address."],
        True))
    print(generate_regex_prompt_zh(
        ["邮箱地址：somebody@example.com", "邮箱：some-one@example.com.cn"],
        ["提取邮箱地址"],
        False))