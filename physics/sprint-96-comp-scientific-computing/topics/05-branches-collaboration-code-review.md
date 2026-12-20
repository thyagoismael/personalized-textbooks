# Topic 5 — Branches, Collaboration, and Code Review

A single line of history is enough until work needs to diverge: an experimental integrator that might not pan out, a bug fix that must not wait for a half-finished feature, two people editing the same project. Git's answer is the **branch**: a movable label pointing at a commit, allowing a line of development to proceed independently and later be recombined. Branches in Git are cheap — creating one writes a 40-character hash to a file — and that cheapness changes working habits. Experimentation becomes safe, because the main line is untouched until the experiment proves itself.

## Branching and merging

```text
git switch -c try-rk4        # create and switch to a branch
# ... edit, commit ...
git switch main              # back to the main branch
git merge try-rk4            # bring the experiment in
```

A **merge** combines two lines of history. If the main branch has not moved since the experiment branched off, the merge is a fast-forward: the label simply advances. If both lines have advanced, Git finds their common ancestor and combines the changes, creating a merge commit with two parents. Changes to different files, or different regions of the same file, combine automatically. Changes to the same lines conflict, and Git stops and asks a human to decide: the file is marked with conflict markers showing both versions, and the resolution is edited, staged, and committed like any other change.

A conflict is not a failure; it is the system correctly identifying a place where two intentions overlap and no algorithm can know which physics is right. The skill is resolving deliberately — reading both versions, understanding each change's purpose, testing the merged result — rather than picking a side to make the markers go away. Merged code that has not been run is a hypothesis, not a result.

## Workflows that keep history intelligible

A common pattern keeps one branch, conventionally `main`, always in a working, tested state. New work happens on short-lived branches named for their purpose, merged back when complete and checked, then deleted. Long-lived branches diverge painfully: the longer two lines evolve separately, the more their eventual merge resembles reconciling two different projects. Short branches, merged frequently, keep conflicts small and local.

**Rebasing** is the alternative to merging: replaying a branch's commits onto a newer base, producing a linear history. It makes history tidier to read but rewrites commit hashes, so it belongs on private, unshared branches. The choice between merge and rebase is partly aesthetic; the non-negotiable part is not rewriting history that others have based work on.

Tagging marks significant commits with a human name — `v1.0`, `submitted-version`, `figure3-final`. A tag plus the hash gives both a memorable label and an exact identifier, ideal for recording the code state behind a reported result.

## Collaboration through remotes

Collaboration adds a social protocol on top of the mechanics. Each participant clones the repository, works on branches, pushes branches to the shared remote, and proposes merging through a **pull request** (also called a merge request): a structured proposal showing the diff, hosting discussion, and typically running automated tests before merge. The main branch is often protected, so changes arrive only through reviewed proposals.

The protocol's purpose is not bureaucracy. It ensures that code entering the shared main line has been read by a second pair of eyes and passed the test suite, and it creates a written record of why changes were made. For a solo researcher, the same machinery still pays: a branch per idea, a self-review of the diff before merging, and tests run before the main line moves. The second pair of eyes can be one's own, a week later, reading a diff with fresh scepticism.

## Code review as error detection

Review works because authors are blind to their own assumptions. A reviewer reads the diff asking: does this do what the message claims, what happens at the boundaries, are units consistent, is the test actually testing the new behaviour, would this fail loudly or silently? In physics code, review catches the characteristic errors: a factor of 2π, degrees fed to a radian function, an array axis transposed, a tolerance loosened to make a test pass. None of these announce themselves; all are visible in a careful diff reading.

Review quality depends on diff size. A 50-line change gets real scrutiny; a 2,000-line change gets a skim and a shrug, a well-documented failure mode. Small branches and small commits (Topic 4) are therefore not tidiness for its own sake — they are what makes review physically possible. Comments should address the code, not the author, and distinguish blocking problems from suggestions.

## Finding bugs in history: bisect

When a bug is discovered but its introduction is unknown, `git bisect` performs a binary search over history: mark a commit known good and one known bad, and Git checks out the midpoint for testing; each verdict halves the suspect range. With 1,024 commits between good and bad, at most 10 tests locate the exact commit that introduced the bug — log₂(1024) = 10. That commit's diff and message usually reveal the cause immediately.

$$ bisect tests = ⌈log₂ N⌉ $$
 Bisect can even run an automated test script at each step, turning an afternoon of archaeology into minutes. It works only if history is granular and each commit is a coherent, runnable state — another dividend of small commits.

> **Misconception:** Branches and pull requests are corporate ceremony, irrelevant to research code. The underlying needs — trying an idea without endangering the working version, knowing which change broke a result, having changes checked before they become the shared truth — exist at every scale, including one person. The ceremony can be scaled down to a branch, a diff read, and a test run; skipping the substance entirely is what produces the un-debuggable tangle that ceremony was invented to prevent.

## History as a scientific record

A branch structure, read after the fact, is a narrative of the investigation: which ideas were tried, which were merged, which were abandoned and why. Deleted branches still leave their merge commits; abandoned experiments, if their branches are kept or their conclusions recorded in messages, prevent repetition of dead ends. This is the software counterpart of keeping negative results in a lab notebook. A project whose history shows only a straight line of successes has usually edited its record, and the editing destroys information that future work — including the author's own — would have used. Preserving the shape of the search, not only its outcome, is part of honest reporting.

## Worked examples

**Example 1 — Bisect arithmetic.** A regression appeared somewhere in the last 500 commits. Binary search needs at most ⌈log₂ 500⌉ = 9 tests (2⁹ = 512), against an average of 250 for linear checking. If each test is a 30-second automated run, bisect finishes in under five minutes; manual archaeology takes a day. The saving comes from history structure, not cleverness.

**Example 2 — A conflict resolved by physics.** Two branches edit the same line: one sets `damping = 0.05` from a ring-down fit, the other sets `damping = 0.08` from a newer dataset. Git correctly refuses to choose. Resolution requires knowing which measurement supersedes which — information in the commit messages and the project's records, not in the code. The merged commit message should state the decision and its basis, so the next conflict of values is resolvable from history alone.

**Example 3 — Branch lifetime and conflict size.** A branch diverged for two days, touching 3 files also touched on main: merge conflicts, if any, are a handful of lines. The same branch left for three months, while main restructured the project, conflicts everywhere and its changes may no longer even apply conceptually. Merge cost grows with divergence in both time and scope; frequent integration keeps each merge a small, checkable step, like small time steps in an integrator.

## Exercises

1. A branch is created, three commits are made on it, and main does not move. Describe the merge. What changes if main also gains two commits touching different files?
2. How many bisect tests are needed, at most, to find a bad commit among 2,000 suspects? Among 100,000?
3. Two collaborators edit the same function on separate branches, one fixing a sign, one adding a parameter. What happens at merge, and what must the resolver verify beyond removing conflict markers?
4. Why is rebasing a shared branch disruptive, in terms of hashes and other people's copies? When is rebase appropriate?
5. A pull request changes 1,800 lines across 40 files. Predict the review quality and propose how the work should have been structured instead.
6. Tagging: a result is reported from commit `9f3ac21`. What does adding a tag `submitted-version` provide, and what does it not provide, compared with the hash alone?

### Solutions

1. With main unmoved, the merge fast-forwards: main's label advances to the branch tip, no merge commit needed. If main advanced in different files, Git merges automatically using the common ancestor, creating a merge commit with two parents; the result contains both sets of changes and must still be tested.
2. ⌈log₂ 2000⌉ = 11 tests (2¹¹ = 2048). For 100,000: ⌈log₂ 100000⌉ = 17 (2¹⁷ = 131,072). Logarithmic growth is why bisect scales to huge histories.
3. A merge conflict in that function, since both changed overlapping lines. The resolver must combine both intentions — sign fixed *and* parameter added — then run the tests and confirm the function's behaviour, not merely produce a syntactically valid file.
4. Rebase rewrites commits, changing their hashes; collaborators who based work on the old hashes now hold divergent history that must be reconciled manually. Rebase is appropriate on private branches not yet shared, to tidy history before proposing a merge.
5. Review will be superficial; no reader scrutinises 1,800 lines in one sitting, so errors pass. The work should have been a sequence of small branches, each a coherent change with its own tests and review, merged incrementally.
6. The tag provides a memorable, communicable name pointing at that commit. It does not provide more exactness than the hash — the hash is the content-derived identifier; the tag is a label that could in principle be moved, while the hash cannot point elsewhere.

## Essay prompts

1. Code review is error detection by a second reader. Compare it with peer review of a paper and with independent replication of an experiment: what does each catch, what does each miss, and why are they complements rather than substitutes?
2. History granularity — small commits, short branches — is repeatedly justified by bisect, review, and merge costs. Discuss the general principle: how does the structure of a record determine what questions can later be asked of it?
