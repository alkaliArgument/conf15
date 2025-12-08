#!/usr/bin/env python3
import sys
import os
import argparse

current_dir = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, current_dir)

try:
    from parsermy import KonfParser
    from transformer import KonfTransformer
    from evaluator import KonfEvaluator
    from yaml_generator import save_yaml
except ImportError as e:
    print(f"Ошибка импорта: {e}", file=sys.stderr)
    print(f"Текущая директория: {current_dir}", file=sys.stderr)
    print(f"Содержимое папки src: {os.listdir(current_dir)}", file=sys.stderr)
    sys.exit(1)

def main():
    parser = argparse.ArgumentParser(
        description='Конвертер конфигурационного языка (вариант 15) в YAML',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=""""""
    )
    parser.add_argument('-o', '--output', required=True, 
                       help='Путь к выходному YAML файлу')
    parser.add_argument('-v', '--verbose', action='store_true',
                       help='Подробный вывод информации')
    
    args = parser.parse_args()
    
    input_text = sys.stdin.read()
    
    if args.verbose:
        print(f" Прочитано {len(input_text)} символов", file=sys.stderr)
    
    try:
        konf_parser = KonfParser()
        parse_tree = konf_parser.parse_text(input_text)
        
        if args.verbose:
            print(f" Дерево разбора построено", file=sys.stderr)
        
        transformer = KonfTransformer()
        transformed_data = transformer.transform(parse_tree)
        
        if args.verbose:
            print(f" Данные трансформированы", file=sys.stderr)
            if isinstance(transformed_data, tuple) and transformed_data[0] == "start":
                items = transformed_data[1]
                print(f"   Элементов в start: {len(items)}", file=sys.stderr)
                for i, item in enumerate(items):
                    if isinstance(item, tuple):
                        item_type = item[0]
                        if item_type == "const_def":
                            print(f"   [{i}] const_def: {item[1]}", file=sys.stderr)
                        else:
                            print(f"   [{i}] {item_type}: {item[1] if len(item) > 1 else ''}", file=sys.stderr)
                    elif isinstance(item, dict):
                        print(f"   [{i}] dict с {len(item)} ключами", file=sys.stderr)
        evaluator = KonfEvaluator()
        final_data = evaluator.evaluate(transformed_data)
        
        if args.verbose:
            constants = evaluator.get_constants()
            print(f" Вычислено констант: {len(constants)}", file=sys.stderr)
            print(f"   Итоговых ключей: {len(final_data)}", file=sys.stderr)
        
        save_yaml(final_data, args.output)
        
        print(f" Конфигурация сохранена в {args.output}", file=sys.stderr)
        
    except SyntaxError as e:
        print(f" Синтаксическая ошибка: {e}", file=sys.stderr)
        sys.exit(1)
    except NameError as e:
        print(f" Ошибка в константах: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f" Ошибка: {type(e).__name__}: {e}", file=sys.stderr)
        sys.exit(1)

if __name__ == '__main__':
    main()
