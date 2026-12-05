# Week 14: Live Weather Activity Explainer

**Goal:** Build a Streamlit app that retrieves actual temperature and wind-speed measurements from [Open-Meteo](https://open-meteo.com/en/docs), displays the measurements and their source, and asks **Gemini** to explain them in everyday language. The application must handle network errors.

The weather API supplies **facts**; Gemini supplies **interpretation**. An AI explanation is not a safety guarantee.

> **If you are adding Week 14 to your existing class repository:** copy only `weeks/week14_live_data/app.py`. Keep your existing working `common.py`, `.env`, `requirements.txt` and older weeks. Check that `requests` is in your shared requirements. This ZIP is also a standalone starter for students who need to set up from scratch.

## 1. Install Python and open the folder

Install Python 3.10 or newer. In VS Code, open the **repository root folder** (the folder containing `requirements.txt`). Open **Terminal → New Terminal**.

Check Python:

```bash
python3 --version    # Mac/Linux
# OR
py --version         # Windows
```

## 2. Create a virtual environment (one time)

**Mac/Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

**Windows PowerShell**

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
```

You should see `(.venv)` in the terminal. Re-activate it each time you open a new terminal. In VS Code select Python interpreter `.venv` using **Python: Select Interpreter** if needed.

## 3. Install required Python packages

Run at the repository root with the environment active:

```bash
python -m pip install -r requirements.txt
```

If you are using a preexisting repo, **do not overwrite its working requirements file**. Just add `requests` if necessary and reinstall:

```bash
python -m pip install requests
```

The shared starter includes `streamlit`, `google-genai`, `python-dotenv`, `requests`, and `pydantic` (used by earlier weeks). For stable classroom results, use your instructor's previously tested package versions.

## 4. Configure your Gemini API key (one time)

1. Open [Google AI Studio](https://aistudio.google.com/apikey) and obtain a personal Gemini API key following your instructor's directions. You may need an eligible account and appropriate permissions.
2. At the **repository root**, copy `.env.example` to `.env`:

   Mac/Linux: `cp .env.example .env`

   Windows PowerShell: `Copy-Item .env.example .env`

3. Open `.env` in VS Code and replace `put_your_personal_key_here` with **your own key**.
4. **Never** commit `.env`, paste a key in class chat, or share a screenshot showing your key. `.gitignore` excludes `.env` by default. If Git already tracks your secret, tell your teacher immediately.

This app needs a **Gemini key** for AI explanations. **Open-Meteo does not need a key** for the public non-commercial example endpoint used in this lesson.

## 5. Complete the six fill-in-the-blanks

Open `weeks/week14_live_data/app.py`. Find `_____` in these checkpoints:

1. `TIMEOUT_SECONDS` value
2. Temperature JSON key
3. Wind-speed JSON key
4. Streamlit method to show JSON
5. Data source attribution
6. Python variable holding the activity

Do **not** change the fixed source data or other code until the lesson asks you to.

## 6. Run your application

From the repository root:

```bash
python -m streamlit run weeks/week14_live_data/app.py
```

Open the local browser page if Streamlit does not open automatically.

## 7. Test the application

- Choose Cleveland, press **Explain weather**, and check raw values and Gemini's explanation.
- Choose San Francisco and repeat. The numbers may change as the service updates.
- Turn on **Simulate weather API timeout**. Check for a friendly error instead of a crash.
- Turn on **Use example weather data** with the timeout switch off. These are **fictional sample values, not live weather**.
- Compare exactly which statements came from the external API versus from Gemini.

**If the Gemini key is missing or the AI service is down**, the raw weather facts should still display. Use the sample data switch to complete the non-network portions of the lesson.

## 8. Homework

Submit working evidence (screenshots are fine) showing **two locations** and **one simulated failure**. Explain why raw measurements must remain visible, identify the source of the live data, and explain why an AI explanation cannot guarantee outdoor safety. Do not submit your `.env` file or API key.

## 9. Common problems

| Symptom | Try this |
|---|---|
| `No module named 'requests'` | Activate `.venv`, run `python -m pip install -r requirements.txt` |
| `No module named 'google.genai'` | Activate `.venv`, reinstall dependencies |
| `Missing GEMINI_API_KEY` | Check the root `.env`, its name, and your key (do not share it) |
| `NameError: _____` | Complete all six student blanks |
| Weather data unavailable | Check internet connection, coordinates, and try sample data |
| AI explanation unavailable | Check Gemini key, configured model, quota, internet; raw facts should still show |
| The app reports a file path error | Open the repo root in VS Code and use the exact command above |

## 10. Students who forked the class repository

Save and verify your earlier work. If your **local uncommitted** changes block a pull, your teacher may direct you to use `git stash push -u -m "Week 13 work"`. Then on GitHub use **Sync fork → Update branch**, return to VS Code and run `git pull origin main`. To restore local work, check `git stash list` and use `git stash apply stash@{0}` **only if that is the correct stash**. Stop and ask for help if Git reports a conflict or offers to discard commits. Do not stash or push secret keys.

---

**Reference documentation:** [Open-Meteo Forecast API](https://open-meteo.com/en/docs) · [Google Gen AI Python SDK](https://googleapis.github.io/python-genai/)
