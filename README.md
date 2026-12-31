# Bit2Qubit · Inside TLS

Jijo John’s illustrated lessons on networking and secure communication. Each exercise runs independently and uses simulated data.

| Lesson | Exercise source | Streamlit main file | Suggested subdomain |
|---|---|---|---|
| 01 · What happens when you type a URL into your browser? | day01/app.py | app.py for the existing app | bit2qubitday1 |
| 02 · The journey of a packet | day02/app.py | day02/app.py | bit2qubitday2 |
| 03 · Why did we move from HTTP to HTTPS? | day03/app.py | day03/app.py | bit2qubitday3 |

The root app.py is a small launcher for the original deployment. Make all Day 1 changes in day01/app.py. For a brand-new deployment, day01/app.py also runs directly.

## Local testing

With Python 3.12, run these commands from the repository root.

```powershell
python -m pip install -r requirements.txt
python test_app.py
python -m streamlit run day01/app.py
```

Replace day01 with day02 or day03 for the other exercises.

## Publishing

Use the existing GitHub repository and main branch. Deploy each new exercise separately on Streamlit Community Cloud. All exercises use the shared requirements.txt. Choose an available subdomain and check the link in a private window before sharing.

Serve the docs folder using GitHub Pages. The Day 1 article links to https://bit2qubitday1.streamlit.app/. The homepage marks later articles as planned. Add docs/day-02/index.html when the article is ready and link it from docs/index.html.

For each future lesson, add dayNN/app.py and the corresponding article at docs/day-NN/index.html. Deploy only the new app and update the homepage. Keep unpublished work outside the public repository.
