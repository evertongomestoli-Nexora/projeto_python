# tests/unit/test_main.py

import pytest
from src.f1.domain.models import FastestLapEntry

def test_fastest_lap_entry_creation():
    """Testa se a classe cria uma instância corretamente"""
    lap = FastestLapEntry(lap_time="1:20.345", driver="Hamilton")
    assert lap.driver == "Hamilton"
    assert lap.lap_time == "1:20.345"

def test_fastest_lap_entry_str():
    """Testa se a representação textual contém os dados"""
    lap = FastestLapEntry(lap_time="1:20.345", driver="Hamilton")
    lap_str = str(lap)
    assert "Hamilton" in lap_str
    assert "1:20.345" in lap_str

def test_fastest_lap_entry_repr():
    """Testa se o __repr__ retorna algo útil para depuração"""
    lap = FastestLapEntry(lap_time="1:20.345", driver="Hamilton")
    lap_repr = repr(lap)
    assert "FastestLapEntry" in lap_repr
    assert "Hamilton" in lap_repr
    assert "1:20.345" in lap_repr
