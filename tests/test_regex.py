import pytest
import re
from src.regular_expression_mcp.tools.regex_tools import (
    get_cn_char_regex,
    get_email_regex,
    get_url_regex,
    get_ip_regex,
    get_absolute_path_regex,
    get_relative_path_regex,
    get_ml_phone_regex,
    get_ml_tel_regex,
    get_id_card_regex,
    get_car_license_regex,
    get_date_regex,
    get_timestamp_regex,
    get_html_tag_regex,
    get_html_content_regex,
    escape
)

test_cases = [
    # 测试 get_cn_char_regex 函数
    (get_cn_char_regex, {"multiple": True, "greedy": True, "group": False}, "测试", True),
    (get_cn_char_regex, {"multiple": False, "greedy": True, "group": False}, "test", False),
    
    # 测试 get_email_regex 函数
    (get_email_regex, {"group": False}, "test@example.com", True),
    (get_email_regex, {"group": False}, "test@.com", False),
    
    # 测试 get_url_regex 函数
    (get_url_regex, {"group": False, "protocols": ["http", "https"]}, "http://example.com", True),
    (get_url_regex, {"group": False, "protocols": ["http", "https"]}, "https://example.com:8080/path/to/resource", True),
    (get_url_regex, {"group": False, "protocols": ["http", "https"]}, "ftp://example.com", False),
    (get_url_regex, {"group": False, "protocols": None}, "example.com", True),
    
    # 测试 get_ip_regex 函数
    (get_ip_regex, {"group": False}, "192.168.0.1", True),
    (get_ip_regex, {"group": False}, "256.256.256.256", False),
    
    # 测试 get_absolute_path_regex 函数
    (get_absolute_path_regex, {"group": False}, "C:\\Users\\test", True),
    (get_absolute_path_regex, {"group": False}, "test.txt", False),
    
    # 测试 get_relative_path_regex 函数
    (get_relative_path_regex, {"group": False}, "..\\test", True),
    (get_relative_path_regex, {"group": False}, "../test", True),
    
    # 测试 get_ml_phone_regex 函数
    (get_ml_phone_regex, {"group": False}, "13800000000", True),
    (get_ml_phone_regex, {"group": False}, "0123456789", False),
    
    # 测试 get_ml_tel_regex 函数
    (get_ml_tel_regex, {"group": False}, "010-12345678", True),
    (get_ml_tel_regex, {"group": False}, "12345678", False),
    
    # 测试 get_id_card_regex 函数
    (get_id_card_regex, {"group": False}, "110101199003072516", True),
    (get_id_card_regex, {"group": False}, "11010119900307251", False),
    
    # 测试 get_car_license_regex 函数
    (get_car_license_regex, {"group": False}, "京A12345", True),
    (get_car_license_regex, {"group": False}, "ABC123", False),
    
    # 测试 get_date_regex 函数
    (get_date_regex, {"extend_time": False, "group": False}, "2023-12-31", True),
    (get_date_regex, {"extend_time": True, "group": False}, "2023/12/31 23:59", True),
    
    # 测试 get_timestamp_regex 函数
    (get_timestamp_regex, {"level": "s", "group": False}, "1698765432", True),
    (get_timestamp_regex, {"level": "s", "group": False}, "1698765432123", False),
    
    # 测试 get_html_tag_regex 函数
    (get_html_tag_regex, {"group": False}, "<div>", True),
    (get_html_tag_regex, {"tag": "font", "group": False}, "</font>", True),
    (get_html_tag_regex, {"group": False}, "<p class=\"test\">", True),
    (get_html_tag_regex, {"tag": "h", "fuzzy": True, "group": False}, "<h5 class=\"test\">", True),
    (get_html_tag_regex, {"group": False}, "invalid_tag", False),
    
    # 测试 get_html_content_regex 函数
    (get_html_content_regex, {"group": False}, "<b>bold text</b>", True),
    (get_html_content_regex, {"group": False}, "No HTML content here", False),

]

@pytest.mark.parametrize("regex_func, params, test_str, expected", test_cases)
def test_regex(regex_func, params, test_str, expected):
    pattern = regex_func(**params)
    match = re.match(pattern, test_str)
    assert bool(match) == expected

def test_escape():
    assert escape("abc") == "abc"
    assert escape("a.b*c") == "a\\.b\\*c"