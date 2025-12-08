from lark import Transformer
from typing import Any, List, Tuple, Union, Dict

class KonfTransformer(Transformer):
    def start(self, items: List[Any]) -> Tuple[str, List[Any]]:
        return ("start", items)
    
    def const_def(self, items: List[Any]) -> Tuple[str, str, Any]:
        name = items[0]      # Имя (строка)
        value = items[1]     # Значение
        return ("const_def", name, value)
    
    def dict(self, items: List[Any]) -> Dict[str, Any]:
        result = {}
        for pair in items:
            if isinstance(pair, tuple) and len(pair) == 2:
                key, value = pair
                result[key] = value
        return result
    
    def pair(self, items: List[Any]) -> Tuple[str, Any]:
        key = items[0]
        value = items[1]
        return (key, value)
    
    def array(self, items: List[Any]) -> Tuple[str, List[Any]]:
        return ("array", items)
    
    def const_ref(self, items: List[Any]) -> Tuple[str, str]:
        name = items[0]  # Имя константы
        return ("const_ref", name)
    
    def value(self, items: List[Any]) -> Any:
        return items[0]
    
    def number(self, items: List[Any]) -> Union[int, float]:
        token = items[0]
        value_str = str(token)
        
        if '.' in value_str:
            return float(value_str)
        return int(value_str)
    
    def string(self, items: List[Any]) -> str:
        token = items[0]
        value_str = str(token)
        return value_str[1:-1]
    
    def CNAME(self, token: Any) -> str:
        return str(token)
    
    def SIGNED_NUMBER(self, token: Any) -> str:
        return str(token)
    
    def ESCAPED_STRING(self, token: Any) -> str:
        return str(token)