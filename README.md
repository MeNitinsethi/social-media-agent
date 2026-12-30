# Social Media Agent

[![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/MeNitinsethi/social-media-agent/blob/main/notebook.ipynb)

Topic + brand voice in, a week of hooks, captions, hashtags and scores out — into an approval queue, never auto-posted.

## The story, in plain words

A good social-media assistant does the boring first draft: a calendar, ten hook options, captions in your voice, hashtags, and an honest score of which post is strongest. The human still approves everything. This project is that assistant as offline code — it plans and scores, and deliberately has no posting function at all.

## Why this is used

Consistency beats inspiration. Creators and small teams need a repeatable pipeline from one topic to a week of posts, with a quality rubric so weak drafts get fixed before they go out, and an approval step so nothing publishes unreviewed.

## Where else this pattern is usable

Creator content calendars, startup social planning, course/lesson promotion, internal comms drafting, and teaching content strategy with a transparent scoring rubric.

## How Nitin can explain he worked on it

> "I built a content pipeline: template-based hook generation tuned by a brand-voice profile, caption and hashtag builders, a weighted virality rubric (hook strength, clarity, call to action, length, hashtags), a calendar planner, and an approval queue state machine. No posting integration by design — approval is the product boundary."

## Architecture

Topic + BrandVoice -> hooks (templates x voice tone) -> captions + hashtags -> virality rubric scoring -> calendar across days/platforms -> ApprovalQueue (pending -> approved/rejected). Deterministic, offline, no platform APIs.

```text
src/social_agent.py   core logic (original code, stdlib + numpy only)
src/demo.py            runnable demo, offline, no paid APIs
tests/                 unittest suite (run it below)
notebook.ipynb         guided walkthrough with numbers and charts
```

## Run it

```bash
pip install -r requirements.txt
python src/demo.py
python -m unittest discover -s tests -v
```

Everything runs offline. There are no API keys, no network calls and no
paid services. Open `notebook.ipynb` for the explained walkthrough.

## Inspiration credit

Inspired by the project list in the Instagram series **'30 AI Projects'**
by **@jaggs.hq**, credited here as a reference for the idea only. All code,
text and data in this repository are original and written from scratch;
no third-party code was copied.
