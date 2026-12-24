---
name: endsession
description: Wrap up a session when explicitly asked to run endsession or prepare a session handoff. Update shared knowledge, reconcile memories and record unfinished work.
---

# End of session

Run only on an explicit request, such as `/endsession`, `$endsession` or “run endsession”.
James may be leaving immediately. Make the handoff useful to a different agent with no access
to this conversation. Announce each change briefly, work within existing permissions and finish
with one short report. Keep quick sessions proportionate.

## 1. Review the session

**In Beads projects**, follow the project connection and identity rules from step 4 first.
Beads is shared project memory. Before proceeding, verify a live issue query and read
related issues and `bd memories <keyword>`. A startup hook or failed search cannot establish
that no history exists. On failure, check connectivity, authentication and client compatibility.
Try a matching CLI for schema skew and retry the query. Never create a substitute database
or migrate a shared one without approval. If still blocked, pause dependent work, explain the
specific remedy and list pending operations. After recovery, reread state before retrying writes
to avoid duplicates. Verify saved changes by reading them back.

Go back over the whole conversation (and any compaction summary) and list for yourself:

- **Facts learned**: names, places, dates, paths, settings, decisions James made.
- **Preferences and corrections**: anything James told you to do differently, or confirmed you did right. These
  matter most; he finds re-teaching annoying.
- **Workflow changes**: new or changed scripts, tools, folder layouts, conventions.
- **Status**: what got finished, what is in progress, what is waiting on him.
- **Beads issues** (if the project uses Beads: a `.beads/` directory, or its agent docs say so): every
  issue this session created, claimed, worked on, closed or discussed, and any that should exist but don't.
- **Loose ends**: promised next steps, unanswered questions, pending approvals, staging or temp files, background
  tasks still running, failed checks.

## 2. Update the documentation

Read the applicable project instructions and follow their pointers to shared documentation
(e.g. `AGENTS.md`, `README.md` or a project log). Check harness-specific instructions for local
rules. Put shared knowledge in the project's canonical location so other agents can find it.

- Put each item from step 1 where a future agent would look for it: the section that covers that topic, a
  status table, a "done" row, an open-items list. Edit existing text rather than appending duplicates, and fix
  anything the session proved wrong.
- Match the file's existing style, terseness and dating (e.g. "(James, 2026-11-02)").
- Keep paired copies in sync when the project asks for it (e.g. an AGENTS.md mirrored in memory).
- Don't create a new doc file unless the project has nowhere suitable; if so, ask first.
- Don't record what git history or the code itself already shows, or chatter that only mattered in this session.
- In a Beads project, tasks, status and open items live in Beads (step 4), not in docs: never add a markdown
  TODO, status table or open-items list. Docs still get facts, conventions and workflow changes.

## 3. Save, refine and purge memories

Use the project's designated store for project knowledge. In Beads projects, check
`bd memories <keyword>` before using `bd remember` for durable project facts. Use
`bd forget` for obsolete entries when authorized. Apply the connection and identity
rules in step 4 to all Beads operations.

For personal preferences and cross-project feedback, use the current agent's supported
memory interface if writable. Follow its own scope, format and indexing rules. If memory
is unavailable or read-only, include any important unsaved feedback in the report.
Never invent a memory directory, edit another agent's private store or put personal
details in shared project files.

- Save durable corrections with the reason and how to apply them. Include useful resource
  pointers and use absolute dates.
- Check relevant existing entries against current files, paths, flags and commands.
  Update in place, avoid duplicates and retire superseded or completed one-off entries
  when permitted. Keep any required index consistent.
- Verify changes where possible. Distinguish proposed changes from saved ones.

## 4. Handle unfinished work

For each loose end from step 1, decide:

- **Small and safe, nothing to decide**: just do it now, and say so.
- **Clear next step, nothing to decide**: write it in the project's designated tracker or open-items section (in a Beads
  project, a Beads issue instead; see below) with enough context to resume cold (what, where it stands, the exact next command or question, what's waiting on whom).
- **Needs James's call**: batch up to four self-contained questions using the available
  question tool or plain chat. Record answers when available. If unanswered, leave the
  decision open with enough context to resume and finish the rest of the handoff.
- **Something he asks you to finish now**: do it, then update the docs again.

**In a Beads project**, record work in Beads, not docs. Follow the project's Beads rules (agent docs and
`bd prime`, including any env vars and `--actor`), then:

- **Finished**: `bd close <id> --reason="..."` (what was done, how it was verified).
- **In progress or paused**: `bd update <id> --notes="..."` with where it stands and the exact next step, so
  someone can resume cold. If nobody will continue it soon, `bd unclaim <id>`.
- **New loose ends and follow-ups**: `bd create` with why, what, where and done-when, plus `bd dep add` for
  real blockers. Don't leave them only in the chat.
- **Session close protocol**: run the close steps the project's `bd prime` output lists (tests,
  `git status`, and any Beads sync it requires), and nothing it forbids. The project's own agent docs
  win over `bd prime` on any conflict: some projects use a shared server with no sync
  step (no `bd dolt push`) or forbid committing JSONL exports.
- **Verify the writes landed**: `bd show <id>` on what you changed. Confirm memory changes with
  `bd memories <keyword>`. If synchronization fails, follow step 1 and mark the handoff incomplete.

Don't start destructive, irreversible or outward-facing actions (deleting, publishing, sending, copying to a
server) on the strength of this skill alone; those still need his explicit go-ahead.
Don't leave work stranded on him: no new branch or commit waiting for his push or review unless the report says
so plainly at the top. In a repo that takes changes through PRs, mention doc edits before committing them.
Stop any background task you started that is no longer needed, and mention any you leave running.

## 5. Report

Reply briefly:

- Docs updated: file and one line on what changed.
- Memories: added / updated / deleted (by name), including `bd remember`/`bd forget` in Beads projects.
- Beads: issues closed, updated, created or unclaimed (by id), and the close-protocol steps run.
- Open items recorded, and where.
- Anything still waiting on James.

If nothing needed changing in a section, say so in one line rather than skipping it silently.
