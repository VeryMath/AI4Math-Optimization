# Optional OpenCode V2 version-check hook

The normal Skill instructions work without installing a manager. OpenCode V2
users can optionally load this plugin from the existing optimization checkout.
It registers a native `execute.after` hook for the `skill` tool, checks the
resolved Skill source before the model proceeds, and appends the result to the
tool output. It performs no update or checkout.

Merge this entry into your OpenCode `opencode.json` configuration (use real
absolute paths; preserve other plugins):

```json
{
  "plugins": [
    {
      "package": "/absolute/path/AI4Math-Optimization/hooks/opencode",
      "options": {
        "repositoryRoots": [
          "/absolute/path/AI4Math-Paper-Reading",
          "/absolute/path/AI4Math-Lean-Agents"
        ],
        "python": "python3"
      }
    }
  ]
}
```

Only explicitly configured, trusted VeryMath checkouts are checked; the
optimization checkout containing the plugin is included automatically.
On Windows, set `python` to the available Python 3.10+ executable.

For one research task, set the optional `taskDirectory` to an absolute
directory outside all installed repositories. The hook can then reuse a pinned
record. Without this option the hook performs an informational version check;
the Skill instruction still requires recording the chosen version for the task.
Use a separate task directory for each independent research task.

The plugin does not modify installed Skills, change Git branches, or install
dependencies. Update only after user approval and never overwrite local
changes. A changed pinned version must stop use in that task.

Target API: OpenCode V2.5.0. Codex and other hosts without a Skill load event
continue to use the checks in SKILL.md.

Upstream interface: https://opencode.ai/docs/build/plugins/server/
