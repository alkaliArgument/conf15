from typing import Any, Dict, List, Tuple, Union

class KonfEvaluator:    
    def __init__(self):
        self.constants: Dict[str, Any] = {}
    
    def evaluate(self, transformed_data: Tuple[str, List[Any]]) -> Dict[str, Any]:

        if not isinstance(transformed_data, tuple) or transformed_data[0] != "start":
            raise ValueError(f"Ожидался кортеж ('start', ...), получен {type(transformed_data)}")
        
        _, items = transformed_data
        result = {}
        
        self._collect_constants(items)
        
        for item in items:
            if isinstance(item, tuple) and item[0] == "const_def":
                name = item[1]
                if name in self.constants:
                    result[name] = self.constants[name]
            elif isinstance(item, dict):
                evaluated_dict = self._evaluate_item(item)
                result.update(evaluated_dict)
        
        return result
    
    def _collect_constants(self, items: List[Any]) -> None:
        for item in items:
            if isinstance(item, tuple) and item[0] == "const_def":
                name = item[1]
                value_expr = item[2]
                evaluated_value = self._evaluate_expression(value_expr)
                self.constants[name] = evaluated_value
    
    def _evaluate_expression(self, expr: Any) -> Any:
        if isinstance(expr, tuple):
            expr_type = expr[0]
            
            if expr_type == "const_ref":
                name = expr[1]
                if name not in self.constants:
                    raise NameError(f"Неопределенная константа: '{name}'")
                return self.constants[name]
            
            elif expr_type == "array":
                elements = expr[1]
                return [self._evaluate_expression(elem) for elem in elements]
            
            else:
                return expr
        
        elif isinstance(expr, dict):
            return self._evaluate_item(expr)
        
        elif isinstance(expr, (int, float, str)):
            return expr
        
        else:
            return expr
    
    def _evaluate_item(self, item: Any) -> Any:
        if isinstance(item, dict):
            result = {}
            for key, value in item.items():
                result[key] = self._evaluate_expression(value)
            return result
        
        elif isinstance(item, tuple):
            return self._evaluate_expression(item)
        
        else:
            return item
    
    def get_constants(self) -> Dict[str, Any]:
        return self.constants.copy()