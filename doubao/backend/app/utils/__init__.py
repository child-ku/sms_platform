from typing import Any, Dict, List, Optional
import re


def validate_phone_number(phone_number: str) -> bool:
    """
    验证手机号格式
    
    Args:
        phone_number: 手机号字符串
    
    Returns:
        bool: 是否为有效的手机号格式
    """
    # 简单的中国手机号验证规则
    pattern = r'^1[3-9]\d{9}$'
    return bool(re.match(pattern, phone_number))


def paginate(items: List[Any], page: int, size: int) -> Dict[str, Any]:
    """
    分页函数
    
    Args:
        items: 原始数据列表
        page: 页码（从1开始）
        size: 每页大小
    
    Returns:
        Dict: 包含分页信息的字典
    """
    total = len(items)
    pages = (total + size - 1) // size  # 向上取整
    
    # 计算起始和结束索引
    start = (page - 1) * size
    end = start + size
    
    # 获取当前页的数据
    page_items = items[start:end]
    
    return {
        "items": page_items,
        "total": total,
        "page": page,
        "size": size,
        "pages": pages
    }


def generate_sms_content(template: str, **kwargs) -> str:
    """
    根据模板和参数生成短信内容
    
    Args:
        template: 短信模板，支持{variable}格式的占位符
        **kwargs: 要替换的变量值
    
    Returns:
        str: 生成的短信内容
    """
    try:
        return template.format(**kwargs)
    except KeyError as e:
        raise ValueError(f"Missing template variable: {e}")
    except Exception as e:
        raise ValueError(f"Error formatting SMS content: {e}")