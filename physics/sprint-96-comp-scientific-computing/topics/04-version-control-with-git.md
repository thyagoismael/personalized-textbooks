# Topic 4 — Version Control with Git

Every long calculation passes through versions: the script that worked, the improvement that broke it, the parameter change whose effect was never recorded, the file renamed `analysis_final2.py` in despair. Version control replaces this archaeology with a system. **Git** is the dominant such system: a tool that records snapshots of a project's files over time, each snapshot labelled, dated, and linked to its predecessor, so any earlier state can be inspected, compared, or restored. For scientific work the stakes are concrete. A result is only as trustworthy as the ability to state exactly which code produced it, and version control is how that statement is made precise.

## Repositories, commits, and the three areas

A **repository** is a project directory plus a hidden `.git` directory holding the full history. Work proceeds through three areas. The **working tree** is the files as currently edited. The **staging area** (index) holds changes selected for the next snapshot. A **commit** is the snapshot itself: a permanent record of the staged state, with author, timestamp, message, and a pointer to its parent commit.

```text
git init                 # create a repository here
git status               # what has changed?
git add analysis.py      # stage a file for the next commit
git commit -m "Add trapezoidal integrator with convergence check"
git log --oneline        # history, one line per commit
```

The staging step is not bureaucracy; it is selection. A working tree may contain three unrelated changes, and staging lets them become three commits, each with its own message and rationale. Small, single-purpose commits are the unit of comprehensible history. A commit message should state what changed and why, in a form useful to a reader months later: "Fix sign in damping term; energy now conserved to 1e-9" ages well, while "fix stuff" is a locked door.

## Hashes: content-addressed history

Each commit is identified by a hash — a fingerprint computed from its contents, parent, author, and message. Git traditionally uses SHA-1, printed as 40 hexadecimal characters, of which the first 7 or so usually suffice to identify a commit uniquely in a project. Because the identifier is derived from content, identical content yields identical identifiers, and any alteration produces a different hash: history cannot be quietly rewritten without every subsequent identifier changing. This is the same principle as a checksum on a data file, applied to the whole project history. Referring to a result by commit hash — "figure 3 was produced by code at commit a1b2c3d" — is an exact, checkable claim, the software analogue of citing an instrument configuration.

Internally, Git stores **blobs** (file contents), **trees** (directory listings pointing to blobs and subtrees), and **commits** (pointing to a tree and to parents). Unchanged files are shared between snapshots rather than copied, and stored objects are compressed. A file of 200 KB revised 100 times with small edits might naively occupy 20 MB; stored as one full version plus compact differences, the history may occupy well under 1 MB. Version control is therefore cheap enough to apply to essentially all code and text, always.

$$ S(history) ≈ S(file) + (n − 1) ΔS $$


## Inspecting and undoing

The daily value of Git is answering questions. `git diff` shows unstaged changes line by line; `git diff --staged` shows what is about to be committed — reading this before committing catches stray debug prints and accidental edits. `git log` and `git show` inspect history. `git blame` attributes each line of a file to the commit that last changed it, answering "when and why did this constant become 9.80?" with a message and a date.

Undoing comes in grades of severity. Discarding unstaged edits to a file restores the committed version. Unstaging removes a file from the next commit without touching its contents. `git revert` creates a new commit that undoes an earlier one, preserving history — the safe choice for shared work. Rewriting history (amending, rebasing, hard resets) exists and is sometimes appropriate locally, but on shared branches it breaks other people's copies and should be treated like altering a lab notebook after the fact: occasionally justified, never casual, always announced.

## What belongs in a repository

Code, notebooks (usually with outputs cleared, Topic 3), documentation, configuration, small reference data, and the scripts that generate results: in. Large raw data, generated outputs, compiled binaries, and secrets such as passwords or access keys: out. A `.gitignore` file lists patterns Git should not track — output directories, temporary files, local configuration. The principle is that the repository holds the *recipe*, not every dish ever cooked: inputs that cannot be regenerated are archived deliberately (Topic 8), outputs are regenerated from code plus inputs, and anything secret committed to history must be considered compromised, because history is designed to be copied.

Text files are version control's native medium: differences between versions are computed line by line and read by humans. Binary formats — word-processor documents, spreadsheets, most figure files — diff poorly or not at all. This is a strong argument for keeping analysis code, parameters, and documentation as plain text, and generating binary artefacts from them.

## Remotes and backup

A **remote** is another copy of the repository, typically on a server, synchronised by `git push` (send commits) and `git pull` (fetch and integrate). Because every clone contains the full history, each copy is a complete backup: losing a laptop loses at most the commits never pushed. The habit that matters is pushing regularly to a remote that is itself backed up, so the project's history exists in at least two places. A repository that lives only on one disk is a notebook kept in a building that might burn.

Note what Git is not: it is not a backup system for large data, not a file-synchronisation service for simultaneous editing of the same lines, and not a substitute for recording which version produced a result. It is a history machine for text, and within that remit it is close to indispensable.

> **Misconception:** Version control is for large software teams, and a solo researcher can manage with dated folders. The solo case is where the benefit is most immediate: the collaborator being protected against is oneself, three months later, unable to remember which change altered the result or why a constant has its value. Dated folders record that versions exist; Git records what changed, why, and in what order, and can bisect the history to find the exact commit that introduced a bug (Topic 5). The overhead is minutes per day; the first recovered afternoon pays for a year of it.

## Worked examples

**Example 1 — Reading a diff before committing.** A change to a pendulum script shows, in `git diff`, the line `g = 9.81` replaced by `g = 9.80` inside a commit meant to add a plotting function. The diff review catches an unrelated, possibly accidental edit before it enters history entangled with the plotting change. The correct action is to stage only the plotting changes, commit them with their message, then decide separately whether the g change was intended and commit it alone with its justification.

**Example 2 — Storage arithmetic.** A 200 KB analysis script is committed 100 times, each commit changing a few lines, adding roughly 2 KB of new content. Naive copies: 100 × 200 KB = 20 MB. Git's object store keeps one full blob plus compressed differences, on the order of 200 KB + 99 × 2 KB ≈ 400 KB before compression — fifty times smaller. History is cheap; there is no storage argument against committing often.

**Example 3 — Pinpointing a result.** A figure in a draft was generated on a known date. `git log` shows the commit current on that date, say hash beginning `9f3ac21`. Checking out that commit into a separate directory and re-running the generating script should reproduce the figure exactly, provided inputs and environment are also recorded (Topics 6 and 8). If it does not, the discrepancy itself is diagnostic: something outside the repository — data, library version, an uncommitted edit — was load-bearing.

## Exercises

1. Distinguish the working tree, staging area, and repository history. A file is edited, staged, then edited again: what does the next commit contain?
2. Why does a content-derived hash make silent alteration of history detectable? What happens to descendant commit hashes if an old commit is modified?
3. A script of 150 KB is committed 60 times with about 1 KB of new content each time. Estimate naive-copy storage and Git-style storage.
4. Which of these belong in a repository, and why: analysis code; a 2 GB raw data file; a password for a data server; a parameters file; a generated 50 MB output array; a README describing how to run the analysis.
5. A commit message reads "updates". Rewrite it as two hypothetical good messages for (a) a bug fix in an integrator and (b) a parameter change, stating what and why.
6. Explain why `git revert` is safer than rewriting history for a commit already pushed to a shared remote.

### Solutions

1. The working tree holds current file contents; the staging area holds the selected snapshot-in-progress; history holds past commits. Editing after staging means the commit contains the staged version, not the later edit, which remains as an unstaged change. This is a feature: it allows committing a tested state while further work continues.
2. The hash is computed from content, so altered content yields a different hash, and every descendant commit records its parent's hash, so all descendant hashes change too. Anyone holding the original hashes can detect the rewrite immediately.
3. Naive: 60 × 150 KB = 9 MB. Git-style: about 150 KB + 59 × 1 KB ≈ 209 KB before compression, over forty times smaller.
4. In: analysis code, parameters file, README — text, small, part of the recipe. Out: the 2 GB raw data (archive deliberately, record its checksum and location), the password (secrets never enter history), the generated output (regenerable from code and inputs; record the generating commit instead).
5. (a) "Fix trapezoidal endpoint weights; integral of sin now converges at second order." (b) "Set damping coefficient to 0.05 /s from ring-down fit of 12 March data." Each states the change and its justification.
6. Revert adds a new commit undoing the change, so history remains a single shared line everyone can pull. Rewriting changes hashes of existing commits, so collaborators' copies diverge and must be forcibly reconciled, with risk of lost work.

## Essay prompts

1. A commit hash cited alongside a result is compared in this topic to citing an instrument configuration. Develop the comparison: what does each guarantee, what does each leave unspecified, and what else must be recorded for the citation to be sufficient?
2. Small single-purpose commits with explanatory messages are a form of scientific writing. Discuss what a good history communicates that a final code state alone does not, and the costs of maintaining it.
