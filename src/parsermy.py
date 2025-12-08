from lark import Lark, Tree
import re
import os
from typing import Optional

class KonfParser:
    
    def __init__(self, grammar_path: Optional[str] = None):
        if grammar_path is None:
            # Стандартный путь к грамматике
            grammar_path = os.path.join(
                os.path.dirname(__file__), '..', 'grammar', 'grammar.lark'
            )
        
        if not os.path.exists(grammar_path):
            raise FileNotFoundError(f"Файл грамматики не найден: {grammar_path}")
        
        # Загрузка грамматики
        with open(grammar_path, "r", encoding="utf-8") as f:
            self.grammar = f.read()
        
        # Создание парсера Lark
        self.parser = Lark(
            self.grammar,
            start="start",
            parser="lalr",
            propagate_positions=True,
            maybe_placeholders=False
        )
    
    @staticmethod
    def remove_comments(text: str) -> str:
        text = re.sub(r"#[^\n]*", "", text)
        lines = [line for line in text.split('\n') if line.strip()]
        return '\n'.join(lines)
    
    def parse_text(self, text: str) -> Tree:
        try:
            clean_text = self.remove_comments(text)
            return self.parser.parse(clean_text)
        except Exception as e:
            raise SyntaxError(f"Ошибка синтаксиса: {str(e)}") from e
    
    def parse_file(self, file_path: str) -> Tree:
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Файл не найден: {file_path}")
        
        with open(file_path, "r", encoding="utf-8") as f:
            text = f.read()
        
        return self.parse_text(text)
    
    def get_grammar_info(self) -> dict:
        return {
            "grammar_file": "grammar.lark",
            "parser_type": "LALR",
            "start_symbol": "start",
            "has_comments": True,
            "version": "1.0"
        }