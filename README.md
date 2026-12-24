
<!-- run python project  -->
uvicorn  app.main:app --reload
uvicorn app.main:app --host 0.0.0.0 --port 8000
uvicorn app.main:app --host 0.0.0.0 --port 8000 --workers ...


<!-- db migration and creating tables  -->
alembic revision --autogenerate -m "create items table"
alembic upgrade head


<!-- we import table in alembic folders env.py -->
"/home/vishal/aiml project/backend/alembic/env.py"

create an empty merge revision that ties both branches together:

Bash
alembic merge heads -m "merge migrations"
alembic upgrade head
One quick tip to avoid conflicts
If the two changes touch the same table/column, review the merged order carefully (or rebase and regenerate your migration before merging the PR).

Running alembic check or alembic heads in CI catches multiple-head conflicts before they reach production.
