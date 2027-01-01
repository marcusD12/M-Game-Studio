# Install M-Game Studio

Use a trusted copy of the [whole repository](https://github.com/marcusD12/M-Game-Studio/archive/refs/heads/main.zip). Extract it and open a terminal in the folder containing `install.py`. The smaller release ZIP is for manual installation. You need Python 3.9 or newer for the installer. No administrator access, package manager or engine is required.

## Project installation

Close editing tools that might change the destination. Replace the example path with an existing game project. Choose a separate folder from this repository.

**Windows PowerShell**

```powershell
py -3 install.py "C:\Games\MyProject"
```

**macOS or Linux**

```sh
python3 install.py "$HOME/Games/MyProject"
```

Append `--dry-run` to validate without writing. The installer checks the current archive against SHA256SUMS, compares its contents with the source tree and checks for existing skill names before copying. Checksums detect corruption. Only use source and checksums from a trusted checkout.

The command installs the skill folders under `.agents/skills/` in your project. It leaves project settings alone. Reopen the project in Codex and ask it to use game-director to outline a test for a single playable round. Check the skills list if the skill is missing. Editors, MCP connections and art assets are separate.

## Manual installation and removal

Extract the [plugin ZIP](../versions/12.0.5.zip). Copy complete folders from `skills/` into the project's `.agents/skills/`. Keep scripts and references beside each SKILL.md. Some skills refer to siblings, so install the full set when possible.

To upgrade, back up your project first. Compare installed folders with the [catalog](catalog.md), move the previous Studio folders outside the project and run the installer again. Merge any local changes from your backup. To uninstall, move only the folders you installed out of the skills directory and reopen Codex.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Python cannot open install.py | Open the repository root. The standalone plugin ZIP has no installer. |
| Source or checksum mismatch | Use a fresh repository ZIP. Git line-ending conversion or extra files in skills can change the comparison. Keep local work in a separate copy. |
| Skill already exists | Compare the named folder first. Move it only if you intend to replace it. |
| Demo is silent | Extract the files first. Open Audition.html in a Web Audio browser, interact with a cue and check the output device. |
| Full scene lacks geometry | The three scene files are separate. See the [build notes](../skills/game-director/references/river12.md). |

Run `python3 check.py` from the repository root to verify the archive set and test an isolated installation. Run `node skills/game-director/scripts/crossing_test.js` for the simulation. On Windows substitute `py -3` for `python3`. If a problem persists, [file a report](https://github.com/marcusD12/M-Game-Studio/issues/new/choose).
