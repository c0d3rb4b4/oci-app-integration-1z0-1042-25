Using `past-mocks/` and `notes/**/weak-areas.md`, create a retest quiz.

Rules:
- only quiz weak areas
- ask one question at a time
- increase difficulty if the answer is correct
- reduce difficulty if the answer is incorrect
- write the final transcript to `temp/latest-mock.md`

Save step:
- after the session, instruct the user to save the result with:
  `python scripts/save_mock_result.py "<title>" "<module-or-mixed>" "<score>" temp/latest-mock.md`
