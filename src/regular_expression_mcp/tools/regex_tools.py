def get_cn_char_regex(multiple=False, greedy=True, group=False):
    """
    生成匹配中文字符的正则表达式模式。

    参数:
    - multiple: 是否匹配多个字符。如果为True，正则表达式将匹配一个或多个连续的中文字符。
    - greedy: 是否使用贪婪匹配。如果为False，正则表达式将使用非贪婪匹配，尽可能少地匹配字符。
    - group: 是否将匹配结果分组。如果为True，正则表达式将匹配的字符序列视为一个分组。

    返回:
    一个字符串，表示生成的中文字符匹配正则表达式模式。
    """
    # 初始化正则表达式模式，匹配范围为中文字符
    pattern = r"[\u4e00-\u9fa5]"

    # 如果需要匹配多个字符，在模式后添加'+'
    if multiple:
        pattern += "+"

    # 如果不需要贪婪匹配，在模式后添加'?'
    if not greedy:
        pattern += "?"

    # 如果需要将匹配结果分组，将整个模式用括号包围
    if group:
        pattern = f"({pattern})"

    # 返回最终的正则表达式模式
    return pattern


def get_email_regex(group=False):
    """
    构建匹配电子邮件地址的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 电子邮件地址的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建电子邮件地址的正则表达式模式
    pattern = r"\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}\b"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_url_regex(group=False, protocols: list | None = None):
    """
    构建匹配URL的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。
    protocols (list|None): 指定允许的协议类型列表，如果未提供，则使用默认的协议类型列表。

    返回:
    str: URL的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 如果未提供协议类型列表，则使用默认的协议类型列表
    protocols = protocols or ["http", "https", "ftp", "rtsp", "mms", "ws"]

    # 构建URL的正则表达式模式且非捕获分组
    pattern = r"(?:(?:" + '|'.join(protocols) + r")?://)?(?:www\.)?(?:[a-zA-Z0-9-]+\.)+[a-zA-Z]{2,}(?:\/\S*)?"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_ip_regex(group=False, extend_port=False):
    """
    构建匹配IP地址的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: IP地址的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建IP地址的正则表达式模式
    p = r"(?:(?:[0-9]{1,2})|(?:1[0-9]{2})|(?:2[0-5]{2}))"
    pattern = rf"\b(?:{p}\.){{3}}{p}\b"

    if extend_port:
        pattern += r"(?::\d{1,5})?"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_absolute_path_regex(group=False):
    """
    构建匹配绝对路径的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 绝对路径的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建绝对路径的正则表达式模式
    pattern = r'\b[a-zA-Z]:[\\/](?:[^<>:"\\/|?*]+[\\/])*[^<>:"\\/|?*]+\b'
    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"
    return pattern


def get_relative_path_regex(group=False):
    """
    构建匹配相对路径的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 相对路径的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建相对路径的正则表达式模式
    pattern = r'(?:\\|\\\\|/)?(?:[^<>:"\\/|?*]+)*'

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    return pattern


def get_ml_phone_regex(group=False):
    """
    构建匹配中国大陆手机号码的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 中国大陆手机号码的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建中国大陆手机号码的正则表达式模式
    pattern = r"\b(?:\+86)?1[3-9]\d{9}\b"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_ml_tel_regex(group=False):
    """
    构建匹配中国大陆固定电话号码的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 中国大陆固定电话号码的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建中国大陆固定电话号码的正则表达式模式
    pattern = r"\b0\d{2,3}-\d{7,8}\b"

    # 如果需要分组匹配，则在模式周围
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_id_card_regex(group=False):
    """
    构建匹配中国大陆身份证号码的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 中国大陆身份证号码的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建中国大陆身份证号码的正则表达式模式
    pattern = r"\b\d{17}[\dXx]\b"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_car_license_regex(group=False):
    """
    构建匹配中国大陆车牌号码的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 中国大陆车牌号码的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建中国大陆车牌号码的正则表达式模式
    pattern = r"\b[京津沪渝冀豫云辽黑湘皖鲁新苏浙赣鄂桂甘晋蒙陕吉闽贵粤青藏川宁琼使领A-Z]{1}[A-Z0-9]{5}[A-Z0-9挂学警港澳]{1}\b"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_date_regex(group=False, extend_time=False):
    """
    构建匹配日期的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 日期的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建日期的正则表达式模式
    pattern = r"\b\d{4}[-/.]\d{1,2}[-/.]\d{1,2}\b"
    if extend_time:
        pattern += r"[T ]\d{1,2}:\d{1,2}(?::\d{1,2})?"

    # 如果需要分组匹配，则在模式周围添加
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern


def get_timestamp_regex(level="s", group=False):
    """
    构建匹配时间戳的正则表达式模式。

    参数:
    level (str): 时间戳的精度，可以是's'（秒）、'ms'（毫秒）或'us'（微秒）。
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: 时间戳的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    l = 10
    match level:
        case "s":
            l = 10
        case "ms":
            l = 13
        case "us":
            l = 17
        case _:
            l = 10

    # 构建时间戳的正则表达式模式
    pattern = r"\b\d{" + str(l) + r"}\b"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    # 返回构建好的正则表达式模式
    return pattern

def get_html_tag_regex(tag: str=None, fuzzy=False, group=False):
    """
    构建匹配HTML标签的正则表达式模式。

    参数:
    tag (str): 要匹配的HTML标签名称，如果为None，则匹配所有HTML标签。
    fuzzy (bool): 如果为True，则使用模糊匹配，即匹配包含指定标签名称的HTML标签。
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: HTML标签的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建HTML标签的正则表达式模式
    pattern = r"<[^>]+>"
    if tag:
        pattern = rf"</?{tag}\s*[^>]*>"
        if fuzzy:
            pattern = r"<[^>\s]*" + tag + r"[^>]*>"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    return pattern

def get_html_content_regex(group=False):
    """
    构建匹配HTML内容的正则表达式模式。

    参数:
    group (bool): 如果为True，则在正则表达式模式周围添加括号，以便于分组匹配。

    返回:
    str: HTML内容的正则表达式模式，如果group为True，则模式周围会添加括号。
    """
    # 构建HTML内容的正则表达式模式
    pattern = r"<[^>]+>([^<]+)<[^>]+>"

    # 如果需要分组匹配，则在模式周围添加括号
    if group:
        pattern = f"({pattern})"

    return pattern

def escape(text: str) -> str:
    """
    对字符串进行转义，以便在正则表达式中使用。

    参数:
    text (str): 待转义的字符串。

    返回:
    str: 转义后的字符串。
    """
    import re
    return re.escape(text)

if __name__ == "__main__":
    import re
    # regex = get_url_regex()
    # match = re.match(regex, "https://www.baidu.com")
    # print(match)
    #
    # regex = get_ip_regex()
    # print(re.match(regex, "192.168.1.1"))
    # print(re.match(regex, "255.255.255.255"))
    # print(re.match(regex, "256.256.256.256"))
    # regex = get_ip_regex(extend_port=True)
    # print(re.match(regex, "192.168.1.1:8080"))

    # regex = get_absolute_path_regex()
    # print(re.match(regex, "C:\\Users\\Administrator\\Desktop\\test.txt"))
    # print(re.match(regex, r"C:\Users\Administrator\Desktop\test.txt"))
    # print(re.match(regex, "C:/Users/Administrator/Desktop/test.txt"))

    regex = get_relative_path_regex()
    print(re.match(regex, "../test.txt"))
