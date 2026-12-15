#!/usr/bin/env python3
"""
Exemplo prático de AppSec validado pelo GuardAI:
Mitigação de SQL Injection utilizando consultas parametrizadas (Prepared Statements)
em Python com sqlite3.
"""

import sqlite3
from typing import Optional, Tuple


def criar_banco_memoria() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE usuarios (id INTEGER PRIMARY KEY, username TEXT UNIQUE, role TEXT)"
    )
    cur.executemany(
        "INSERT INTO usuarios (username, role) VALUES (?, ?)",
        [("admin", "administrator"), ("alice", "analyst"), ("bob", "viewer")],
    )
    conn.commit()
    return conn


def buscar_usuario_seguro(
    conn: sqlite3.Connection, username: str
) -> Optional[Tuple[int, str, str]]:
    """
    Consulta segura usando placeholder '?' (Prepared Statement).
    A entrada do usuário é tratada estritamente como dado literal,
    impedindo manipulação da estrutura SQL (SQL Injection).
    """
    if not isinstance(username, str) or not username.strip():
        return None
    cur = conn.cursor()
    cur.execute(
        "SELECT id, username, role FROM usuarios WHERE username = ?",
        (username.strip(),),
    )
    return cur.fetchone()


if __name__ == "__main__":
    conexao = criar_banco_memoria()

    print("=== Teste 1: Consulta legítima ('alice') ===")
    res_valido = buscar_usuario_seguro(conexao, "alice")
    print("Resultado:", res_valido)
    assert res_valido == (2, "alice", "analyst")

    print("\n=== Teste 2: Tentativa de SQL Injection (\"' OR '1'='1\") ===")
    payload_sqli = "' OR '1'='1"
    res_sqli = buscar_usuario_seguro(conexao, payload_sqli)
    print("Resultado:", res_sqli)
    assert res_sqli is None

    print("\n[OK] SQL Injection mitigada com sucesso via Prepared Statements!")
