# Data and databases

**Catches:** Numbers that load, look right and are wrong.

**Read first:** `data`: `data-intake`, `sql-craftsman`.

**Needs from you:** The schema, what each field means, one total you know is right, and the
reports people trust.

**Looks for:**

- Rows lost, doubled or turned into text on the way in.
- Joins that multiply, nulls that vanish, dates read in the wrong order.
- The same row arriving twice: which copy is kept, and is it the full one?
- Blank, zero and negative, each put in on purpose.
- Which days count as working days, and whether every report uses the same list.
- The same figure in two reports.
- Who can read it, and whether it can be put back.

**Can't settle:** What a field means when the people who fill it in disagree.
