# src/f1/domain/models.py

from dataclasses import dataclass

@dataclass
class Driver:
    """Representa um piloto de F1"""
    name: str
    team: str
    country: str

    def __str__(self):
        return f"{self.name} ({self.team})"

@dataclass
class Lap:
    """Representa uma volta de corrida"""
    number: int
    time: str
    driver: Driver

    def __str__(self):
        return f"Lap {self.number} - {self.driver.name}: {self.time}"

@dataclass
class Meeting:
    """Representa um evento de corrida (GP)"""
    name: str
    location: str
    date: str

    def __str__(self):
        return f"{self.name} - {self.location} ({self.date})"

@dataclass
class Session:
    """Representa uma sessão (treino, qualificação, corrida)"""
    type: str
    meeting: Meeting

    def __str__(self):
        return f"{self.type} - {self.meeting.name}"

@dataclass
class FastestLapEntry:
    """Representa a volta mais rápida"""
    lap_time: str
    driver: str

    def __str__(self):
        return f"{self.driver} - {self.lap_time}"

    def __repr__(self):
        return f"FastestLapEntry(driver={self.driver}, lap_time={self.lap_time})"
