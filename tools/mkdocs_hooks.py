"""Small adjustments so the lessons look the same on the site as on GitHub.

GitHub renders Markdown inside <details> (the hidden answers). MkDocs only does that
when the tag carries markdown="1", so we add it while building the site.
"""

import re

DETAILS = re.compile(r"<details>")


def on_page_markdown(markdown, **kwargs):
    return DETAILS.sub('<details markdown="1">', markdown)
