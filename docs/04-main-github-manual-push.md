# 04 — Manual GitHub sync guide (sanitized edition)

<!-- print:omit -->
[Handbook](../README.md) · [English–Chinese edition](04-main-github-manual-push.zh-CN.md) · [Bilingual PDF](print/04-main-github-manual-push.zh-CN.pdf)
<!-- /print:omit -->

Updated: 2026-12-18

This edition omits internal project names, organization details, and dedicated environment names. The walkthrough and supplied screenshot retain this handbook's local folder path to make the steps concrete; use your own checkout path on another computer. The original internal Markdown and PDF guides remain local and are excluded from Git commits.

The example repository is `HainanW/research-coding-handbook`. GitHub stores files that have been committed and pushed; ignored local originals are not automatically backed up there.

## Table of Contents

- [1. Open the repository and check the remote](#section-1) · [1.3. Download on another computer and AI prompt](#section-1-3)
- [2. Get updates from GitHub](#section-2) · [2.1. Fast-forward](#section-2-1) · [2.2. Merge diverged histories](#section-2-2)
    - [2.3. GitHub → this computer: commands and AI prompt](#section-2-3)
- [3. Review, stage, and commit](#section-3) · [3.1. Save vs. stage](#section-3-1) · [3.2. Review](#section-3-2)
    - [3.3. Keep local files out of Git with .gitignore](#section-3-3)
- [4. Push to GitHub](#section-4) · [4.1. Codex / Claude Code prompt](#section-4-1)
- [5. Verify synchronization](#section-5)
- [6. Directory ownership errors](#section-6)
- [7. Troubleshooting](#section-7)
- [8. Future work: practice without AI](#section-8)
- [Complete references](#references)

**Command labels:** `# PowerShell` identifies the shell and is a comment you may copy with the commands. AI prompts and diagrams remain plain text.

<a id="section-1"></a>

## 1. Open the repository and check the remote

### 1.1. What does “open PowerShell in the project folder” mean?

It means **open a PowerShell command window and set its current working directory to your project folder**. Git uses that location to find the repository you want to work with. For this handbook, the project folder is `research-coding-handbook`, containing `README.md`, `docs`, and `examples`.

In VS Code, follow these steps:

1. Select **Terminal → New Terminal**. A panel for entering commands opens below the editor. If it uses another shell, select **PowerShell** from the dropdown beside the **+** button.

2. Enter the `cd` command below and press **Enter**. It uses the folder shown in the screenshot; replace the quoted path if your copy is elsewhere.

3. Enter `Get-Location` and press **Enter**. Check that its `Path` output is your `research-coding-handbook` folder.

4. Enter `git status` and press **Enter**. It reports the repository's changes; it does not commit or upload files.

Enter these commands one at a time in the terminal:

```powershell
# PowerShell
cd "C:\Users\Hainan\Dropbox\02_Research\research-coding-handbook"
Get-Location
git status
```

`cd` is an alias for `Set-Location`: it changes the current working directory without moving any files. Quotation marks keep a path containing spaces together. Enter commands in the **terminal panel**, not in a `.py` or `.md` file. The leading `PS ...>` is PowerShell's prompt; you do not type it yourself.

<figure>
<img src="images/04-01 GitHub Command.png" alt="VS Code PowerShell terminal showing cd, Get-Location, and git status." width="480" style="display:block; width:60%; max-width:480px; height:auto; margin:0 auto;">
<figcaption>
<p>Figure 1. Change to the project folder with <code>cd</code>, confirm the location with <code>Get-Location</code>, and inspect changes with <code>git status</code>. This is the state when the screenshot was taken; your file list may differ. <a href="images/04-01 GitHub Command.png">View the full-size screenshot</a>.</p>
</figcaption>
</figure>

Read the screenshot as follows:

- `Path` confirms the project directory, and `On branch main` identifies the current branch.

- `Changes not staged for commit` means there are changes that have not been staged. `up to date with 'origin/main'` compares commits with the locally recorded remote branch; it does not mean the working folder has no changes or that Git has just checked GitHub.

- After this handbook's filename changes, old tracked paths appear as `deleted`, while new paths may appear under `Untracked files` farther down the full output. Check that the new `NN-main-…` files exist and review the complete list; an old path marked `deleted` alone does not mean its content was lost.

### 1.2. Check the repository and remote

Once PowerShell is in the project folder, run these commands individually:

```powershell
# PowerShell
git status
git remote -v
git branch --show-current
```

For this repository, `origin` should point to `https://github.com/HainanW/research-coding-handbook.git`, and the branch is `main`.

<a id="section-1-3"></a>

### 1.3. First download on another computer

On another computer, download the repository from its intended parent directory:

```powershell
# PowerShell
git clone https://github.com/HainanW/research-coding-handbook.git
cd research-coding-handbook
```

The clone destination must not exist or must be empty. If a directory already contains files, compare, back up, and reconcile them first instead of overwriting them.

**Use Codex or Claude Code:** on the other computer, use a local session with Git, command execution, and access to the destination. Paste this request into the **assistant's conversation**. Replace `C:\Work\research-coding-handbook` with your intended folder.

```text
Clone this repository onto this computer:
https://github.com/HainanW/research-coding-handbook.git
Destination: C:\Work\research-coding-handbook
Check Git and the destination first. Preserve any existing files.
If this repository is already there, inspect its status before updating;
do not overwrite local changes or clone a second copy inside it.
Afterward, report the folder, origin URL, branch, and commit ID.
Download the repository only; do not install dependencies or run examples.
```

Check the reported folder and `origin`. Cloning downloads published files and history; installing or updating the handbook skill is a separate step in [chapter 09](09-main-codex-skills.md).

**Section references:** [VS Code terminal basics](https://code.visualstudio.com/docs/terminal/basics) · [PowerShell current location](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-current-location) · [Git status](https://git-scm.com/docs/git-status) · [Git clone](https://git-scm.com/docs/git-clone) · [OpenAI prompting guidance](https://learn.chatgpt.com/docs/prompting) · [Claude Code overview](https://code.claude.com/docs/en/overview).

<a id="section-2"></a>

## 2. Get updates from GitHub

First check that there are no pending file changes. A **clean working tree** means no uncommitted changes to tracked files, no staged changes waiting for a commit, and no untracked files reported by Git. Files excluded by `.gitignore` do not count here.

Run `git status`. A clean result includes:

```text
nothing to commit, working tree clean
```

Saving an edited file does not make the working tree clean. Staging it still leaves a change waiting for commit. After committing, it is clean if there are no other pending changes. **Clean does not mean uploaded to GitHub:** local commits may still need pushing. Section 3.1 explains these separate actions.

Once this check is complete, get remote updates:

```powershell
# PowerShell
git pull --ff-only origin main
```

If you have uncommitted changes, review and commit them using the next section first. If the branches have diverged, inspect `git log --oneline --graph --all` and reconcile the histories before pushing. Do not forcibly overwrite remote history.

<a id="section-2-1"></a>

### 2.1. What does `git pull --ff-only` mean?

`--ff-only` means **fast-forward only (allow only fast-forward updates)**.

```powershell
# PowerShell
git pull --ff-only
```

This means: fetch remote updates, and **update the local branch only when it can move directly forward along the current commit history**.

For example, the local branch is simply behind the remote branch:

```text
Local:  A → B
Remote: A → B → C → D
```

It can update directly to `D`. This is called a “fast-forward.”

If the local and remote branches each have different new commits:

```text
Local:  A → B → E
Remote: A → B → C → D
```

The histories have diverged. The command reports an error and stops integration, leaving you to decide how to handle it.

It suits the routine synchronization in the guide: **it avoids automatically creating a merge commit during a pull**. `ff` does not mean “force overwrite.”

#### Further Details

The letters in these diagrams represent example commits, not this repository's actual history. In the first example, moving the local branch from `B` to `D` uses the existing commits `C` and `D`; it does not create a new merge commit. In the second example, the local commit `E` is on a different path from `C` and `D`, so advancing along a single history is not possible.

`git pull` first fetches updates from the configured upstream branch, then tries to integrate them into the current branch. If `--ff-only` rejects the integration in the second example, the current local branch stays at `E`. The fetch step may already have downloaded remote commits and updated remote-tracking branches such as `origin/main`; the error does not mean that nothing was fetched.

The command at the start of section 2 includes `origin main`: `origin` selects the remote repository, and `main` selects its branch. The shorter `git pull --ff-only` uses the current local branch's configured upstream. If your current local branch is `main` and its upstream is `origin/main`, both commands fetch from the same branch and require fast-forward integration. Neither command switches your current branch.

<a id="section-2-2"></a>

### 2.2. Merge diverged histories, then push

**Divergence does not prevent a local commit.** To upload your work, one option is to merge the remote changes into your local branch first. In section 2.1, merging local `E` with remote `D` creates a new commit `M` that joins both histories:

```text
A -- B -- E ------- M
      \            /
       C -- D ----
```

This is a teaching example. The following steps assume the current branch is `main`. Run commands one at a time; stop and inspect any error.

**1. Commit your pending changes first.** If your work is already committed as `E`, skip the add/commit commands. Otherwise, review and commit it as in section 3, then check `git status` for a clean working tree. For example, if you only changed `README.md`:

```powershell
# PowerShell
git add README.md
git commit -m "Update README"
git status
```

**2. Fetch and merge.** If there are no conflicts, the merge command creates `M` automatically. Divergence alone does not mean there is a conflict.

```powershell
# PowerShell
git fetch origin
git merge origin/main -m "Merge GitHub updates"
```

**3. Resolve conflicts only if Git reports them.** Use `git status` to identify the files. Edit them into the final content you want, remove conflict markers such as `<<<<<<<`, `=======`, and `>>>>>>>`, then save. Stage every resolved file and commit. For a conflict in `README.md`:

```powershell
# PowerShell
git add README.md
git commit -m "Resolve conflicts and complete merge"
```

If you cannot decide how to resolve the conflict, `git merge --abort` cancels the in-progress merge. With the clean starting state above, it restores the pre-merge state.

**4. Check the merged files and run relevant code checks, then push.** No force push is needed. If the remote advances again and rejects the push, fetch and merge the new updates before retrying.

```powershell
# PowerShell
git push origin main
```

<a id="section-2-3"></a>

### 2.3. GitHub → this computer: commands and AI prompt

Use this workflow when the repository already exists on your computer and you want its published updates. For a first download, use `git clone` in section 1.3. Pulling updates repository files; it does not update a separately installed skill (chapter 09).

**1. Check the folder and local work.** Replace the example path with your actual folder. Run each command separately and stop on an error.

```powershell
# PowerShell
cd "C:\Work\research-coding-handbook"
git remote -v
git branch --show-current
git status
```

Confirm that `origin` points to `HainanW/research-coding-handbook`, the branch is `main`, and the working tree is clean. If files are modified, staged, or untracked, pause and preserve them first: review and commit work that belongs in Git (section 3), or back up unfinished files before deciding how to handle them. Do not discard changes just to make this check pass.

**2. Preview the remote updates.** `fetch` downloads Git history and updates the local record `origin/main`; it does not change your working files. The next command lists remote commits that your current local commit does not contain. No output means there are none at the time of the fetch.

```powershell
# PowerShell
git fetch origin
git log --oneline HEAD..origin/main
```

**3. Apply updates and verify.** Only continue while on `main` with the clean state above. `pull` fetches again, then `--ff-only` allows integration only without merging diverged histories. If it fails, stop and follow section 2.2; do not force an overwrite.

```powershell
# PowerShell
git pull --ff-only origin main
git status
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

Compare the commit ID printed by `rev-parse` with the ID before `refs/heads/main`. Matching IDs mean the commits agree at that check. If they differ, inspect before proceeding: local commits may be ahead, or GitHub may have changed again. Even `Already up to date` can occur when your local branch is ahead; do not delete those local commits. This download workflow requires no `push`.

**Codex / Claude Code prompt:** open the local repository and paste this into the assistant's conversation. Replace the folder before sending.

```text
Update this existing local repository from GitHub.
Repository: HainanW/research-coding-handbook; branch: main
Local folder: C:\Work\research-coding-handbook
Check the folder, origin, branch, and local changes first.
Fetch the latest remote state and compare both sides' commits.
If local edits, a different branch, or diverged histories need attention,
preserve the work, explain the situation, and ask how to proceed.
With a clean main and a fast-forward update, pull the remote changes.
Keep any local-only commits; do not reset, clean, or force an overwrite.
This task downloads updates only; do not commit or push local work.
Report changed files, local HEAD, GitHub main, and remaining differences.
```

**Section references:** [Git fetch](https://git-scm.com/docs/git-fetch) · [Git pull](https://git-scm.com/docs/git-pull) · [Git merge](https://git-scm.com/docs/git-merge) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).

<a id="section-3"></a>

## 3. Review, stage, and commit local files

<a id="section-3-1"></a>

### 3.1. Saving is not staging

**Ctrl + S only saves changes to the file on your computer. It does not automatically add them to Git's staging area.** Saving and staging are two separate actions. The staging area holds the content selected for the next commit.

For example, after editing `README.md`:

| Action | What it does |
| --- | --- |
| `Ctrl + S` — Save | Saves the file; reopening it shows your edits. |
| `git add README.md` — Stage | Selects the file's current changes for the next commit. |
| `git commit -m "Update README"` — Commit | Records staged changes as a version in local Git history. |

In VS Code, open **Source Control** and click the **+** beside a changed file. This stages that file, like running `git add` for it. Git separates saving and staging so you can choose **which changed files to commit together and which to leave for later**.

`Changes not staged for commit` means **these changes have not yet been added to the staging area**. After `git add`, the staged changes appear under `Changes to be committed`. If you edit and save the file again, run `git add` again to include those later edits.

**Commit Changes means “submit changes as a local Git version.”** It does not upload them. Uploading local commits to GitHub is a separate action: `git push origin main` (section 4).

<a id="section-3-2"></a>

### 3.2. Review before committing

```powershell
# PowerShell
git status --short
git diff
git add -- README.md
git diff --cached --stat
git diff --cached
git commit -m "Update handbook documentation"
```

Here `README.md` is only an example argument to `git add`. **Change the path in the command to the file you want to stage; do not rename the file.** Run these examples from the repository folder.

To stage only chapter 04's bilingual Markdown, use:

```powershell
# PowerShell
git add docs/04-main-github-manual-push.zh-CN.md
```

To stage two files in one command, write both paths after `git add`, separated by a space:

```powershell
# PowerShell
git add README.md docs/04-main-github-manual-push.zh-CN.md
```

This has the same staging effect as running these two commands, provided the files do not change between commands:

```powershell
# PowerShell
git add README.md
git add docs/04-main-github-manual-push.zh-CN.md
```

Put a path containing spaces inside quotation marks. `git add` only stages content; it does not commit or upload it. The `--` in the earlier example marks the start of file paths; it is optional for these ordinary paths.

Describe the actual change in the commit message. Open new files to review their contents; for Word and PDF files, check the document itself rather than relying only on Git's change summary.

Before publishing, check for passwords, tokens, internal addresses, or other material that should not be public. The two original `GitHub_Manual_Push_Guide` files at the repository root are excluded by `.gitignore`; do not force them into Git with `git add -f`.

If Git reports a missing author identity, configure your author name and verified email, or your GitHub-provided private email, for this repository. There is no need to change global settings for other projects.

<a id="section-3-3"></a>

### 3.3. Keep local files out of Git with `.gitignore`

**`.gitignore` is a text file containing ignore rules.** It tells Git which untracked files to leave out of normal staging and status output. It does not delete files. A tracked file is one Git already records in its index or commits; ignore rules do not stop tracking it.

**1. Edit the rules.** In VS Code, open `.gitignore` beside the repository's `README.md`. If missing, create a file named exactly `.gitignore`, without `.txt`. Preserve existing rules and save your additions. This handbook already includes these two rules:

```gitignore
# .gitignore — file contents, not terminal commands
/debug.log
__pycache__/
```

| Rule | Meaning |
| --- | --- |
| `/debug.log` | Ignore `debug.log` at the repository root; the leading `/` anchors the rule here. |
| `__pycache__/` | Ignore folders with this name under this directory; the trailing `/` means a directory. |
| `*.tmp` | An optional example: ignore filenames ending in `.tmp`; `*` matches text within a name. |

**2. Check which rule applies.** From the repository root, run:

```powershell
# PowerShell
git check-ignore -v -- debug.log
```

For an untracked `debug.log`, expect a line naming `.gitignore`, the matching line number, `/debug.log`, and `debug.log`. No output alone is inconclusive: the file might already be tracked, or no ignore rule may match. Commit `.gitignore` itself with your intended changes so other clones receive the rules.

**3. If the file is already tracked.** For a fictional `notes.local.txt` that should stay local, first check:

```powershell
# PowerShell
git ls-files -- notes.local.txt
```

If the name is printed, it is tracked. To stop tracking this particular file, first back it up and add `/notes.local.txt` to `.gitignore`, then run:

```powershell
# PowerShell
git rm --cached -- notes.local.txt
git add -- .gitignore
git diff --cached
```

`--cached` keeps your current local file but stages its removal from Git. Review, commit, and push that change using sections 3–5. The file leaves the branch's current version, but remains in older commits; collaborators pulling the removal may lose their tracked copy, so coordinate first. Use this example only for a file you have decided to stop sharing.

**For this handbook:** ignore local logs, caches, and the original internal guides; keep the published Markdown and bilingual PDFs tracked. Do not add a broad `*.pdf` rule. `.gitignore` is neither encryption nor a backup, and cannot erase already published secrets.

**Section references:** [Git add](https://git-scm.com/docs/git-add) · [Git diff](https://git-scm.com/docs/git-diff) · [Git commit](https://git-scm.com/docs/git-commit) · [Git ignore rules](https://git-scm.com/docs/gitignore) · [Git check-ignore](https://git-scm.com/docs/git-check-ignore) · [Git rm](https://git-scm.com/docs/git-rm).

<a id="section-4"></a>

## 4. Push to GitHub

```powershell
# PowerShell
git pull --ff-only origin main
git push origin main
```

Only continue after each command succeeds. Resolve push errors instead of using `--force`.

If you have a separately approved backup repository, configure and push to that remote separately. An editor's sync action does not necessarily update every remote. This example uses only `origin`.

<a id="section-4-1"></a>

### 4.1. Ask Codex or Claude Code to push

Open the local repository in Codex or Claude Code, then send this prompt in its conversation. Replace `[files for this update]` with the actual paths, for example `README.md`. Include the updated Markdown editions and bilingual PDF when publishing a handbook chapter. This request authorizes both a local commit and a push; GitHub write access is required.

```text
Commit and push this update to HainanW/research-coding-handbook, main.
Scope: [files for this update]
Check the folder, origin, branch, file changes, and unpushed commits.
Fetch the latest remote state and inspect the changes to be published.
Preserve unrelated edits; exclude ignored originals and temporary files.
Stage only the intended changes and write a matching commit message.
Reconcile remote changes if needed; ask about ambiguous conflicts.
Do not force-push. After pushing, compare HEAD with GitHub main.
Report uploaded files, commit ID, verification, and remaining local edits.
```

Git pushes **commits**, not a selected set of working files. The file list limits what the assistant should put into the new commit; earlier unpushed commits on the branch also need review. Completion means the intended commit is present on GitHub. Unrelated local edits may remain and should be reported.

**Section references:** [Git push](https://git-scm.com/docs/git-push) · [OpenAI prompting guidance](https://learn.chatgpt.com/docs/prompting) · [Claude Code overview](https://code.claude.com/docs/en/overview).

<a id="section-5"></a>

## 5. Verify synchronization

```powershell
# PowerShell
git status
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

The full local `HEAD` hash should match the remote `main` hash when the branch is synchronized. If you intended to commit all changes, `git status` should also be clean; if you deliberately kept unrelated edits, they may still appear. A clean working tree alone does not prove your commits have been uploaded. Ignored files stay local and do not appear in ordinary `git status` output.

**Section references:** [Git status](https://git-scm.com/docs/git-status) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).

<a id="section-6"></a>

## 6. Directory ownership errors

If Git reports `detected dubious ownership`, first verify that the current directory is a local repository you trust, then run:

```powershell
# PowerShell
$TrustedRepo = (Get-Location).Path -replace '\\', '/'
git config --global --add safe.directory $TrustedRepo
```

This adds an exception for the specific verified directory. Do not set `safe.directory` to `*`.

**Section references:** [Git config: safe.directory](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory).

<a id="section-7"></a>

## 7. Troubleshooting

- `non-fast-forward`: the remote has commits you have not integrated. Fetch, inspect the differences, reconcile the histories, and retry.

- Conflicting files: retain both versions for comparison. Binary files often require a manual choice or separate copies.

- Missing uploads: check whether the files were staged, committed, and pushed, and whether `.gitignore` excludes them.

- Sensitive content committed by mistake: `.gitignore` does not remove existing history. Address exposed credentials first, then determine the appropriate history cleanup.

Daily sequence: pull updates → edit → review and commit → push → verify commit hashes.

**Section references:** [Git merge](https://git-scm.com/docs/git-merge) · [Git push](https://git-scm.com/docs/git-push) · [Git ignore rules](https://git-scm.com/docs/gitignore).

<a id="section-8"></a>

## 8. Future work

### 8.1. Manually stage, commit, and push without AI

**Planned exercise, not yet recorded as completed:** after a future file edit, complete the Git workflow yourself in the VS Code terminal. Here “add” means staging with `git add`, not just saving the file.

1. **Save and inspect:** press `Ctrl + S`, then run `git status --short` and `git diff`. Open new files separately to check their contents.

2. **Stage and review:** use `git add` with the intended paths (section 3.2), then run `git diff --cached --stat` for the summary and `git diff --cached` for the details. Confirm that only the intended changes are staged; open PDFs to check them visually.

3. **Commit locally:** run `git commit -m "Describe your change"`, replacing the quoted message with a description of your actual edit.

4. **Update and push:** on `main`, with a clean working tree, run `git pull --ff-only origin main`. If successful, run `git push origin main`; if histories have diverged, follow section 2.2 first.

**Completion check:** use section 5 to verify the commit hashes, then open the changed file on GitHub and confirm the expected content. Saving or committing alone does not complete this exercise.

**Section references:** [Git add](https://git-scm.com/docs/git-add) · [Git commit](https://git-scm.com/docs/git-commit) · [Git push](https://git-scm.com/docs/git-push) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).

<a id="references"></a>

<!-- The print exporter appends the complete URL list; this block is for Markdown readers. -->
<!-- print:omit -->
## Complete references

1. [VS Code terminal basics](https://code.visualstudio.com/docs/terminal/basics)
2. [PowerShell current location](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-current-location)
3. [Git status](https://git-scm.com/docs/git-status)
4. [Git clone](https://git-scm.com/docs/git-clone)
5. [OpenAI prompting guidance](https://learn.chatgpt.com/docs/prompting)
6. [Claude Code overview](https://code.claude.com/docs/en/overview)
7. [Git pull](https://git-scm.com/docs/git-pull)
8. [Git merge](https://git-scm.com/docs/git-merge)
9. [Git add](https://git-scm.com/docs/git-add)
10. [Git diff](https://git-scm.com/docs/git-diff)
11. [Git commit](https://git-scm.com/docs/git-commit)
12. [Git push](https://git-scm.com/docs/git-push)
13. [Git ls-remote](https://git-scm.com/docs/git-ls-remote)
14. [Git config: safe.directory](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory)
15. [Git ignore rules](https://git-scm.com/docs/gitignore)
16. [Git check-ignore](https://git-scm.com/docs/git-check-ignore)
17. [Git rm: stop tracking with --cached](https://git-scm.com/docs/git-rm)
18. [Git fetch: download history without updating working files](https://git-scm.com/docs/git-fetch)
<!-- /print:omit -->
