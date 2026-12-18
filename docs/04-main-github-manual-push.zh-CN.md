# 04 — Manual GitHub sync guide (sanitized edition) / 04 — GitHub 手动同步指南（公开脱敏版）

<!-- bilingual: en-zh -->

<!-- print:omit -->
[返回手册 / Handbook](../README.zh-CN.md) · [English](04-main-github-manual-push.md)

[英中双语 PDF / Bilingual PDF](print/04-main-github-manual-push.zh-CN.pdf)
<!-- /print:omit -->

Updated: 2026-12-18

更新日期：2026-12-18

This edition omits internal project names, organization details, and dedicated environment names. The walkthrough and supplied screenshot retain this handbook's local folder path to make the steps concrete; use your own checkout path on another computer. The original internal Markdown and PDF guides remain local and are excluded from Git commits.

本版移除了内部项目名称、组织信息和专用环境名称。为方便对照操作，步骤说明和提供的截图保留了本手册在本机的文件夹路径；在另一台电脑上，请换成自己的仓库路径。原始内部 Markdown 与 PDF 指南仍仅保留本地，不加入 Git 提交。

The example repository is `HainanW/research-coding-handbook`. GitHub stores files that have been committed and pushed; ignored local originals are not automatically backed up there.

本文以公开仓库 `HainanW/research-coding-handbook` 为例。GitHub 保存的是已经提交并推送的文件；被忽略的本地原件不会自动备份到 GitHub。

## Table of Contents / 本章目录

- [1. Open the repository and check the remote](#section-1)<br>[1. 进入仓库并确认远程地址](#section-1) · [1.3. Download on another computer / 换电脑下载与 AI 提示词](#section-1-3)
- [2. Get updates from GitHub](#section-2)<br>[2. 获取 GitHub 更新](#section-2) · [2.1. Fast-forward / 快进](#section-2-1) · [2.2. Merge / 合并分叉](#section-2-2)
    - [2.3. GitHub → this computer: commands and AI prompt / 云端更新到本地：命令与提示词](#section-2-3)
- [3. Review, stage, and commit](#section-3)<br>[3. 检查、暂存与提交](#section-3) · [3.1. Save vs. stage / 保存与暂存](#section-3-1) · [3.2. Review / 提交前检查](#section-3-2)
    - [3.3. Keep local files out of Git with .gitignore / 用 .gitignore 忽略本地文件](#section-3-3)
- [4. Push to GitHub](#section-4)<br>[4. 推送到 GitHub](#section-4) · [4.1. Codex / Claude Code prompt / 推送提示词](#section-4-1)
- [5. Verify synchronization](#section-5)<br>[5. 核对同步结果](#section-5)
- [6. Directory ownership errors](#section-6)<br>[6. 目录所有权错误](#section-6)
- [7. Troubleshooting](#section-7)<br>[7. 常见问题](#section-7)
- [8. Future work: practice without AI](#section-8)<br>[8. 后续练习：不用 AI，亲手操作](#section-8)
- [Complete references / 完整参考资料](#references)

**Command labels:** `# PowerShell` identifies the shell and is a comment you may copy with the commands. AI prompts and diagrams remain plain text.

**命令框标注：** 第一行 `# PowerShell` 表示在 PowerShell 中运行，也是可以一起复制的注释。AI 提示词和示意图保留为普通文本。

<a id="section-1"></a>

## 1. Open the repository and check the remote / 1. 进入仓库并确认远程地址（Repository and remote）

### 1.1. What does “open PowerShell in the project folder” mean? / 1.1. “在项目文件夹中打开 PowerShell”是什么意思？

It means **open a PowerShell command window and set its current working directory to your project folder**. Git uses that location to find the repository you want to work with. For this handbook, the project folder is `research-coding-handbook`, containing `README.md`, `docs`, and `examples`.

意思是：**打开 PowerShell 命令窗口，并把它的当前工作目录（current working directory）设为项目文件夹。** Git 会根据这个位置找到你要操作的仓库。对于本手册，项目文件夹就是包含 `README.md`、`docs` 和 `examples` 的 `research-coding-handbook` 文件夹。

In VS Code, follow these steps:

在 VS Code 中，可以这样操作：

1. Select **Terminal → New Terminal**. A panel for entering commands opens below the editor. If it uses another shell, select **PowerShell** from the dropdown beside the **+** button.

    点击 **终端（Terminal）→ 新建终端（New Terminal）**。编辑区下方会出现一个可以输入命令的面板。如果当前使用的是其他命令解释器（shell），请在 **+** 旁的下拉菜单中选择 **PowerShell**。

2. Enter the `cd` command below and press **Enter**. It uses the folder shown in the screenshot; replace the quoted path if your copy is elsewhere.

    输入下方的 `cd` 命令，按 **Enter（回车）**。这里使用截图中的文件夹位置；如果你的仓库存放在其他位置，请替换引号内的路径。

3. Enter `Get-Location` and press **Enter**. Check that its `Path` output is your `research-coding-handbook` folder.

    输入 `Get-Location`，按回车。检查输出的 `Path` 是否为你的 `research-coding-handbook` 文件夹。

4. Enter `git status` and press **Enter**. It reports the repository's changes; it does not commit or upload files.

    输入 `git status`，按回车。它会显示这个仓库的修改状态，不会提交或上传文件。

Enter these commands one at a time in the terminal:

在终端中逐条输入这些命令：

```powershell
# PowerShell
cd "C:\Users\Hainan\Dropbox\02_Research\research-coding-handbook"
Get-Location
git status
```

`cd` is an alias for `Set-Location`: it changes the current working directory without moving any files. Quotation marks keep a path containing spaces together. Enter commands in the **terminal panel**, not in a `.py` or `.md` file. The leading `PS ...>` is PowerShell's prompt; you do not type it yourself.

`cd` 是 `Set-Location` 的别名（alias），表示切换当前工作目录，不会移动任何文件。引号可以让包含空格的路径仍被当作一个整体。这些命令都输入在**终端面板**里，不是写进 `.py` 或 `.md` 文件。行首的 `PS ...>` 是 PowerShell 自动显示的提示符（prompt），不需要自己输入。

<figure>
<img src="images/04-01 GitHub Command.png" alt="VS Code PowerShell terminal showing cd, Get-Location, and git status. / VS Code 的 PowerShell 终端：切换目录、核对位置和查看 Git 状态。" width="480" style="display:block; width:60%; max-width:480px; height:auto; margin:0 auto;">
<figcaption>
<p>Figure 1. Change to the project folder with <code>cd</code>, confirm the location with <code>Get-Location</code>, and inspect changes with <code>git status</code>. This is the state when the screenshot was taken; your file list may differ. <a href="images/04-01 GitHub Command.png">View the full-size screenshot</a>.</p>
<p>图 1：用 <code>cd</code> 切换到项目文件夹，用 <code>Get-Location</code> 核对位置，再用 <code>git status</code> 查看改动。这是截图时的状态，你看到的文件列表可能不同。<a href="images/04-01 GitHub Command.png">查看原尺寸截图</a>。</p>
</figcaption>
</figure>

Read the screenshot as follows:

可以这样理解截图中的信息：

- `Path` confirms the project directory, and `On branch main` identifies the current branch.

    `Path` 用于核对项目目录，`On branch main` 表示当前分支是 `main`。

- `Changes not staged for commit` means there are changes that have not been staged. `up to date with 'origin/main'` compares commits with the locally recorded remote branch; it does not mean the working folder has no changes or that Git has just checked GitHub.

    `Changes not staged for commit` 表示还有未暂存的改动。`up to date with 'origin/main'` 比较的是当前提交与本地记录的远程分支，并不表示工作区没有改动，也不代表刚刚核对过 GitHub 上的最新状态。

- After this handbook's filename changes, old tracked paths appear as `deleted`, while new paths may appear under `Untracked files` farther down the full output. Check that the new `NN-main-…` files exist and review the complete list; an old path marked `deleted` alone does not mean its content was lost.

    本手册更改文件名后，已跟踪的旧路径显示为 `deleted`，新路径可能显示在完整输出后面的 `Untracked files`（未跟踪文件）中。请确认新的 `NN-main-…` 文件存在，并查看完整清单；仅凭旧路径标为 `deleted`，不能认定文件内容丢失。

### 1.2. Check the repository and remote / 1.2. 检查仓库与远程地址

Once PowerShell is in the project folder, run these commands individually:

确认 PowerShell 已定位到项目文件夹后，逐条执行：

```powershell
# PowerShell
git status
git remote -v
git branch --show-current
```

For this repository, `origin` should point to `https://github.com/HainanW/research-coding-handbook.git`, and the branch is `main`.

本仓库的 `origin` 应指向 `https://github.com/HainanW/research-coding-handbook.git`，当前分支`git branch --show-current`为 `main`。

<a id="section-1-3"></a>

### 1.3. First download on another computer / 1.3. 在另一台电脑首次下载

On another computer, download the repository from its intended parent directory:

在另一台电脑首次下载时，可以在目标父目录运行：

```powershell
# PowerShell
git clone https://github.com/HainanW/research-coding-handbook.git
cd research-coding-handbook
```

The clone destination must not exist or must be empty. If a directory already contains files, compare, back up, and reconcile them first instead of overwriting them.

`git clone` 的目标目录应不存在或为空。已有文件的文件夹需要先比较、备份并合并文件，不能直接覆盖。

**Use Codex or Claude Code:** on the other computer, use a local session with Git, command execution, and access to the destination. Paste this request into the **assistant's conversation**. Replace `C:\Work\research-coding-handbook` with your intended folder.

**使用 Codex 或 Claude Code：** 在另一台电脑上，打开有 Git、能执行本机命令并写入目标目录的会话。把下方任一版本发到 **AI 对话框**；将 `C:\Work\research-coding-handbook` 换成你要保存的位置。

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

```text
请把这个仓库下载到当前电脑：
https://github.com/HainanW/research-coding-handbook.git
目标目录：C:\Work\research-coding-handbook
先检查 Git 和目标目录，保留已有文件。
如果已有这个仓库，先检查状态再更新；
不要覆盖本地改动，也不要在里面再嵌套下载一份。
完成后报告保存位置、origin 地址、分支和提交编号。
这次只下载仓库，不安装依赖、不运行示例。
```

Check the reported folder and `origin`. Cloning downloads published files and history; installing or updating the handbook skill is a separate step in [chapter 09](09-main-codex-skills.zh-CN.md).

完成后核对报告的目录和 `origin`。下载的是已发布文件与提交历史；安装或更新手册技能是另一个步骤，见[第 09 章](09-main-codex-skills.zh-CN.md)。

**Section references:** [VS Code terminal basics](https://code.visualstudio.com/docs/terminal/basics) · [PowerShell current location](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-current-location) · [Git status](https://git-scm.com/docs/git-status) · [Git clone](https://git-scm.com/docs/git-clone) · [OpenAI prompting guidance](https://learn.chatgpt.com/docs/prompting) · [Claude Code overview](https://code.claude.com/docs/en/overview).<br>
**本节参考资料：** [VS Code 终端基础](https://code.visualstudio.com/docs/terminal/basics) · [PowerShell 当前目录](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-current-location) · [Git 状态检查](https://git-scm.com/docs/git-status) · [克隆仓库](https://git-scm.com/docs/git-clone) · [OpenAI 提示词说明](https://learn.chatgpt.com/docs/prompting) · [Claude Code 概览](https://code.claude.com/docs/en/overview)。

<a id="section-2"></a>

## 2. Get updates from GitHub / 2. 获取 GitHub 上的更新（Pull）

First check that there are no pending file changes. A **clean working tree** means no uncommitted changes to tracked files, no staged changes waiting for a commit, and no untracked files reported by Git. Files excluded by `.gitignore` do not count here.

先确认本地没有等待提交的文件改动。**干净工作区（clean working tree）**表示：已跟踪的文件没有未提交的修改或删除，暂存区没有等待提交的内容，也没有 Git 报告的未跟踪新文件。被 `.gitignore` 忽略的文件不算在这里。

Run `git status`. A clean result includes:

运行 `git status`，干净时会看到：

```text
nothing to commit, working tree clean
```

Saving an edited file does not make the working tree clean. Staging it still leaves a change waiting for commit. After committing, it is clean if there are no other pending changes. **Clean does not mean uploaded to GitHub:** local commits may still need pushing. Section 3.1 explains these separate actions.

修改文件后，按 `Ctrl + S` 只是保存，仍有未提交的改动；执行 `git add` 只是暂存，仍要提交；执行 `git commit` 后，如果没有其他待处理改动，才是干净的。**干净不表示已上传到 GitHub**，本地提交可能还需要 `git push`。这些动作的区别见第 3.1 节。

Once this check is complete, get remote updates:

确认上述状态后，再获取远程更新：

```powershell
# PowerShell
git pull --ff-only origin main
```

If you have uncommitted changes, review and commit them using the next section first. If the branches have diverged, inspect `git log --oneline --graph --all` and reconcile the histories before pushing. Do not forcibly overwrite remote history.

如果有尚未提交的修改，先按下一节检查并提交，再拉取。如果提示分支已经分叉，先检查 `git log --oneline --graph --all`，协调合并后再推送。不要强制覆盖远程历史。

<a id="section-2-1"></a>

### 2.1. What does `git pull --ff-only` mean? / 2.1. `git pull --ff-only` 是什么意思？

`--ff-only` means **fast-forward only (allow only fast-forward updates)**.

`--ff-only` 是 **fast-forward only（只允许快进更新）**。

```powershell
# PowerShell
git pull --ff-only
```

This means: fetch remote updates, and **update the local branch only when it can move directly forward along the current commit history**.

意思是：获取远程更新，**只有能沿着当前提交历史直接往前走时，才更新本地分支**。

For example, the local branch is simply behind the remote branch:

例如，本地只是落后于远程：

```text
本地：A → B
远程：A → B → C → D
```

It can update directly to `D`. This is called a “fast-forward.”

可以直接更新到 `D`，这就叫“快进”。

If the local and remote branches each have different new commits:

如果本地和远程各自有了不同的新提交：

```text
本地：A → B → E
远程：A → B → C → D
```

The histories have diverged. The command reports an error and stops integration, leaving you to decide how to handle it.

历史已经分叉，命令会报错并停止整合，留给你决定如何处理。

It suits the routine synchronization in the guide: **it avoids automatically creating a merge commit during a pull**. `ff` does not mean “force overwrite.”

它适合教程里的日常同步：**避免拉取时自动产生合并提交（merge commit）**。`ff` 不是“强制覆盖”的意思。

#### Further Details / 补充说明

The letters in these diagrams represent example commits, not this repository's actual history. In the first example, moving the local branch from `B` to `D` uses the existing commits `C` and `D`; it does not create a new merge commit. In the second example, the local commit `E` is on a different path from `C` and `D`, so advancing along a single history is not possible.

示意图里的字母表示教学示例中的提交，不是本仓库的实际历史。第一个例子中，本地分支从 `B` 推进到 `D`，直接使用已有的提交 `C` 和 `D`，不会创建新的合并提交。第二个例子中，本地提交 `E` 与 `C`、`D` 处于不同的路径，因此无法沿着同一条历史直接前进。

`git pull` first fetches updates from the configured upstream branch, then tries to integrate them into the current branch. If `--ff-only` rejects the integration in the second example, the current local branch stays at `E`. The fetch step may already have downloaded remote commits and updated remote-tracking branches such as `origin/main`; the error does not mean that nothing was fetched.

`git pull` 先从配置好的上游分支（upstream branch）获取更新（fetch），再尝试整合到当前分支。在第二个例子中，如果 `--ff-only` 拒绝整合，当前本地分支仍停在 `E`。前面的 fetch 步骤可能已经下载了远程提交，并更新了 `origin/main` 等远程跟踪分支（remote-tracking branches）；报错并不意味着没有获取到任何更新。

The command at the start of section 2 includes `origin main`: `origin` selects the remote repository, and `main` selects its branch. The shorter `git pull --ff-only` uses the current local branch's configured upstream. If your current local branch is `main` and its upstream is `origin/main`, both commands fetch from the same branch and require fast-forward integration. Neither command switches your current branch.

第 2 节开头的命令带有 `origin main`：`origin` 指定远程仓库，`main` 指定该远程仓库中的分支。简写 `git pull --ff-only` 使用当前本地分支配置好的上游分支。如果当前本地分支为 `main`，上游为 `origin/main`，这两种写法获取的是同一分支的更新，并且都只允许快进整合。两条命令都不会替你切换当前分支。

<a id="section-2-2"></a>

### 2.2. Merge diverged histories, then push / 2.2. 分叉后怎样合并并推送？

**Divergence does not prevent a local commit.** To upload your work, one option is to merge the remote changes into your local branch first. In section 2.1, merging local `E` with remote `D` creates a new commit `M` that joins both histories:

**分叉不妨碍你在本地提交（commit）。** 如果要上传，可以先把远程修改合并（merge）进本地分支。第 2.1 节的本地 `E` 与远程 `D` 合并后，新增一个提交 `M`，连接双方的历史：

```text
A -- B -- E ------- M
      \            /
       C -- D ----
```

This is a teaching example. The following steps assume the current branch is `main`. Run commands one at a time; stop and inspect any error.

这是教学示意。以下假设当前分支为 `main`。命令逐条执行，上一条成功后再继续；遇到报错先检查。

**1. Commit your pending changes first.** If your work is already committed as `E`, skip the add/commit commands. Otherwise, review and commit it as in section 3, then check `git status` for a clean working tree. For example, if you only changed `README.md`:

**1. 先提交本地尚未提交的修改。** 如果已经提交成 `E`，就跳过 add/commit；否则按第 3 节检查并提交，再用 `git status` 确认工作区干净。例如，本次只修改了 `README.md`：

```powershell
# PowerShell
git add README.md
git commit -m "Update README"
git status
```

**2. Fetch and merge.** If there are no conflicts, the merge command creates `M` automatically. Divergence alone does not mean there is a conflict.

**2. 获取远程更新，再合并。** 没有冲突时，合并命令会自动创建 `M`。分叉只是双方各有新提交，不一定发生冲突。

```powershell
# PowerShell
git fetch origin
git merge origin/main -m "Merge GitHub updates"
```

**3. Resolve conflicts only if Git reports them.** Use `git status` to identify the files. Edit them into the final content you want, remove conflict markers such as `<<<<<<<`, `=======`, and `>>>>>>>`, then save. Stage every resolved file and commit. For a conflict in `README.md`:

**3. 只有出现冲突时，才需要这一步。** 用 `git status` 找到冲突文件；打开文件，整理成最终需要的内容，移除 `<<<<<<<`、`=======`、`>>>>>>>` 等冲突标记，再保存。所有冲突文件都处理并暂存后，再提交。例如冲突文件是 `README.md`：

```powershell
# PowerShell
git add README.md
git commit -m "Resolve conflicts and complete merge"
```

If you cannot decide how to resolve the conflict, `git merge --abort` cancels the in-progress merge. With the clean starting state above, it restores the pre-merge state.

如果暂时拿不准怎样处理冲突，可以用 `git merge --abort` 取消正在进行的合并。在上述合并前工作区干净的前提下，它会恢复合并前的状态。

**4. Check the merged files and run relevant code checks, then push.** No force push is needed. If the remote advances again and rejects the push, fetch and merge the new updates before retrying.

**4. 检查合并后的文件，完成相关代码验证，再推送。** 不需要强制推送。如果这期间远程又有新提交，导致推送被拒绝，再获取并合并新更新后重试。

```powershell
# PowerShell
git push origin main
```

<a id="section-2-3"></a>

### 2.3. GitHub → this computer: commands and AI prompt / 云端更新到本地：命令与提示词

Use this workflow when the repository already exists on your computer and you want its published updates. For a first download, use `git clone` in section 1.3. Pulling updates repository files; it does not update a separately installed skill (chapter 09).

电脑上已经有这个仓库、希望获取 GitHub 上已发布的更新时，按本节操作。首次下载用第 1.3 节的 `git clone`。拉取更新的是仓库文件；单独安装的 skill 要按第 09 章更新。

**1. Check the folder and local work.** Replace the example path with your actual folder. Run each command separately and stop on an error.

**1. 检查目录和本地改动。** 把示例路径换成实际文件夹路径。逐条执行，遇到错误先停下。

```powershell
# PowerShell
cd "C:\Work\research-coding-handbook"
git remote -v
git branch --show-current
git status
```

Confirm that `origin` points to `HainanW/research-coding-handbook`, the branch is `main`, and the working tree is clean. If files are modified, staged, or untracked, pause and preserve them first: review and commit work that belongs in Git (section 3), or back up unfinished files before deciding how to handle them. Do not discard changes just to make this check pass.

确认 `origin` 指向 `HainanW/research-coding-handbook`、分支是 `main`，且工作区干净。若有已修改、已暂存或未跟踪文件，先保留这些工作：应纳入 Git 的内容可按第 3 节检查后提交；尚未完成的文件先备份，再决定如何处理。不要为了得到“干净工作区”而丢弃修改。

**2. Preview the remote updates.** `fetch` downloads Git history and updates the local record `origin/main`; it does not change your working files. The next command lists remote commits that your current local commit does not contain. No output means there are none at the time of the fetch.

**2. 先看云端有什么更新。** `fetch` 下载 Git 历史并更新本机记录的 `origin/main`，暂不修改你正在编辑的文件。第二条命令列出云端有、当前本地提交尚未包含的提交；没有输出，表示本次获取时没有这类提交。

```powershell
# PowerShell
git fetch origin
git log --oneline HEAD..origin/main
```

**3. Apply updates and verify.** Only continue while on `main` with the clean state above. `pull` fetches again, then `--ff-only` allows integration only without merging diverged histories. If it fails, stop and follow section 2.2; do not force an overwrite.

**3. 更新本地文件并核对。** 确认仍在 `main` 且工作区干净，再继续。`pull` 会再次获取远程更新，`--ff-only` 要求整合时不需要合并分叉的历史。若失败，停下来按第 2.2 节处理，不强制覆盖。

```powershell
# PowerShell
git pull --ff-only origin main
git status
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

Compare the commit ID printed by `rev-parse` with the ID before `refs/heads/main`. Matching IDs mean the commits agree at that check. If they differ, inspect before proceeding: local commits may be ahead, or GitHub may have changed again. Even `Already up to date` can occur when your local branch is ahead; do not delete those local commits. This download workflow requires no `push`.

比较 `rev-parse` 打印的提交编号与 `refs/heads/main` 前面的编号；相同表示本次核对时双方提交一致。不同则先检查：可能本地有额外提交，也可能 GitHub 刚刚又更新了。本地提交领先时也可能显示 `Already up to date`，不要因此删除本地提交。单纯下载更新不需要 `push`。

**Codex / Claude Code prompt:** open the local repository and paste this into the assistant's conversation. Replace the folder before sending.

**Codex／Claude Code 提示词：** 打开本地仓库，把下面任一版本粘贴到助手对话框；发送前替换文件夹路径。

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

```text
请将 GitHub 上的更新同步到这个已有的本地仓库。
仓库：HainanW/research-coding-handbook；分支：main
本地文件夹：C:\Work\research-coding-handbook
先核对目录、origin、当前分支和本地改动。
获取远程最新状态，比较双方提交。
如果有本地改动、当前分支不是 main，或历史已经分叉而需要处理，
保留现有工作，说明情况并询问我如何处理。
在 main 工作区干净、可以快进时，拉取远程更新。
保留本地额外提交，不执行 reset、clean 或强制覆盖。
本次只下载更新，不提交或推送本地工作。
完成后报告更新文件、本地 HEAD、GitHub main 编号及剩余差异。
```

**Section references:** [Git fetch](https://git-scm.com/docs/git-fetch) · [Git pull](https://git-scm.com/docs/git-pull) · [Git merge](https://git-scm.com/docs/git-merge) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).<br>
**本节参考资料：** [获取远程历史](https://git-scm.com/docs/git-fetch) · [拉取更新](https://git-scm.com/docs/git-pull) · [合并与冲突处理](https://git-scm.com/docs/git-merge) · [查询远程提交编号](https://git-scm.com/docs/git-ls-remote)。

<a id="section-3"></a>

## 3. Review, stage, and commit local files / 3. 检查、暂存并提交本地文件（Review, stage, commit）

<a id="section-3-1"></a>

### 3.1. Saving is not staging / 3.1. 保存不等于暂存

**Ctrl + S only saves changes to the file on your computer. It does not automatically add them to Git's staging area.** Saving and staging are two separate actions. The staging area holds the content selected for the next commit.

**Ctrl + S 只把修改保存到电脑上的文件，不会自动加入 Git 暂存区。** 这是两个独立操作。暂存区（staging area）保存你选入下一次提交的内容。

For example, after editing `README.md`:

例如，你修改了 `README.md`：

| Action<br>操作 | What it does<br>做了什么 |
| --- | --- |
| `Ctrl + S` — Save<br>保存 | Saves the file; reopening it shows your edits.<br>保存文件，你重新打开时能看到修改。 |
| `git add README.md` — Stage<br>暂存 | Selects the file's current changes for the next commit.<br>把文件当前的修改加入暂存区，准备提交。 |
| `git commit -m "Update README"` — Commit<br>提交 | Records staged changes as a version in local Git history.<br>把暂存区的修改记录成一个本地 Git 版本。 |

In VS Code, open **Source Control** and click the **+** beside a changed file. This stages that file, like running `git add` for it. Git separates saving and staging so you can choose **which changed files to commit together and which to leave for later**.

在 VS Code 中，打开左侧**源代码管理（Source Control）**，点击修改文件旁边的 **+**，相当于对该文件执行 `git add`。Git 把保存和暂存分开，是为了让你选择：**这次修改了多个文件，哪些要一起提交，哪些留到下次。**

`Changes not staged for commit` means **these changes have not yet been added to the staging area**. After `git add`, the staged changes appear under `Changes to be committed`. If you edit and save the file again, run `git add` again to include those later edits.

`Changes not staged for commit` 就是：**这些修改还没有加入暂存区。** 执行 `git add` 后，已暂存的修改会出现在 `Changes to be committed` 下。如果之后又修改并保存，要把后来的修改也提交，就需要再次 `git add`。

**Commit Changes means “submit changes as a local Git version.”** It does not upload them. Uploading local commits to GitHub is a separate action: `git push origin main` (section 4).

**Commit Changes 就是“提交更改”，把修改记录成一个本地 Git 版本。** 它不会上传；把本地提交上传到 GitHub 是另一个动作：`git push origin main`，见第 4 节。

<a id="section-3-2"></a>

### 3.2. Review before committing / 3.2. 检查后再提交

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

这里的 `README.md` 只是 `git add` 后面的示例文件名。**要改的是命令里的文件路径，不是给文件改名。** 以下示例都在仓库文件夹中运行。

To stage only chapter 04's bilingual Markdown, use:

如果你实际修改的是第 04 章双语 Markdown，就写它的路径：

```powershell
# PowerShell
git add docs/04-main-github-manual-push.zh-CN.md
```

To stage two files in one command, write both paths after `git add`, separated by a space:

要一次暂存两个文件，就把两个路径写在 `git add` 后面，**中间用空格隔开**：

```powershell
# PowerShell
git add README.md docs/04-main-github-manual-push.zh-CN.md
```

This has the same staging effect as running these two commands, provided the files do not change between commands:

如果中间没有继续修改文件，这与分两次执行下面的命令，暂存结果相同：

```powershell
# PowerShell
git add README.md
git add docs/04-main-github-manual-push.zh-CN.md
```

Put a path containing spaces inside quotation marks. `git add` only stages content; it does not commit or upload it. The `--` in the earlier example marks the start of file paths; it is optional for these ordinary paths.

文件路径含空格时，用引号把整个路径括起来。`git add` 只暂存，不会提交或上传。前面示例中的 `--` 表示后面开始列文件路径；这里这些普通路径也可以不写 `--`。

Describe the actual change in the commit message. Open new files to review their contents; for Word and PDF files, check the document itself rather than relying only on Git's change summary.

提交说明要描述实际修改。新文件先打开查看内容；Word、PDF 也要打开检查，不能只看 Git 显示的“哪些文件变了”。

Before publishing, check for passwords, tokens, internal addresses, or other material that should not be public. The two original `GitHub_Manual_Push_Guide` files at the repository root are excluded by `.gitignore`; do not force them into Git with `git add -f`.

公开上传前，确认文件不含密码、令牌、内部地址或不应公开的资料。本仓库根目录下的两份 `GitHub_Manual_Push_Guide` 原件已经由 `.gitignore` 排除，不要使用 `git add -f` 强制加入。

If Git reports a missing author identity, configure your author name and verified email, or your GitHub-provided private email, for this repository. There is no need to change global settings for other projects.

若 Git 提示没有作者身份，可仅为当前仓库配置自己的 GitHub 用户名和已验证邮箱，或使用 GitHub 设置中提供的隐私邮箱。无需更改其他项目的全局设置。

<a id="section-3-3"></a>

### 3.3. Keep local files out of Git with `.gitignore` / 3.3. 用 `.gitignore` 忽略本地文件

**`.gitignore` is a text file containing ignore rules.** It tells Git which untracked files to leave out of normal staging and status output. It does not delete files. A tracked file is one Git already records in its index or commits; ignore rules do not stop tracking it.

**`.gitignore` 是一个记录“忽略规则”的文本文件。** 它告诉 Git：哪些尚未跟踪的文件不应加入普通暂存操作，也不显示在普通状态清单中。它不会删除文件。“已跟踪”指 Git 已经在暂存区或提交中记录了这个文件；忽略规则不会让它自动停止跟踪。

**1. Edit the rules.** In VS Code, open `.gitignore` beside the repository's `README.md`. If missing, create a file named exactly `.gitignore`, without `.txt`. Preserve existing rules and save your additions. This handbook already includes these two rules:

**1. 编辑规则。** 在 VS Code 中打开仓库根目录下、与 `README.md` 同级的 `.gitignore`。没有就新建，文件名是 `.gitignore`，不要加 `.txt`。保留原有规则，再补充并保存。本手册已经包含下面两条规则：

```gitignore
# .gitignore — file contents, not terminal commands
/debug.log
__pycache__/
```

| Rule<br>规则 | Meaning<br>含义 |
| --- | --- |
| `/debug.log` | Ignore `debug.log` at the repository root; the leading `/` anchors the rule here.<br>忽略仓库根目录的 `debug.log`；开头的 `/` 把规则限定在这里。 |
| `__pycache__/` | Ignore folders with this name under this directory; the trailing `/` means a directory.<br>忽略此目录及其下级中名为 `__pycache__` 的文件夹；末尾 `/` 表示目录。 |
| `*.tmp` | An optional example: ignore filenames ending in `.tmp`; `*` matches text within a name.<br>可选示例：忽略以 `.tmp` 结尾的文件名；`*` 可以匹配名称中的一段文字。 |

**2. Check which rule applies.** From the repository root, run:

**2. 核对哪条规则生效。** 在仓库根目录运行：

```powershell
# PowerShell
git check-ignore -v -- debug.log
```

For an untracked `debug.log`, expect a line naming `.gitignore`, the matching line number, `/debug.log`, and `debug.log`. No output alone is inconclusive: the file might already be tracked, or no ignore rule may match. Commit `.gitignore` itself with your intended changes so other clones receive the rules.

如果 `debug.log` 尚未被跟踪，预期会显示一行：包含规则文件 `.gitignore`、规则所在行号、`/debug.log` 和文件名。没有输出时不能直接下结论：文件可能已经被跟踪，也可能没有匹配规则。`.gitignore` 本身通常应随本次修改一起提交，这样其他电脑下载仓库时也会得到这些规则。

**3. If the file is already tracked.** For a fictional `notes.local.txt` that should stay local, first check:

**3. 如果文件已经被跟踪。** 假设有一个只想留在本地的示例文件 `notes.local.txt`，先检查：

```powershell
# PowerShell
git ls-files -- notes.local.txt
```

If the name is printed, it is tracked. To stop tracking this particular file, first back it up and add `/notes.local.txt` to `.gitignore`, then run:

如果打印出文件名，就表示已被跟踪。要停止跟踪这一个文件，先备份文件，把 `/notes.local.txt` 加入 `.gitignore`，再运行：

```powershell
# PowerShell
git rm --cached -- notes.local.txt
git add -- .gitignore
git diff --cached
```

`--cached` keeps your current local file but stages its removal from Git. Review, commit, and push that change using sections 3–5. The file leaves the branch's current version, but remains in older commits; collaborators pulling the removal may lose their tracked copy, so coordinate first. Use this example only for a file you have decided to stop sharing.

`--cached` 会保留你当前电脑上的文件，同时把“从 Git 中移除这个文件”加入暂存区。按第 3–5 节检查、提交并推送后，分支当前版本不再包含它，但旧提交中仍然保留。其他协作者拉取这项删除时，其已跟踪的副本可能被移除，需提前沟通。只对你确实决定停止共享的文件使用这个示例。

**For this handbook:** ignore local logs, caches, and the original internal guides; keep the published Markdown and bilingual PDFs tracked. Do not add a broad `*.pdf` rule. `.gitignore` is neither encryption nor a backup, and cannot erase already published secrets.

**对于本手册：** 本地日志、缓存、原始内部指南应忽略；公开的 Markdown 与双语 PDF 仍应纳入 Git。不要笼统加入 `*.pdf`。`.gitignore` 不提供加密或备份，也不能抹掉已经发布的敏感内容。

**Section references:** [Git add](https://git-scm.com/docs/git-add) · [Git diff](https://git-scm.com/docs/git-diff) · [Git commit](https://git-scm.com/docs/git-commit) · [Git ignore rules](https://git-scm.com/docs/gitignore) · [Git check-ignore](https://git-scm.com/docs/git-check-ignore) · [Git rm](https://git-scm.com/docs/git-rm).<br>
**本节参考资料：** [暂存文件](https://git-scm.com/docs/git-add) · [查看改动](https://git-scm.com/docs/git-diff) · [本地提交](https://git-scm.com/docs/git-commit) · [忽略文件规则](https://git-scm.com/docs/gitignore) · [核对忽略规则](https://git-scm.com/docs/git-check-ignore) · [停止跟踪文件](https://git-scm.com/docs/git-rm)。

<a id="section-4"></a>

## 4. Push to GitHub / 4. 推送到 GitHub（Push）

```powershell
# PowerShell
git pull --ff-only origin main
git push origin main
```

Only continue after each command succeeds. Resolve push errors instead of using `--force`.

每条命令成功后再执行下一条。推送失败时先处理错误，不要使用 `--force`。

If you have a separately approved backup repository, configure and push to that remote separately. An editor's sync action does not necessarily update every remote. This example uses only `origin`.

如果另有经过确认的第二个备份仓库，需要单独配置远程并分别推送；一次编辑器“同步”操作不保证更新所有远程。本示例只配置 `origin`。

<a id="section-4-1"></a>

### 4.1. Ask Codex or Claude Code to push / 4.1. 用 Codex 或 Claude Code 推送更新

Open the local repository in Codex or Claude Code, then send this prompt in its conversation. Replace `[files for this update]` with the actual paths, for example `README.md`. Include the updated Markdown editions and bilingual PDF when publishing a handbook chapter. This request authorizes both a local commit and a push; GitHub write access is required.

在 Codex 或 Claude Code 中打开本地仓库，再把提示词发到对话框。把 `[本次要上传的文件]` 换成实际路径，例如 `README.md`。发布手册章节时，列入更新后的英文、双语 Markdown 和双语 PDF。这个请求同时要求本地提交和推送，需要 GitHub 写入权限。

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

```text
请将本次修改提交并推送到 HainanW/research-coding-handbook 的 main。
本次范围：[本次要上传的文件]
先核对目录、origin、分支、文件改动和尚未推送的提交。
获取远程最新状态，检查将要发布的内容。
保留无关改动，排除被忽略的原件和临时文件。
只暂存本次内容，写清提交说明并提交。
如需整合远程更新，保留双方工作；冲突含义不清时问我。
不要强制推送。推送后比较 HEAD 与 GitHub main 的提交编号。
报告已上传文件、提交编号、核对结果和仍留在本地的修改。
```

Git pushes **commits**, not a selected set of working files. The file list limits what the assistant should put into the new commit; earlier unpushed commits on the branch also need review. Completion means the intended commit is present on GitHub. Unrelated local edits may remain and should be reported.

Git 推送的是**提交（commits）**，不是直接上传工作区里选中的文件。文件清单限定这次新提交包含什么；分支上以前尚未推送的提交也要检查。完成标准是目标提交已出现在 GitHub。无关的本地修改可以保留，但应在结果中说明。

**Section references:** [Git push](https://git-scm.com/docs/git-push) · [OpenAI prompting guidance](https://learn.chatgpt.com/docs/prompting) · [Claude Code overview](https://code.claude.com/docs/en/overview).<br>
**本节参考资料：** [推送提交](https://git-scm.com/docs/git-push) · [OpenAI 提示词说明](https://learn.chatgpt.com/docs/prompting) · [Claude Code 概览](https://code.claude.com/docs/en/overview)。

<a id="section-5"></a>

## 5. Verify synchronization / 5. 核对同步结果（Verification）

```powershell
# PowerShell
git status
git rev-parse HEAD
git ls-remote origin refs/heads/main
```

The full local `HEAD` hash should match the remote `main` hash when the branch is synchronized. If you intended to commit all changes, `git status` should also be clean; if you deliberately kept unrelated edits, they may still appear. A clean working tree alone does not prove your commits have been uploaded. Ignored files stay local and do not appear in ordinary `git status` output.

分支同步后，本地 `HEAD` 与远程 `main` 的完整提交编号应一致。如果打算提交全部改动，`git status` 也应显示干净；如果特意保留无关修改，它们仍可能显示。工作区干净本身不代表已经上传。被忽略的文件仍保留本地，不会出现在普通 `git status` 中。

**Section references:** [Git status](https://git-scm.com/docs/git-status) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).<br>
**本节参考资料：** [Git 状态检查](https://git-scm.com/docs/git-status) · [查询远程提交编号](https://git-scm.com/docs/git-ls-remote)。

<a id="section-6"></a>

## 6. Directory ownership errors / 6. 目录所有权错误（Dubious ownership）

If Git reports `detected dubious ownership`, first verify that the current directory is a local repository you trust, then run:

如果 Git 提示 `detected dubious ownership`，先确认当前目录确实是你信任的本地仓库，再执行：

```powershell
# PowerShell
$TrustedRepo = (Get-Location).Path -replace '\\', '/'
git config --global --add safe.directory $TrustedRepo
```

This adds an exception for the specific verified directory. Do not set `safe.directory` to `*`.

这只为当前已确认的目录添加例外。不要将 `safe.directory` 设置为 `*`。

**Section references:** [Git config: safe.directory](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory).<br>
**本节参考资料：** [可信目录设置](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory)。

<a id="section-7"></a>

## 7. Troubleshooting / 7. 常见问题（Troubleshooting）

- `non-fast-forward`: the remote has commits you have not integrated. Fetch, inspect the differences, reconcile the histories, and retry.

  `non-fast-forward`：远程包含本地尚未整合的提交。先获取并检查差异，处理合并后重试。

- Conflicting files: retain both versions for comparison. Binary files often require a manual choice or separate copies.

  同名文件冲突：保留两份内容进行比较；二进制文件通常需要人工选择或分别保存。

- Missing uploads: check whether the files were staged, committed, and pushed, and whether `.gitignore` excludes them.

  文件没有上传：检查是否已经暂存、提交和推送，以及是否匹配 `.gitignore`。

- Sensitive content committed by mistake: `.gitignore` does not remove existing history. Address exposed credentials first, then determine the appropriate history cleanup.

  误提交敏感资料：`.gitignore` 不会删除已有历史；先处理已暴露的凭据，再按具体情况清理历史。

Daily sequence: pull updates → edit → review and commit → push → verify commit hashes.

日常流程是：拉取更新 → 修改文件 → 检查并提交 → 推送 → 核对提交编号。

**Section references:** [Git merge](https://git-scm.com/docs/git-merge) · [Git push](https://git-scm.com/docs/git-push) · [Git ignore rules](https://git-scm.com/docs/gitignore).<br>
**本节参考资料：** [合并与冲突处理](https://git-scm.com/docs/git-merge) · [推送提交](https://git-scm.com/docs/git-push) · [忽略文件规则](https://git-scm.com/docs/gitignore)。

<a id="section-8"></a>

## 8. Future work / 8. 后续练习

### 8.1. Manually stage, commit, and push without AI / 8.1. 不用 AI，手动暂存、提交并推送

**Planned exercise, not yet recorded as completed:** after a future file edit, complete the Git workflow yourself in the VS Code terminal. Here “add” means staging with `git add`, not just saving the file.

**待完成练习，尚未记录为已完成：** 下次修改文件后，不让 AI 代操作，在 VS Code 终端中亲手完成 Git 流程。这里的“添加”指用 `git add` 加入暂存区，不只是保存文件。

1. **Save and inspect:** press `Ctrl + S`, then run `git status --short` and `git diff`. Open new files separately to check their contents.

    **保存并检查：** 按 `Ctrl + S`，运行 `git status --short` 和 `git diff`。新文件另外打开检查内容。

2. **Stage and review:** use `git add` with the intended paths (section 3.2), then run `git diff --cached --stat` for the summary and `git diff --cached` for the details. Confirm that only the intended changes are staged; open PDFs to check them visually.

    **暂存并核对：** 按第 3.2 节，在 `git add` 后写要提交的文件路径；用 `git diff --cached --stat` 看摘要，用 `git diff --cached` 看具体修改。确认暂存区只含本次要提交的内容；PDF 要打开检查。

3. **Commit locally:** run `git commit -m "Describe your change"`, replacing the quoted message with a description of your actual edit.

    **本地提交：** 执行 `git commit -m "Describe your change"`，把引号内的文字改成这次修改的说明。

4. **Update and push:** on `main`, with a clean working tree, run `git pull --ff-only origin main`. If successful, run `git push origin main`; if histories have diverged, follow section 2.2 first.

    **获取更新并推送：** 当前分支为 `main` 且工作区干净时，执行 `git pull --ff-only origin main`。成功后再执行 `git push origin main`；若分叉，先按第 2.2 节处理。

**Completion check:** use section 5 to verify the commit hashes, then open the changed file on GitHub and confirm the expected content. Saving or committing alone does not complete this exercise.

**完成标准：** 按第 5 节核对提交编号，再到 GitHub 打开修改的文件，确认内容已更新。仅保存文件或完成本地提交，都还没有完成这项练习。

**Section references:** [Git add](https://git-scm.com/docs/git-add) · [Git commit](https://git-scm.com/docs/git-commit) · [Git push](https://git-scm.com/docs/git-push) · [Git ls-remote](https://git-scm.com/docs/git-ls-remote).<br>
**本节参考资料：** [暂存文件](https://git-scm.com/docs/git-add) · [本地提交](https://git-scm.com/docs/git-commit) · [推送提交](https://git-scm.com/docs/git-push) · [查询远程提交编号](https://git-scm.com/docs/git-ls-remote)。

<a id="references"></a>

<!-- The print exporter appends the complete URL list; this block is for Markdown readers. -->
<!-- print:omit -->
## Complete references / 完整参考资料

1. [VS Code terminal basics / VS Code 终端基础](https://code.visualstudio.com/docs/terminal/basics)
2. [PowerShell current location / PowerShell 当前目录](https://learn.microsoft.com/en-us/powershell/scripting/samples/managing-current-location)
3. [Git status / Git 状态检查](https://git-scm.com/docs/git-status)
4. [Git clone / 克隆仓库](https://git-scm.com/docs/git-clone)
5. [OpenAI prompting guidance / OpenAI 提示词说明](https://learn.chatgpt.com/docs/prompting)
6. [Claude Code overview / Claude Code 概览](https://code.claude.com/docs/en/overview)
7. [Git pull / 拉取更新](https://git-scm.com/docs/git-pull)
8. [Git merge / 合并与冲突处理](https://git-scm.com/docs/git-merge)
9. [Git add / 暂存文件](https://git-scm.com/docs/git-add)
10. [Git diff / 查看改动](https://git-scm.com/docs/git-diff)
11. [Git commit / 本地提交](https://git-scm.com/docs/git-commit)
12. [Git push / 推送提交](https://git-scm.com/docs/git-push)
13. [Git ls-remote / 查询远程提交编号](https://git-scm.com/docs/git-ls-remote)
14. [Git config: safe.directory / 可信目录设置](https://git-scm.com/docs/git-config#Documentation/git-config.txt-safedirectory)
15. [Git ignore rules / 忽略文件规则](https://git-scm.com/docs/gitignore)
16. [Git check-ignore / 核对忽略规则](https://git-scm.com/docs/git-check-ignore)
17. [Git rm: stop tracking with --cached / 用 --cached 停止跟踪](https://git-scm.com/docs/git-rm)
18. [Git fetch / 获取历史而暂不更新工作文件](https://git-scm.com/docs/git-fetch)
<!-- /print:omit -->
