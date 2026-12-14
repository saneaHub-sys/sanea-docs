# SANEA | صانع: documents

Learn by Building | نتعلم لنصنع

This repository is the single approved source for SANEA's business, product and curriculum documents. Every merged pull request is one **revision**, published as a numbered GitHub Release (rev-001, rev-002, ...) with DOCX and HTML copies.

## What is here

| Folder | Contents | Owner |
| --- | --- | --- |
| `docs/00-foundation` | Master document (start here); Foundation (archived) | Alaa |
| `docs/01-product` | Product brief, SRS v1.0 | Alaa |
| `docs/02-strategy` | Launch plan, AI Tutor | Salah, Aya |
| `docs/03-programs` | Program sheets (parents, marketing); full curricula: Discover, Embedded & IoT, Web (Node.js) | Aya |
| `docs/04-business` | Business plan 2027, roles (Arabic) | Alaa |
| `docs/05-decisions` | Decision log | Alaa |
| `content/` | Lessons loaded into the platform | Aya |
| `plan/` | MVP and content delivery, 14-31 Dec 2026 | Alaa |
| `skills/` | Claude skills: brand assets, curriculum builder, business docs | All |
| `originals/` | Word and PDF files the docs were imported from (read only) | - |
| `assets/` | Logo and images | - |

Start with `docs/00-foundation/master.md`. Docs with `status: review` wait for founder approval.

## How a revision works

```mermaid
flowchart LR
  I[Issue: revision request] --> B[Branch rev/DOC-ID-topic]
  B --> E[Edit + bump version + CHANGELOG line]
  E --> P[Pull request]
  P --> C{Docs check passes?}
  C -- no --> E
  C -- yes --> R[Owner review and merge]
  R --> W[Publish revision workflow]
  W --> G[Release rev-NNN with DOCX + HTML]
```

Full steps: [CONTRIBUTING.md](CONTRIBUTING.md). First-time setup: [SETUP.md](SETUP.md).

## Checks on every pull request

1. Every doc has front matter: `id`, `title`, `version`, `status`, `owner`, `updated`.
2. A changed doc has a higher version and a current date.
3. CHANGELOG.md has a line under `## [Unreleased]`.
4. No retired names in new text (SANA3, SANE3, Gen Z Coders, Passport, Baccalaureate, WebCraft).
5. Markdown style, working links, and a test build to DOCX and HTML.
