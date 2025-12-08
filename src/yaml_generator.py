import yaml
from typing import Any, Dict
import json

def save_yaml(data: Dict[str, Any], filename: str) -> None:
    class KonfDumper(yaml.SafeDumper):
        def represent_dict(self, data):
            return self.represent_mapping('tag:yaml.org,2002:map', data.items())
        
        def represent_list(self, data):
            if all(isinstance(x, (str, int, float, bool)) for x in data):
                return self.represent_sequence('tag:yaml.org,2002:seq', data, flow_style=True)
            else:
                return self.represent_sequence('tag:yaml.org,2002:seq', data, flow_style=False)
    
    KonfDumper.add_representer(dict, KonfDumper.represent_dict)
    KonfDumper.add_representer(list, KonfDumper.represent_list)
    
    with open(filename, 'w', encoding='utf-8') as f:
        yaml.dump(
            data,
            f,
            Dumper=KonfDumper,
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False,
            indent=2,
            width=80
        )
    
    import os
    if os.path.getsize(filename) == 0:
        raise IOError(f"Файл {filename} пуст после записи")

def data_to_yaml_str(data: Dict[str, Any]) -> str:
    return yaml.dump(
        data,
        default_flow_style=False,
        allow_unicode=True,
        sort_keys=False,
        indent=2
    )