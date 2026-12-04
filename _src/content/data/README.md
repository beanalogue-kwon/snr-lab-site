# Page content

These three JSON files hold the Team Member, Projects and Our Story pages.
They are written by the lab's admin page (https://admin.beanalogue.com) and read by
`_src/content/_jsoncontent.py`; `build.py` renders the pages from them.

Editing by hand works too: keep both languages filled in, use image numbers that
exist under `_src/assets/<page>/`, and commit — the *Build site from content*
workflow renders the HTML.
