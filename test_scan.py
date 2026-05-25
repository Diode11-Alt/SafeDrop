from security import scan_file
from pathlib import Path
res, reason = scan_file(Path("bypass_script.txt"))
print(f"Is Safe: {res}, Reason: {reason}")
