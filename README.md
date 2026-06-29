# Getting Started with GitHub Copilot

<img src="https://octodex.github.com/images/Professortocat_v2.png" align="right" height="200px" />

Hey MarekHusarz!

Mona here. I'm done preparing your exercise. Hope you enjoy! 💚

Remember, it's self-paced so feel free to take a break! ☕️

[![](https://img.shields.io/badge/Go%20to%20Exercise-%E2%86%92-1f883d?style=for-the-badge&logo=github&labelColor=197935)](https://github.com/MarekHusarz/skills-getting-started-with-github-copilot/issues/1)

---

&copy; 2025 GitHub &bull; [Code of Conduct](https://www.contributor-covenant.org/version/2/1/code_of_conduct/code_of_conduct.md) &bull; [MIT License](https://gh.io/mit)

Getting started
---------------

Run locally (recommended):

1. Create and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

2. Install dependencies:

```bash
pip install -r requirements.txt
```

3. Run the application:

```bash
uvicorn src.app:app --reload
```

4. Open the app in a browser:

- Frontend: http://127.0.0.1:8000
- API docs: http://127.0.0.1:8000/docs

Run tests:

```bash
pytest -q
```

Build and run with Docker:

```bash
docker build -t mergington-activities:latest .
docker run --rm -p 8000:8000 mergington-activities:latest
```

Notes:
- The project uses an in-memory data store for activities; data resets on server restart.
- The Dockerfile creates an internal Python virtual environment under `/opt/venv`.

