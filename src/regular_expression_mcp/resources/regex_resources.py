import asyncio
from pathlib import Path
from markdown_it import MarkdownIt

def get_regex_chapter_content(chapter_title: str):
    from . import toc
    if chapter_title not in [chapter['title'] for chapter in toc]:
        raise ValueError(f"Chapter '{chapter_title}' not found.")
    chapter = next(chapter for chapter in toc if chapter['title'] == chapter_title)
    level = chapter['level']
    index = toc.index(chapter)
    next_chapter = next(chapter for chapter in toc[index + 1:] if chapter['level'] <= level) if index < len(toc) - 1 else None
    md_content = get_regex_illustrations()['content']
    return ("#" * (chapter['level'] + 1) + " " +
            md_content[chapter['start']:next_chapter['start']
            if next_chapter else len(md_content) - 1].strip('# \n'))


async def get_regex_toc():
    # print("function calling: get_regex_toc")
    md_content = get_regex_illustrations()['content']
    tokens = MarkdownIt().parse(md_content)
    headings = [
        {"title": "什么是正则表达式", "search_name": "什么是正则表达式 ？", "level": 1},
        {"title": "目录", "search_name": "目录", "level": 1},
    ]
    headings.extend({"title": token.children[1].content,
                     "search_name": token.content
                    .replace(f"[{token.children[1].content}]", "")
                    .strip("()").lstrip("#"),
                     "level": [3,5,7].index(token.level) + 1}
                for token in tokens
                if token.type == "inline"
                and token.level in [3,5,7]
                and len(token.children) == 3)

    pos = 0
    for i,heading in enumerate(headings):
        search_name = heading['search_name']
        items = search_name.split("-")
        if len(items) == 2:
            if len(items[0]) == 1:
                items[0] = items[0] + "."
            else:
                items[0]  =  ".".join(items[0])
            heading['search_name'] = " ".join(items)

        pos = md_content.index(heading['search_name'], pos)
        heading['start'] = pos
        pos += len(heading['search_name'])

        if heading['title'] == "目录" :
            pos = md_content.index(headings[-1]['search_name']) + len(headings[-1]['search_name'])
            pos = md_content.index("##", pos)

    return headings

def get_regex_illustrations():
    base_path = Path(__file__).parent
    md_path = base_path / 'regex_zh.md'
    with open(md_path, encoding='utf-8') as f:
        regex_zh = f.read()
        return  {
            'content': regex_zh,
            "language": "zh-cn",
            "description": "正则表达式指南"
        }



if  __name__ == '__main__':
    # print(get_regex_resources())
    asyncio.run(get_regex_toc())
