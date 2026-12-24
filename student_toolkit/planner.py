"""Local revision sessions with JSON persistence."""
import json
from dataclasses import dataclass, asdict, replace
from datetime import date
from pathlib import Path
from tempfile import NamedTemporaryFile
from uuid import uuid4


@dataclass(frozen=True)
class Session:
    id: str
    subject: str
    day: str
    minutes: int
    completed: bool = False

    def __post_init__(self):
        if not isinstance(self.id, str) or not self.id.strip():
            raise ValueError("Session ID is required.")
        if not isinstance(self.subject, str) or not self.subject.strip():
            raise ValueError("Subject is required.")
        if not isinstance(self.day, str):
            raise ValueError("Date must use YYYY-MM-DD.")
        try:
            if date.fromisoformat(self.day).isoformat() != self.day:
                raise ValueError()
        except ValueError as exc:
            raise ValueError("Date must use YYYY-MM-DD and be valid.") from exc
        if type(self.minutes) is not int or self.minutes < 1:
            raise ValueError("Duration must be a positive whole number of minutes.")
        if type(self.completed) is not bool:
            raise ValueError("Completion status must be true or false.")


class Planner:
    def __init__(self, path):
        self.path = Path(path)
        self.sessions = self._load()

    def _load(self):
        if not self.path.exists():
            return []
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
            if not isinstance(data, list):
                raise ValueError("Expected a list of sessions.")
            sessions = [Session(**item) for item in data]
            if len({s.id for s in sessions}) != len(sessions):
                raise ValueError("Duplicate session IDs.")
            return sessions
        except (ValueError, TypeError) as exc:
            raise ValueError(f"Invalid planner file: {self.path}. Back it up before repairing it.") from exc

    def _save(self, sessions):
        self.path.parent.mkdir(parents=True, exist_ok=True)
        temp_path = None
        try:
            with NamedTemporaryFile("w", encoding="utf-8", dir=self.path.parent,
                                    delete=False) as out:
                temp_path = Path(out.name)
                json.dump([asdict(s) for s in sessions], out, ensure_ascii=False, indent=2)
                out.write("\n")
            temp_path.replace(self.path)
        finally:
            if temp_path is not None and temp_path.exists():
                temp_path.unlink()
        self.sessions = sessions

    def add(self, subject, day, minutes):
        session = Session(uuid4().hex, subject.strip(), day, minutes)
        self._save(self.sessions + [session])
        return session

    def list(self):
        return sorted(self.sessions, key=lambda s: (s.day, s.subject.casefold(), s.id))

    def complete(self, session_id):
        if not any(s.id == session_id for s in self.sessions):
            raise ValueError("Unknown session ID.")
        self._save([replace(s, completed=True) if s.id == session_id else s for s in self.sessions])

    def delete(self, session_id):
        if not any(s.id == session_id for s in self.sessions):
            raise ValueError("Unknown session ID.")
        self._save([s for s in self.sessions if s.id != session_id])
