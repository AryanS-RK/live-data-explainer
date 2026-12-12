# Week 15: App Hardening Challenge

## Your mission

You are responsible for improving the reliability of a new AI Study Guide Generator.

The app works when users enter normal information, but it doesn't handle every situation correctly.

Your job is to **find the problems, fix them, and prove your fixes work.**

### Part 1: Break the app (15 minutes)

Work with a partner. Do not change the code yet.

Try the following scenarios:

1. Generate a study guide without entering a topic or notes.
2. Upload a PNG image instead of a TXT file.
3. Select "Simulate network timeout" and generate a guide.
4. Generate the same study guide twice.

For each test, record what you expected and what actually happened. Avoid unnecessary Gemini API calls when you can identify the problem just by reading the code.

### Part 2: Fix the app (20 minutes)

**Fix A — Empty input**

Prevent users from generating a guide without providing a topic or notes.

Hint: `if`, `.strip()`, `st.warning()`, `st.stop()`

**Fix B — Invalid files**

Reject files that don't have a `.txt` extension before decoding them.

Hint: `uploaded.name.lower().endswith(".txt")`

**Fix C — Network errors**

Handle a simulated timeout without displaying a Python error to the user.

Hint: `try`, `except TimeoutError`, `st.error()`

### Part 3: Retest (10 minutes)

| Test | Before fix | After fix |
|---|---|---|
| Empty input | | |
| Wrong file type | | |
| Network timeout | | |
| Repeated request | | |

### Optional challenges

- Add a loading spinner while Gemini works.
- Reject text longer than 12,000 characters.
- Prevent unnecessary repeat API requests.

### Submission

Submit your updated `app.py`, your before-and-after test results, and a short explanation of which fix was most important.

For homework, also investigate overly long input and the simulated missing-API-key failure, bringing your report to six test cases.