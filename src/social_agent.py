"""Social Media Agent: calendar + hooks/captions/hashtags + scoring + queue.

Original code. Planning only: there is intentionally NO posting function.
Everything lands in an approval queue for a human. Stdlib only.
"""
from __future__ import annotations

import re
from dataclasses import dataclass, field

HOOK_TEMPLATES = [
    "Stop scrolling: {topic} explained in 30 seconds",
    "Most people get {topic} wrong. Here is the fix",
    "I wish someone had taught me {topic} like this",
    "{topic}, but make it simple",
    "3 mistakes beginners make with {topic}",
    "What nobody tells you about {topic}",
    "Learn {topic} with one real example",
]
TONE_OPENERS = {
    "teacher": "Let us learn this step by step.",
    "friendly": "Quick one for you today.",
    "expert": "Here is the practitioner view.",
}
PLATFORMS = ["Instagram", "YouTube Shorts", "LinkedIn"]
DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]


@dataclass
class BrandVoice:
    name: str = "Unwrapping AI"
    tone: str = "teacher"
    audience: str = "beginners"
    cta: str = "Save this for your next study session"


@dataclass
class Post:
    day: str
    platform: str
    topic: str
    hook: str
    caption: str
    hashtags: list
    score: int
    status: str = "pending"


def generate_hooks(topic: str, voice: BrandVoice, count: int = 5) -> list[str]:
    if not topic.strip():
        raise ValueError("topic must not be empty")
    hooks = [t.format(topic=topic.strip()) for t in HOOK_TEMPLATES]
    return hooks[:count]


def generate_hashtags(topic: str, voice: BrandVoice) -> list[str]:
    words = re.findall(r"[a-z0-9]+", topic.lower())
    tags = ["#" + "".join(words)] if words else []
    tags += ["#" + w for w in words]
    tags += ["#LearnAI", "#MachineLearning", "#" + voice.name.replace(" ", "")]
    seen, unique = set(), []
    for tag in tags:
        if tag.lower() not in seen:
            seen.add(tag.lower())
            unique.append(tag)
    return unique[:8]


def generate_caption(topic: str, hook: str, voice: BrandVoice) -> str:
    opener = TONE_OPENERS.get(voice.tone, TONE_OPENERS["teacher"])
    return (f"{hook}. {opener} Today we break down {topic.strip()} for "
            f"{voice.audience}, with one clear example and zero jargon. "
            f"{voice.cta}.")


def virality_score(hook: str, caption: str, hashtags: list) -> dict:
    """Transparent rubric, 0-100. A planning aid, not a promise of views.

    Each component is graded, not pass/fail, so drafts actually separate:
    a hook with two curiosity triggers outscores a plain statement, and an
    over-long caption loses clarity points gradually.
    """
    triggers = ("stop", "mistake", "wrong", "nobody", "wish", "secret", "never")
    hits = sum(1 for w in triggers if w in hook.lower())
    breakdown = {}
    breakdown["hook"] = min(8 + 6 * hits + (5 if any(ch.isdigit() for ch in hook) else 0), 25)
    hook_words = len(hook.split())
    breakdown["length"] = 15 if 8 <= hook_words <= 12 else (10 if 5 <= hook_words <= 15 else 5)
    caption_words = len(caption.split())
    breakdown["clarity"] = 20 if caption_words <= 35 else (14 if caption_words <= 45 else 8)
    breakdown["cta"] = 20 if any(w in caption.lower() for w in
                                 ("save", "follow", "comment", "share")) else 0
    breakdown["hashtags"] = 20 if 4 <= len(hashtags) <= 7 else (12 if hashtags else 0)
    return {"total": sum(breakdown.values()), "breakdown": breakdown}


def content_calendar(topic: str, voice: BrandVoice, days: int = 7) -> list[Post]:
    if days < 1 or days > 7:
        raise ValueError("days must be between 1 and 7")
    hooks = generate_hooks(topic, voice, count=len(HOOK_TEMPLATES))
    posts = []
    for i in range(days):
        hook = hooks[i % len(hooks)]
        caption = generate_caption(topic, hook, voice)
        hashtags = generate_hashtags(topic, voice)
        score = virality_score(hook, caption, hashtags)["total"]
        posts.append(Post(day=DAYS[i], platform=PLATFORMS[i % len(PLATFORMS)],
                          topic=topic.strip(), hook=hook, caption=caption,
                          hashtags=hashtags, score=score))
    return posts


@dataclass
class ApprovalQueue:
    """Human approval gate. Approving here still does not post anything."""
    posts: list = field(default_factory=list)

    def add_all(self, posts):
        self.posts.extend(posts)
        return len(self.posts)

    def pending(self):
        return [p for p in self.posts if p.status == "pending"]

    def approve(self, index: int) -> Post:
        post = self.posts[index]
        post.status = "approved"
        return post

    def reject(self, index: int) -> Post:
        post = self.posts[index]
        post.status = "rejected"
        return post

    def summary(self) -> dict:
        counts = {"pending": 0, "approved": 0, "rejected": 0}
        for post in self.posts:
            counts[post.status] += 1
        return counts
