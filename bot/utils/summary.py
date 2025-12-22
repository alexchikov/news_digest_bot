import re


def strip_p_tags(text: str) -> str:
    return re.sub(r'</?p[^>]*>', '', text)
