from dataclasses import dataclass
from typing import Optional


@dataclass
class Symbol:
    name: str
    symbol_type: str  # "quptys", "daor", "kessa" (ou "int", "float", "string")
    line: int = 0


class SymbolTable:

    def __init__(self) -> None:
        # Cada nível da lista é um dicionário {nome_simbolo: Symbol}
        self._scopes: list[dict[str, Symbol]] = [{}]

    def enter_scope(self) -> None:
        self._scopes.append({})

    def exit_scope(self) -> None:
        if len(self._scopes) > 1:
            self._scopes.pop()

    def declare(self, name: str, symbol_type: str, line: int = 0) -> bool:
        current_scope = self._scopes[-1]
        if name in current_scope:
            return False

        current_scope[name] = Symbol(name=name, symbol_type=symbol_type, line=line)
        return True

    def lookup(self, name: str) -> Optional[Symbol]:
        for scope in reversed(self._scopes):
            if name in scope:
                return scope[name]
        return None