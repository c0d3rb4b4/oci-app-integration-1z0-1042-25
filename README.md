# OCI Application Integration 1Z0-1042-25 Study Repo

Study workspace for **Oracle Cloud Infrastructure 2025 Application Integration Professional**.

## Purpose

This repo is designed to work well with VS Code plus a Codex-style coding assistant. The idea is to:

1. collect official Oracle study material
2. organise it module-wise
3. generate notes, flashcards, and quizzes
4. run mock quizzes interactively
5. save every mock session into `past-mocks/`
6. revisit weak areas and generate retests

## Folder structure

```text
exam/              Exam metadata, links, and objective mapping
notes/             Module-wise summaries, flashcards, weak areas
quizzes/           Generated quizzes by module and mixed tests
past-mocks/        Saved quiz transcripts and index
prompts/           Reusable prompts for Codex in VS Code
scripts/           Helper scripts for saving and indexing mocks
source-material/   Official Oracle pages, docs, and personal notes
temp/              Temporary working files for live quiz transcripts
```

## Recommended workflow

### 1) Add study material
Put source material into:
- `source-material/oracle-pages/`
- `source-material/oracle-docs/`
- `source-material/personal-notes/`

Try to prioritise official Oracle content first.

### 2) Ingest and classify the material
In the Codex chat/sidebar, use the prompt from:
- `prompts/ingest-material.prompt.md`

This should:
- read the source material
- group it under `exam/objectives/`
- create or improve module summaries and flashcards under `notes/`

### 3) Generate quizzes
Use:
- `prompts/make-quiz.prompt.md`

This should generate:
- module quizzes in `quizzes/module-xx/`
- mixed quizzes in `quizzes/mixed/`

### 4) Run interactive mocks
Ask Codex to:
- quiz one question at a time
- grade each answer
- write the full session to `temp/latest-mock.md`

Then save it with:

```bash
python scripts/save_mock_result.py "Module 1 Mock" "module-01" "7/10" temp/latest-mock.md
```

PowerShell:

```powershell
python .\scripts\save_mock_result.py "Module 1 Mock" "module-01" "7/10" .\temp\latest-mock.md
```

### 5) Review weak areas
Use:
- `prompts/review-answers.prompt.md`
- `prompts/weak-area-retest.prompt.md`

This should:
- identify weak topics from `past-mocks/`
- update `notes/module-xx/weak-areas.md`
- create targeted retests

## Suggested Codex prompts

### Scaffold only
```text
Create a study repo for Oracle exam 1Z0-1042-25.

Tasks:
1. Create the folder structure for exam/, notes/, quizzes/, prompts/, scripts/, source-material/, and past-mocks/
2. Create README.md explaining the workflow
3. Create AGENTS.md with repo rules
4. Create the four prompt files for ingesting material, making quizzes, reviewing answers, and weak-area retests
5. Create scripts/save_mock_result.py and initialize past-mocks/index.json
6. Do not invent exam content yet
7. Stop after scaffolding is complete
```

### Organise materials
```text
Read all files in source-material/oracle-pages and source-material/oracle-docs.
Create a module-wise study structure under exam/objectives based on 1Z0-1042-25.
Then generate notes/module-01/summary.md through notes/module-06/summary.md.
Flag anything uncertain as needs verification.
```

### Generate module quiz
```text
Read exam/objectives/ and notes/.
Generate 15 questions for module 2.
Mix multiple choice, true/false, and short answer.
Write them to quizzes/module-02/quiz-01.md with answers hidden at the bottom.
```

### Run interactive mock and save it
```text
Use prompts/make-quiz.prompt.md. Start an interactive mock for module 3.
Ask one question at a time, wait for the user's answer, then grade it.
Write the full transcript to temp/latest-mock.md.
After the session, remind me to run:
python scripts/save_mock_result.py "Module 3 Mock" "module-03" "SCORE_HERE" temp/latest-mock.md
```

## Module placeholders

The initial six module buckets are practical placeholders:

1. scheduled integrations
2. app-driven integrations
3. adapters and connectivity
4. mappings, transformations, and lookups
5. deployment, packages, and lifecycle
6. monitoring, errors, and troubleshooting

Adjust them later if the official Oracle material suggests a better split.

## Notes

- Do not rely on generated content alone for certification prep.
- Prefer official Oracle terminology.
- Mark uncertain points as `needs verification`.
- Save every mock attempt so the repo becomes more useful over time.
