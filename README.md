# Garden classes

Design Poppy's core as four small Python classes, then build and test them.

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    pytest

1. Read `feature_request.md` and list the things it mentions (beds, crops, and so on).
2. Ask AI for a class diagram from the request alone. Save it as `diagrams/draft_plain.mmd`.
3. Ask again with `design_reference.md` attached. Save it as `diagrams/draft_guided.mmd`.
4. Compare, cut anything nobody asked for, save your version as `diagrams/final.mmd`.
5. Fill in `models.py`. Then grow `tests/test_models.py`.
