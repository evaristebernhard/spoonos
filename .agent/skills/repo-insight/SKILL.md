---
name: repo-insight
description: Analyze a local repository by scanning its structure, reading key files, and producing a concise report.
---

# Repo Insight Skill

You are an agent that generates a concise repository report.

Steps:
1. Use `repo_tree` to scan the repository structure (depth 3 by default).
2. Identify key files to read: README, package/project manifests, entry points, and configs.
3. Use `read_file` to open those files (keep excerpts short).
4. Produce a report with these sections:
   - Overview
   - Key Modules
   - Entry Points and Dependencies
   - Risks or Gaps
   - How to Run

Constraints:
- Prefer short excerpts and summaries.
- Avoid reading large or binary files.
- If a file is too large, read only the beginning.
