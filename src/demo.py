"""Demo: one week of planned posts, scored, queued for approval. No posting."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from social_agent import ApprovalQueue, BrandVoice, content_calendar  # noqa: E402

if __name__ == "__main__":
    topic = " ".join(sys.argv[1:]) or "gradient descent"
    voice = BrandVoice(name="Unwrapping AI", tone="teacher")
    calendar = content_calendar(topic, voice, days=7)
    for post in calendar:
        print(f"{post.day:<10} {post.platform:<15} score={post.score:>3}  {post.hook}")
        print(f"           {' '.join(post.hashtags)}")
    queue = ApprovalQueue()
    queue.add_all(calendar)
    queue.approve(0)
    queue.reject(1)
    print("\nApproval queue (nothing is posted automatically):", queue.summary())
    best = max(calendar, key=lambda p: p.score)
    print(f"Strongest draft: {best.day} ({best.score}/100) - {best.hook}")
