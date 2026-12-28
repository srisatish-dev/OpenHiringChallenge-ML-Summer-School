"""Day 2: Verify Python, Jupyter, and Git environment."""

import importlib.metadata
import platform
import subprocess
import sys


def get_command_version(cmd: list[str]) -> str:
    """Run a version command and return its first output line."""
    try:
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        return result.stdout.strip().splitlines()[0]
    except Exception as exc:
        return f"Unavailable ({exc})"


def get_package_version(pkg_name: str) -> str:
    """Return installed package version or 'Not installed'."""
    try:
        return importlib.metadata.version(pkg_name)
    except importlib.metadata.PackageNotFoundError:
        return "Not installed"


def main() -> None:
    """Print environment verification report."""
    print("Day 2 Environment Verification")
    print("=" * 40)
    print(f"OS           : {platform.system()} {platform.release()} ({platform.machine()})")
    print(f"Python       : {sys.version.split()[0]}")
    print(f"Executable   : {sys.executable}")
    print(f"Git          : {get_command_version(['git', '--version'])}")
    print("\nJupyter Packages:")
    for pkg in ("jupyterlab", "notebook", "ipykernel", "nbconvert", "nbformat"):
        print(f"  - {pkg:<12}: {get_package_version(pkg)}")


if __name__ == "__main__":
    main()
