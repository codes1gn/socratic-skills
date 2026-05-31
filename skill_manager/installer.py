"""Platform installer — copies SKILL.md to Cursor/Copilot/Claude dirs."""

import os
import shutil
from pathlib import Path
from typing import List, Optional

from skill_manager.registry import SkillDescriptor

PLATFORM_DIRS = {
    "cursor": Path.home() / ".cursor" / "skills",
    "copilot": Path.home() / ".copilot" / "skills",
    "claude": Path.home() / ".claude" / "skills",
}

ALL_PLATFORMS = list(PLATFORM_DIRS.keys())


class InstallError(Exception):
    pass


class Installer:
    def __init__(self, base_dir: str, dry_run: bool = False):
        self._base = Path(base_dir)
        self._dry_run = dry_run

    def install(
        self, descriptor: SkillDescriptor, platforms: Optional[List[str]] = None
    ) -> List[str]:
        """Install skill to target platform dirs. Returns list of installed paths."""
        targets = platforms or descriptor.platforms
        installed = []

        src = self._base / descriptor.skill_file
        if not src.is_file():
            raise InstallError("Skill file not found: {}".format(src))

        for platform in targets:
            if platform not in PLATFORM_DIRS:
                raise InstallError("Unknown platform: {}".format(platform))
            dst_dir = PLATFORM_DIRS[platform] / descriptor.name
            dst_file = dst_dir / "SKILL.md"

            if self._dry_run:
                print("[dry-run] Would install {} → {}".format(src, dst_file))
            else:
                dst_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy2(str(src), str(dst_file))
                print("  \u2713 Installed {} \u2192 {}".format(descriptor.name, dst_dir))

            installed.append(str(dst_file))

        return installed

    def install_all(
        self, skills: List[SkillDescriptor], platforms: Optional[List[str]] = None
    ) -> dict:
        """Install all skills. Returns {skill_name: [installed_paths]}."""
        results = {}
        for skill in skills:
            try:
                paths = self.install(skill, platforms)
                results[skill.name] = {"status": "ok", "paths": paths}
            except InstallError as e:
                results[skill.name] = {"status": "error", "error": str(e)}
        return results
