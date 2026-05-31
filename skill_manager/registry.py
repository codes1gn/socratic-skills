"""Skills registry — load, search, and describe skill metadata."""

import json
import os
from dataclasses import dataclass, field
from typing import List, Optional


@dataclass
class SkillDescriptor:
    name: str
    repo: str
    description: str
    platforms: List[str]
    version: str
    skill_file: str
    cli_entry: Optional[str]
    tags: List[str] = field(default_factory=list)

    def matches(self, query: str) -> bool:
        q = query.lower()
        return (
            q in self.name.lower()
            or q in self.description.lower()
            or any(q in t.lower() for t in self.tags)
        )


class Registry:
    def __init__(self, registry_path: str):
        self._path = registry_path
        self._skills: List[SkillDescriptor] = []
        self._load()

    def _load(self) -> None:
        if not os.path.isfile(self._path):
            raise FileNotFoundError("Registry not found: {}".format(self._path))
        with open(self._path, "r", encoding="utf-8") as f:
            data = json.load(f)
        self._skills = [
            SkillDescriptor(
                name=s["name"],
                repo=s["repo"],
                description=s["description"],
                platforms=s.get("platforms", []),
                version=s.get("version", "unknown"),
                skill_file=s.get("skill_file", ""),
                cli_entry=s.get("cli_entry"),
                tags=s.get("tags", []),
            )
            for s in data
        ]

    def list_skills(self) -> List[SkillDescriptor]:
        return list(self._skills)

    def get_skill(self, name: str) -> Optional[SkillDescriptor]:
        for s in self._skills:
            if s.name == name:
                return s
        return None

    def search_skills(self, query: str) -> List[SkillDescriptor]:
        return [s for s in self._skills if s.matches(query)]
