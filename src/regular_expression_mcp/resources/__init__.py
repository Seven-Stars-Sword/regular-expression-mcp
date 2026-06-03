import asyncio
from .regex_resources import get_regex_toc

toc = asyncio.run(get_regex_toc())