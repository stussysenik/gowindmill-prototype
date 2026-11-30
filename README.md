# Windmill AI Performance Reviews — FastHTML prototype

A single-file FastHTML mock of https://gowindmill.com/ built with scandinavian design tokens and constrained-todo styling, featuring a live AI-draft tone picker via htmx.

## Quickstart

1.  **Start the server**

    ```bash
    python3 app.py
    ```

    The app runs on `http://localhost:8000` (Uvicorn + FastHTML). Open your browser to that address.

2.  **Verify with curl**

    ```bash
    # Home page
    curl http://localhost:8000/

    # Draft tone picker (HTMX fragment, send HX-Request header)
    curl -H "HX-Request: true" "http://localhost:8000/draft?tone=glowing"
    ```

3.  **Run the tests** (optional — TestClient example)

    ```python
    from starlette.testclient import TestClient
    import importlib.util; spec = importlib.util.spec_from_file_location("gm", "app.py"); gm = importlib.util.module_from_spec(spec); spec.loader.exec_module(gm)
    c = TestClient(gm.app)
    assert c.get("/").status_code == 200
    assert c.get("/draft?tone=corrective", headers={"HX-Request": "true"}).status_code == 200
    ```

## Design

- **Tokens** (scandinavian system): canvas #fff, ink #000, --ink-2/3/ line/hover/pressed alpha ladder, --radius 6px, Inter font.
- **Layout**: monochrome surface (--canvas), ink ink-2/ink-3 for UI, --line 10% rules, --hover 5% emphasis.
- **Components**: masthead nav, hero with two-column CTA, full performance-stack feature rows, Sarah-journey Slack mock with draft tone picker, quote band, real-user feedback, pill-primary CTA linking to `#cta`, footer with brand + links.
- **Interactions**: htmx `/draft` endpoint swaps the `#draft-region` inner HTML for balanced / glowing / corrective tones.

## Git

```bash
# Already initialised with a single commit (app.py).
# Add your remote and push:

git remote add origin <your-repo-url>
git branch -M main
git push -u origin main
```

## Stopping

Press **Ctrl+C** in the terminal — the server’s process tree will be released cleanly.

---

Built with FastHTML 0.14.12, Python 3.12.3, and scandinavian design tokens.