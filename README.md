# Neybar's dotfiles

## Installation

### Global agent skills

Run `make sync-agent-guidance` to install the shared skills and a short
[global instruction](init/agent-guidance.md) for Codex, Claude Code, Gemini CLI
and Grok. It points to [beads-init](skills/beads-init/SKILL.md) before tracker
setup, including in empty directories. The Python 3 installer preserves text
outside its marked block. Restart existing sessions to load the new guidance.
`make install` includes this step. Direct shell commands remain unchanged.

Run `make sync-skills` to install [beads-init](skills/beads-init/SKILL.md), [endsession](skills/endsession/SKILL.md) and
[refine-bd](skills/refine-bd/SKILL.md) into `~/.agents/skills` and link individual skills from
`~/.claude/skills` and `~/.grok/skills`. The first directory holds the files. Later
directories get links. Matching copies are backed up beside the skills directory.
If a secondary copy differs, sync stops so you can reconcile it. To override the destinations, use a colon-separated list, e.g.
`make sync-skills SKILL_DIRS="$HOME/.agents/skills:$HOME/.other/skills"`.

Add global skills under `skills/<name>/SKILL.md`. Run `make test-skills` to check the
installation in a temporary directory. `make install` runs `sync-skills` independently
of `sync-claude`. Project-only skills stay in `.agents/skills/`.

Run `make test-beads` for read-only checks against the project tracker. Set `BD` to
a compatible executable if the installed CLI expects a different schema.

Ask your agent to run `refine-bd` with an issue ID or `endsession` when wrapping up.
For example, use `/endsession` in Claude Code or `$endsession` in Codex.

### ZSH

The dotfiles use ZSH with [oh-my-zsh](https://ohmyzsh.sh/). To get started, install oh-my-zsh:

```sh
sh -c "$(curl -fsSL https://raw.githubusercontent.com/ohmyzsh/ohmyzsh/master/tools/install.sh)"
```

#### Machine-specific ZSH Configuration

To keep local changes separate from the tracked dotfiles, use `~/.zshrc.local`. This file is sourced by `.zshrc` before oh-my-zsh loads, so you can:

- **Add machine-specific PATH entries**:
  ```bash
  export PATH="$HOME/.local/bin:$PATH"
  ```

- **Add local plugins without modifying the repo**:
  ```bash
  plugins+=(nvm docker kubectl)
  ```

- **Add custom ZSH functions and aliases** in `~/Projects/dotfiles/zsh_custom/` with a `.local.zsh` suffix (e.g., `functions.local.zsh`) — these are ignored by git and only loaded on your machine.

### Using Git and the bootstrap script

You can clone the repository wherever you want. (I like to keep it in `~/Projects/dotfiles`, with `~/dotfiles` as a symlink.) The Makefile will pull in the latest version and copy the files to your home folder.

```sh
git clone https://github.com/neybar/dotfiles.git && cd dotfiles && make install
```

To update, `cd` into your local `dotfiles` repository and then:

```sh
make update
```

#### Available Make targets

- **`make diff`** — Preview which files would be changed (quick summary)
- **`make diff-long`** — Show detailed diffs of all changes before applying them
- **`make copy`** — Copy dotfiles to home directory without running installers
- **`make install`** — Run `make copy`, clone oh-my-zsh plugins/themes, install/update agent-sudo, update vim plugins, and configure git
- **`make update`** — Pull latest dotfiles and run `make install`, then pull latest oh-my-zsh plugins/themes
- **`make update-omz`** — Pull latest commits in the powerlevel10k and zsh-syntax-highlighting clones
- **`make bootstrap-omz`** — Clone oh-my-zsh plugins/themes if missing (run automatically by `make install`)
- **`make install-agent-sudo`** — Install [agent-sudo](agent-sudo/README.md) now if it's missing or out of date: shows the diff and asks before installing as root. `make install`/`make update` already do this when it's missing or out of date (asking for your sudo password only then; skip with `SKIP_AGENT_SUDO=1`). agent-sudo lets AI agents run sudo commands after you approve each one in a prompt that shows the exact command. `make copy` also installs a `sudo` shim in `~/bin`, ahead of `/usr/bin/sudo` in PATH, that routes sudo from agents to it.
- **`make test-agent-sudo`** — Run the agent-sudo rule tests (no root needed)

If you're making local changes and just want to copy files into place:
```sh
make diff        # Review changes first
make diff-long   # See detailed diffs if needed
make copy        # Apply the changes
```

### Git-free install

To install these dotfiles without Git:

```sh
cd; curl -#L https://github.com/neybar/dotfiles/tarball/master | tar -xzv --strip-components 1 --exclude={README.md,Makefile,LICENSE-MIT.txt}
```

To update later on, just run that command again. (`make` won't work for the git-free install very well)

### Specify the `$PATH`

Edit `~/.zshrc.local` to add machine-specific PATH entries. Since `.zshrc.local` is sourced before oh-my-zsh loads, you can set PATH variables that affect your shell:

```bash
export PATH="$HOME/utils:$PATH"
```

### Add custom commands without creating a new fork

Use `~/.zshrc.local` to add custom commands, aliases, and environment variables without forking the repository. See the examples above in the ZSH section.

For machine-specific custom ZSH scripts, place files in `~/Projects/dotfiles/zsh_custom/` with a `.local.zsh` suffix — these are git-ignored and won't be committed.

#### Machine-specific Git Configuration

During `make install`, you'll be prompted for your Git user name and email if they aren't already set. This setup also configures Git to include the `.gitconfig` file from your dotfiles repository, allowing you to:

- **Keep custom Git commands and aliases synced** across all your machines
- **Keep machine-specific settings separate** (user name, email, signing keys, etc.)

Your `~/.gitconfig` contains your local, machine-specific settings. The dotfiles `.gitconfig` is automatically included via Git's `include.path` feature, so your custom aliases and commands are available in every repository.

If you need to update the include path after installation:
```bash
git config --global include.path ~/Projects/dotfiles/.gitconfig
```

If you want to maintain your own customizations long-term, consider [forking this repository](https://github.com/neybar/dotfiles/fork).

### Sensible OS X defaults

When setting up a new Mac, you may want to set some sensible OS X defaults:

```bash
./.osx
```

*Note*: I haven't run the `.osx` script for a while.  I mostly keep it for reference so I can apply settings when needed.  Not all of the settings in this file are needed.

### Install Homebrew formulae

When setting up a new Mac, you may want to install some common [Homebrew](http://brew.sh/) formulae (after installing Homebrew, of course):

```bash
brew update
brew upgrade
brew bundle ~/Brewfile
```

After getting homebrew setup, you can maintain your brews with

```bash
brewski
```

This will run homebrews' `update`, `upgrade`, `cu`, and then `cleanup` commands

## Feedback

Suggestions/improvements
[welcome](https://github.com/neybar/dotfiles/issues)!

## Thanks to…

* Forked from (https://github.com/mathiasbynens/dotfiles)
* @ptb and [his _OS X Lion Setup_ repository](https://github.com/ptb/Mac-OS-X-Lion-Setup)
* [Ben Alman](http://benalman.com/) and his [dotfiles repository](https://github.com/cowboy/dotfiles)
* [Chris Gerke](http://www.randomsquared.com/) and his [tutorial on creating an OS X SOE master image](http://chris-gerke.blogspot.com/2012/04/mac-osx-soe-master-image-day-7.html) + [_Insta_ repository](https://github.com/cgerke/Insta)
* [Cãtãlin Mariş](https://github.com/alrra) and his [dotfiles repository](https://github.com/alrra/dotfiles)
* [Gianni Chiappetta](http://gf3.ca/) for sharing his [amazing collection of dotfiles](https://github.com/gf3/dotfiles)
* [Jan Moesen](http://jan.moesen.nu/) and his [ancient `.bash_profile`](https://gist.github.com/1156154) + [shiny _tilde_ repository](https://github.com/janmoesen/tilde)
* [Lauri ‘Lri’ Ranta](http://lri.me/) for sharing [loads of hidden preferences](http://osxnotes.net/defaults.html)
* [Matijs Brinkhuis](http://hotfusion.nl/) and his [dotfiles repository](https://github.com/matijs/dotfiles)
* [Nicolas Gallagher](http://nicolasgallagher.com/) and his [dotfiles repository](https://github.com/necolas/dotfiles)
* [Sindre Sorhus](http://sindresorhus.com/)
* [Tom Ryder](http://blog.sanctum.geek.nz/) and his [dotfiles repository](https://github.com/tejr/dotfiles)
* [Kevin Suttle](http://kevinsuttle.com/) and his [dotfiles repository](https://github.com/kevinSuttle/dotfiles) and [OSXDefaults project](https://github.com/kevinSuttle/OSXDefaults), which aims to provide better documentation for [`~/.osx`](http://mths.be/osx)
* [Haralan Dobrev](http://hkdobrev.com/)

* anyone who [contributed a patch](https://github.com/mathiasbynens/dotfiles/contributors) or [made a helpful suggestion](https://github.com/mathiasbynens/dotfiles/issues)
