# How to revise a document

One revision = one pull request = one topic. Keep it small: one decision or one document section.

## Steps

1. **Open an issue** with the *Revision request* or *Decision needed* template. Note the document ID.
2. **Create a branch** named `rev/<DOC-ID>-<topic>`, e.g. `rev/SRS-quiz-gates`.
   - On github.com: open the file, click the pencil, and choose *Create a new branch* when you save.
3. **Edit the Markdown.** Keep the house style: the first sentence of each section is its point; tables for comparisons; no filler words.
4. **Bump the version** in the front matter and set `updated` to today:
   - `patch` (1.0.0 to 1.0.1): wording, typos
   - `minor` (1.0.0 to 1.1.0): a new or changed requirement, section, price or date
   - `major` (1.0.0 to 2.0.0): scope change
   - Shortcut: `python scripts/bump.py docs/01-product/srs.md minor`
5. **Add one line to CHANGELOG.md** under `## [Unreleased]`: `- SANEA-SRS v1.1.0: quizzes no longer lock lessons for ages 10-13 (#12)`.
6. **Open a pull request.** Fill in the template. The *Docs check* runs automatically; fix anything it reports.
7. **Review and merge** (squash). The document owner (CODEOWNERS) approves.
8. **Automatic publish.** The *Publish revision* workflow builds DOCX and HTML, creates release `rev-NNN` with the changelog lines, and stamps CHANGELOG.md with the revision number.

## Rules that the check enforces

- SRS: when a requirement changes, change its acceptance scenario in the same pull request.
- Decisions: add the decision to `docs/05-decisions/decision-log.md` in the same pull request as the documents it changes.
- Never put a student's full name, photo, phone or school in this repository.

## Working with Claude

Claude Docs are the drafting space; this repository is the approved copy. After a draft is agreed, Claude (or you) exports it to Markdown, bumps the version and opens the pull request. Run checks locally with:

```bash
python scripts/check_docs.py --base origin/main
bash scripts/build.sh   # needs pandoc
```
