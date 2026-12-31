---
name: beads-init
description: Before initializing Beads, setting up a tracker for a new project, or running bd init, use the shared Dolt server without creating a Git repository or committing files.
---

# Initialize a standalone Beads tracker

## Check the workspace

1. Confirm the project directory and intended issue prefix. Check for existing
   `.beads`, inherited `BEADS_DIR`, parent workspaces and Git worktrees. If a
   tracker already exists, verify it with `bd dolt show` and `bd ready`. Stop
   on conflicts. Never reinitialize a tracker to troubleshoot connectivity.
2. Check `command -v bd` and `bd version` against the infrastructure checkout's
   `dolt/README.md`. Look for the checkout under `~/Projects/docker-services`.
   Use its current deployment instructions. Do not guess a host or change grants
   globally. If it is unavailable, ask for the infrastructure location.
3. Load the trusted shared client settings from the dotfiles checkout's
   `zsh_custom/beads.zsh` in zsh if needed. Set `BEADS_ACTOR` to the actual
   agent and short hostname. Require verified TLS, server mode and auto-start
   disabled. Do not print credentials, enable tracing or use credential commands.
4. Confirm the prefix is unused on the server. For an authorized new database,
   run `./scripts/dolt-add-db.sh "$prefix"` in the deployment checkout on the
   server. Use one database per project. If the server cannot be reached,
   report the blocker. Never switch to local storage or force a migration.

## Initialize once from the project root

Set `prefix` to the provisioned name. Supply the password for this process
from the matching section of the private, mode-600 Beads credentials file.
For example, in a trusted shell with tracing disabled:

```sh
(
  set -eu
  umask 077
  : "${prefix:?}" "${BEADS_DOLT_SERVER_HOST:?}" "${BEADS_DOLT_SERVER_PORT:?}" "${BEADS_DOLT_SERVER_USER:?}"
  test ! -e .beads
  test "${BEADS_DOLT_SERVER_TLS:-}" = 1
  test "${BEADS_DOLT_AUTO_START:-}" = 0
  unset BEADS_DOLT_CREDENTIAL_COMMAND BEADS_DB BEADS_DOLT_SERVER_SOCKET
  password=$(awk -v section="[$BEADS_DOLT_SERVER_HOST:$BEADS_DOLT_SERVER_PORT]" '
    /^\[/ { active = ($0 == section) }
    active && /^[[:space:]]*password[[:space:]]*=/ {
      sub(/^[^=]*=[[:space:]]*/, ""); sub(/[[:space:]]+$/, ""); print; exit
    }' "$HOME/.config/beads/credentials")
  test -n "$password"
  BEADS_DIR="$PWD/.beads" BEADS_DOLT_PASSWORD="$password" bd init \
    --server --external --server-tls --server-host "$BEADS_DOLT_SERVER_HOST" \
    --server-port "$BEADS_DOLT_SERVER_PORT" --server-user "$BEADS_DOLT_SERVER_USER" \
    --prefix "$prefix" --database "$prefix" --non-interactive \
    --stealth --skip-hooks --skip-agents
)
```

## Verify

Confirm the intended server, database and TLS with `bd dolt show`, then run
`bd dolt test` and `bd ready`. Ensure `dolt_server_tls` is true in
`.beads/metadata.json` for clients without shell settings. Verify no new Git
repository, commit or tracked edits. Keep existing Git history intact.

In [Beads 1.4.2](https://github.com/gastownhall/beads/blob/581c4b783230bee1a89d4f4818922f19881697cc/cmd/bd/init.go#L1394-L1409),
explicit `BEADS_DIR` prevents automatic Git creation. Scope it to this command.
`--stealth` prevents the bootstrap commit and tracked ignore edits. It may
write local Git excludes in existing repositories. External Dolt alone does
neither. Do not run `bd dolt push` or `pull` against this shared setup.
