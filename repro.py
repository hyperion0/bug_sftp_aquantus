"""Reproduce SFTP listdir issue for SFLR1362 sub-accounts.

Reported: paramiko `listdir()` on /SFLR1362/SFL96801 and /SFLR1362/SFL96803
returns no files (only `.` and `..` via the wrapper). The same call on
/SFLR1362/SFL11362 works. Manual SFTP copy works for all three.

Usage:
    cp .env.example .env  # fill in HOST, PORT, USERNAME, PASSWORD
    uv run python repro.py
"""

import os
import tempfile

import paramiko
from dotenv import load_dotenv

load_dotenv()

HOST = os.environ["HOST"]
PORT = int(os.environ["PORT"])
USERNAME = os.environ["USERNAME"]
PASSWORD = os.environ["PASSWORD"]

TARGETS = [
    "/SFLR1362/SFL96801",  # reported broken
    "/SFLR1362/SFL96803",  # reported broken
    "/SFLR1362/SFL11362",  # control — known working
]


def main():
    tmpdir = tempfile.mkdtemp(prefix="sftp_repro_")
    print(f"Connecting to {HOST}:{PORT} as {USERNAME}")
    print(f"Tempdir: {tmpdir}")
    transport = paramiko.Transport((HOST, PORT))
    try:
        transport.connect(username=USERNAME, password=PASSWORD)
        sftp = paramiko.SFTPClient.from_transport(transport)
        if sftp is None:
            raise SystemExit("Failed to open SFTP channel")

        for target in TARGETS:
            print(f"\n--- {target} ---")
            try:
                names = sftp.listdir(target)
            except Exception as e:
                print(f"listdir() raised: {type(e).__name__}: {e}")
                continue

            print(f"listdir() returned {len(names)} entries")
            for n in names[:5]:
                print(f"  {n}")
            if len(names) > 5:
                print(f"  ... ({len(names) - 5} more)")

            sample = names[:2]
            for name in sample:
                remote = f"{target}/{name}"
                local = os.path.join(tmpdir, f"{target.strip('/').replace('/', '_')}__{name}")
                try:
                    sftp.get(remote, local)
                    size = os.path.getsize(local)
                    print(f"downloaded {remote} -> {local} ({size} bytes)")
                except Exception as e:
                    print(f"get({remote!r}) raised: {type(e).__name__}: {e}")

        sftp.close()
    finally:
        transport.close()


if __name__ == "__main__":
    main()
