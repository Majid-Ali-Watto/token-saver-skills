---
name: concise-code
description: >-
  Short, meaningful explanations and code comments: no code repeated in replies, one-line comments that say why,
  docstrings no longer than the function needs. Use whenever writing, changing or explaining code.
---

# Short explanations and comments

Every line of a reply or a comment is read and paid for. Keep what carries meaning, drop the rest.

## Replies about code

- Lead with the result: what changed or what the answer is, in 1-3 sentences or a few bullets.
- Do not paste code you already wrote to a file. Point to it: `path/file.py:42`. Show a snippet only when the
  reply is about those lines, and keep it under ~15 lines.
- Explain the why and anything surprising; skip what the code plainly shows.
- No restating the request, no step-by-step narration, no closing recap of every change.
- Go into detail only when asked.

## Comments in code

- Comment the why: a reason, a constraint, a unit, an edge case, a workaround and its cause. Never restate the
  line below it.
- One line, two at most. No paragraphs, no banners, no section dividers.
- A comment is shorter than the code it explains. Obvious code gets none.
- No change notes in code ("added X", "fixed bug", "new:"): that belongs in the commit message.
- Match the comment style already in the file. Do not add comments to code you did not touch, and keep existing
  comments that are still true.

## Docstrings and function descriptions

- One summary line, in the project's style (imperative: "Return the active users.").
- Add parameters, return value or errors only when names and types do not already say it, or when the project's
  style or a public API requires it. Then one short line each.
- A 3-line function gets one line or nothing; never a docstring longer than its body.

## Examples

```python
# Bad
def is_expired(token):
    """
    This function checks whether the given token is expired or not. It takes a token
    object as input and compares its expiry time with the current time, returning
    True if the token has expired and False otherwise.
    """
    # get the current time
    now = time.time()
    # compare and return
    return token.exp < now

# Good
def is_expired(token):
    """Return True if the token's expiry has passed."""
    return token.exp < time.time() - CLOCK_SKEW  # allow for server clock drift
```

Bad reply: "Here is the updated file:" followed by the whole file, then a list restating each line.
Good reply: "Fixed in `auth.py:18`: expiry now allows 30 s clock skew, which caused the random 401s."
