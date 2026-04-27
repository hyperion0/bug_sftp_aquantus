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

## Output

For each of the three folders the script prints how many entries
`paramiko.SFTPClient.listdir()` returned. Reported bug: `0` for the two new
accounts, `240` for the control. Server-side test on our side currently
returns `15`, `15`, `240` — i.e. the bug does not reproduce, suggesting it is
client-side.
