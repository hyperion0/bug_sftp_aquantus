# bug_sftp_aquantus

Minimal repro for an SFTP `listdir()` issue: paramiko returns no files for
`/SFLR1362/SFL96801` and `/SFLR1362/SFL96803`, while `/SFLR1362/SFL11362`
works. Manual SFTP copy works for all three.

## Run

```sh
cp .env.example .env   # fill in HOST and PASSWORD
uv sync
uv run python repro.py
```
