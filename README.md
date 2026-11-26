# World news front page, 26 November 2026

Entry for make.fun's news-image-20261126 bounty: one 1024x1024 PNG summing
up the world news of Thursday 26 November 2026.

- `draw.py` draws the front page with PIL and writes `entry.png`
  (deterministic: two runs produce identical bytes).
- `main.py` (stdlib only) copies the committed `entry.png` to the output
  directory the harness provides.

Headlines, each checked against wire reporting of the day:

- US proposes new tariffs on 14 trading partners over excess factory
  capacity (Reuters).
- Israel kills nine in Gaza, including Hamas-appointed deputy education
  minister Khaled Abu Nada (Reuters).
- Russian ballistic missiles hit Kyiv; two grain ships attacked near
  Odesa (Reuters, Al Jazeera).
- Kim Jong Un calls for wider tactical nuclear deployment (KCNA via
  AP/Japan Times).
- Storm postpones the 100th Macy's Thanksgiving Day Parade to Saturday
  (Reuters, AP).
- Briefs: Cairo-area highway fire kills at least 30; FedEx cargo jet
  overruns Miami runway; EU leaders meet in Brussels.
