# bug_sftp_aquantus

Minimal repro for an SFTP `listdir()` issue: paramiko returns no files for
`/SFLR1362/SFL96801` and `/SFLR1362/SFL96803`, while `/SFLR1362/SFL11362`
works. Manual SFTP copy works for all three.


## Prerequisites

Install uv package manager
https://docs.astral.sh/uv/getting-started/installation/

## Run


```sh
cp .env.example .env   # fill in HOST, PORT, USERNAME and PASSWORD
uv sync
uv run python repro.py
```
