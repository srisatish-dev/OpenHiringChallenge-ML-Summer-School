import platform
import subprocess
import sys

git_ver = subprocess.run(["git", "--version"], capture_output=True, text=True).stdout.strip()
jup_ver = subprocess.run([sys.executable, "-m", "jupyter", "--version"], capture_output=True, text=True).stdout.strip()

print("Day 2 Environment Verification")
print("OS:", platform.system(), platform.release())
print("Python:", sys.version.split()[0])
print("Git:", git_ver)
print("Jupyter:")
print(jup_ver)
