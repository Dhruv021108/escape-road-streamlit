# it-has-car

Escape Road Game packaged for Streamlit.

## What is included

- `index.html` — the game HTML page
- `script.js` — game logic
- `app.py` — Streamlit wrapper to embed the game
- `streamlit_publish.py` — alternate Streamlit publishing script
- `requirements.txt` — Streamlit dependency

## Run locally

```bash
pip install streamlit
python -m streamlit run app.py
```

## Git setup

This folder is ready to be committed to a new repository named `it-has-car`.

If you want to push to GitHub, create a remote repo named `it-has-car` and then run:

```bash
git init
git add .
git commit -m "Initial commit"
git branch -M main
git remote add origin https://github.com/<your-username>/it-has-car.git
git push -u origin main
```
