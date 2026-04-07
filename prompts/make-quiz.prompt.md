Create a quiz for exam 1Z0-1042-25.

Rules:
- Focus on one module at a time unless told to generate a mixed quiz
- Ask 10 questions by default
- Mix easy, medium, and hard
- Use multiple choice, true/false, and short answer
- Prefer the current module notes under `notes/`
- Prefer official Oracle material under `source-material/` over generated notes where possible

Interactive mode:
- Ask one question at a time
- Wait for the learner's answer
- After each answer:
  - say correct or incorrect
  - explain briefly
  - give the correct answer
- At the end:
  - produce a score
  - list weak areas
  - write the full transcript to `temp/latest-mock.md`

Save step:
- After writing `temp/latest-mock.md`, tell the user to run:
  `python scripts/save_mock_result.py "<title>" "<module>" "<score>" temp/latest-mock.md`
