# Rule-Based Recommendation System

A Python data-processing engine that parses user activity logs and produces personalized, rule-based recommendations. Built as the project for the **AICTE – EduSkills Virtual Internship** (Python Full Stack Development).

**Author:** Keerthika Nallagonda, B.Tech (AI & ML), Sagi Ramakrishnam Raju Engineering College

## What it does

| # | Feature | Technique |
|---|---------|-----------|
| 1 | Parse raw activity logs into structured records | String splitting, dictionary mapping |
| 2 | Track item view frequencies | Incremental counting with dictionaries |
| 3 | Identify a user's favorite category | Weighted scoring (VIEW = 1, LIKE = 3), max of dict |
| 4 | Rank top liked items | Sorting tuples by count (desc), then name |
| 5 | Category recommendation logic | Filtering by user preference |
| + | Item recommendations for a user | Favorite category, unseen items, ranked by popularity |

## Log format

```
<user> <ACTION> <item> <category>
alice VIEW laptop electronics
bob LIKE novel books
```

Actions: `VIEW`, `LIKE` (others such as `PURCHASE` are parsed but score 0).

## Project structure

```
recommender/     core package (parser.py, engine.py, cli.py)
problems/        the five original stdin/stdout solutions from the report
api/             optional FastAPI service
tests/           pytest suite
data/            sample_logs.txt
```

## Getting started

```bash
git clone https://github.com/<your-username>/rule-based-recommendation-system.git
cd rule-based-recommendation-system
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
```

### Command line

```bash
python -m recommender.cli parse     data/sample_logs.txt
python -m recommender.cli views     data/sample_logs.txt
python -m recommender.cli favorite  data/sample_logs.txt --user alice
python -m recommender.cli top-liked data/sample_logs.txt -n 3
python -m recommender.cli category  data/sample_logs.txt
python -m recommender.cli recommend data/sample_logs.txt --user alice
```

Example: `favorite` returns `{"favorite_category":"electronics","score":15}`.

### Original problem solutions (stdin → stdout)

```bash
cd problems
python problem3_favorite_category.py < ../data/sample_logs.txt
```

### Use as a library

```python
from recommender import parse_logs, favorite_category, recommend_items

events = parse_logs(open("data/sample_logs.txt").read())
print(favorite_category(events, user="alice"))   # ('electronics', 5)
print(recommend_items(events, "alice"))          # ['headphones', 'tablet']
```

### REST API

```bash
uvicorn api.main:app --reload
```

Open http://127.0.0.1:8000/docs for interactive docs. Endpoints: `GET /health`, `POST /analyze`, `POST /recommend`.

```bash
curl -X POST http://127.0.0.1:8000/recommend \
  -H "Content-Type: application/json" \
  -d '{"logs": "alice VIEW laptop electronics\ncarol LIKE tablet electronics", "user": "alice"}'
```

### Tests

```bash
pytest -v
```

## Design notes

- **Deterministic ties:** ranking ties are broken alphabetically so results are reproducible.
- **O(1) updates:** dictionaries give constant average-time lookups and updates, so counting scales to large logs.
- **Robust parsing:** blank lines are ignored and malformed lines are skipped (or raised with `strict=True`).

## Future scope

- Collaborative and content-based filtering
- Real-time log streaming
- Web UI (React) for visualizing recommendations
- A/B testing of recommendation strategies

## License

MIT
