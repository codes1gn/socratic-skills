"""sk — Skills manager CLI for AI agents."""

import argparse
import os
import sys
from pathlib import Path

from skill_manager import __version__
from skill_manager.registry import Registry
from skill_manager.installer import Installer, ALL_PLATFORMS
from skill_manager.tester import Tester


def _get_base_dir() -> str:
    return os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _get_registry(base_dir: str) -> Registry:
    return Registry(os.path.join(base_dir, "skills-registry.json"))


# ---------------------------------------------------------------------------
# Command handlers
# ---------------------------------------------------------------------------

def cmd_list(args, base_dir: str) -> int:
    reg = _get_registry(base_dir)
    skills = reg.list_skills()
    if not skills:
        print("No skills registered.")
        return 0

    header = "{:<20} {:<10} {:<40} {}".format("NAME", "VERSION", "DESCRIPTION", "PLATFORMS")
    print(header)
    print("-" * len(header))
    for s in skills:
        platforms = ", ".join(s.platforms)
        desc = s.description[:38] + ".." if len(s.description) > 40 else s.description
        print("{:<20} {:<10} {:<40} {}".format(s.name, s.version, desc, platforms))
    return 0


def cmd_info(args, base_dir: str) -> int:
    reg = _get_registry(base_dir)
    s = reg.get_skill(args.skill)
    if s is None:
        print("Error: skill '{}' not found.".format(args.skill))
        return 1

    print("Name       : {}".format(s.name))
    print("Version    : {}".format(s.version))
    print("Repo       : {}".format(s.repo))
    print("Description: {}".format(s.description))
    print("Platforms  : {}".format(", ".join(s.platforms)))
    print("CLI entry  : {}".format(s.cli_entry or "N/A"))
    print("Tags       : {}".format(", ".join(s.tags) or "none"))
    skill_file = os.path.join(base_dir, s.skill_file)
    print("SKILL.md   : {}".format(skill_file))
    return 0


def cmd_install(args, base_dir: str) -> int:
    reg = _get_registry(base_dir)
    s = reg.get_skill(args.skill)
    if s is None:
        print("Error: skill '{}' not found.".format(args.skill))
        return 1

    platforms = [args.platform] if args.platform else None
    installer = Installer(base_dir, dry_run=args.dry_run)
    try:
        paths = installer.install(s, platforms)
        if not args.dry_run:
            print("Installed {} skill(s) to {} location(s).".format(s.name, len(paths)))
    except Exception as e:
        print("Error: {}".format(e))
        return 1
    return 0


def cmd_install_all(args, base_dir: str) -> int:
    reg = _get_registry(base_dir)
    skills = reg.list_skills()
    platforms = [args.platform] if args.platform else None
    installer = Installer(base_dir, dry_run=args.dry_run)
    results = installer.install_all(skills, platforms)

    ok = sum(1 for r in results.values() if r["status"] == "ok")
    err = sum(1 for r in results.values() if r["status"] == "error")
    for name, r in results.items():
        if r["status"] == "error":
            print("  \u2717 {} — {}".format(name, r["error"]))
    print("\nInstalled: {}/{}".format(ok, len(results)))
    return 0 if err == 0 else 1


def cmd_update(args, base_dir: str) -> int:
    import subprocess
    print("Updating git submodules...")
    try:
        result = subprocess.run(
            ["git", "submodule", "update", "--remote", "--merge"],
            cwd=base_dir,
            capture_output=True,
            text=True,
        )
        if result.returncode == 0:
            print("Submodules updated.")
        else:
            print("git error: {}".format(result.stderr.strip()))
            return 1
    except FileNotFoundError:
        print("Error: git not found in PATH.")
        return 1
    return 0


def cmd_search(args, base_dir: str) -> int:
    reg = _get_registry(base_dir)
    results = reg.search_skills(args.query)
    if not results:
        print("No skills found for '{}'.".format(args.query))
        return 0
    for s in results:
        print("{} — {} (v{})".format(s.name, s.description, s.version))
    return 0


def cmd_test(args, base_dir: str) -> int:
    tester = Tester(base_dir)
    batch = getattr(args, "batch", False)
    skill_filter = getattr(args, "skill", None)

    n_workers = 8 if batch else 1
    n_runs = 10 if batch else 1

    print("Running tests{}...".format(" (batch mode)" if batch else ""))
    result = tester.run(
        skill_filter=skill_filter,
        n_workers=n_workers,
        n_runs=n_runs,
        batch=batch,
    )

    print("\nResults: {}/{} passed ({:.1f}%) in {:.2f}s".format(
        result.passed, result.total, result.pass_rate, result.elapsed
    ))

    if result.failed > 0:
        print("\nFailed checks:")
        for sr in result.scenarios:
            for c in sr.checks:
                if not c.passed:
                    print("  FAIL [{}/{}] {}: {}".format(sr.scenario, sr.skill, c.name, c.reason))

    return 0 if result.failed == 0 else 1


# ---------------------------------------------------------------------------
# Main
# ---------------------------------------------------------------------------

def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="sk",
        description="Skills manager for AI agents (Cursor + GitHub Copilot)",
    )
    parser.add_argument("--version", action="version", version="sk {}".format(__version__))

    sub = parser.add_subparsers(dest="command", metavar="COMMAND")

    # list
    sub.add_parser("list", help="List all registered skills")

    # info
    info = sub.add_parser("info", help="Show skill details")
    info.add_argument("skill", help="Skill name")

    # install
    install = sub.add_parser("install", help="Install a skill to platform dirs")
    install.add_argument("skill", help="Skill name")
    install.add_argument("--platform", choices=ALL_PLATFORMS, help="Target platform")
    install.add_argument("--dry-run", action="store_true", help="Show what would be installed")

    # install-all
    install_all = sub.add_parser("install-all", help="Install all skills")
    install_all.add_argument("--platform", choices=ALL_PLATFORMS, help="Target platform")
    install_all.add_argument("--dry-run", action="store_true", help="Show what would be installed")

    # update
    sub.add_parser("update", help="Update all git submodules")

    # search
    search = sub.add_parser("search", help="Search skills by name/description/tag")
    search.add_argument("query", help="Search query")

    # test
    test = sub.add_parser("test", help="Run integration tests")
    test.add_argument("skill", nargs="?", help="Specific skill to test")
    test.add_argument("--batch", action="store_true", help="Run batch subagent tests (8400 checks)")

    return parser


def main() -> None:
    parser = build_parser()
    args = parser.parse_args()

    if args.command is None:
        parser.print_help()
        sys.exit(0)

    base_dir = _get_base_dir()

    handlers = {
        "list": cmd_list,
        "info": cmd_info,
        "install": cmd_install,
        "install-all": cmd_install_all,
        "update": cmd_update,
        "search": cmd_search,
        "test": cmd_test,
    }

    handler = handlers.get(args.command)
    if handler is None:
        print("Unknown command: {}".format(args.command))
        sys.exit(1)

    sys.exit(handler(args, base_dir))


if __name__ == "__main__":
    main()
