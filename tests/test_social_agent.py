import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
from social_agent import (  # noqa: E402
    ApprovalQueue, BrandVoice, content_calendar, generate_caption,
    generate_hashtags, generate_hooks, virality_score,
)


class TestSocialAgent(unittest.TestCase):
    def setUp(self):
        self.voice = BrandVoice()

    def test_hooks_mention_topic(self):
        hooks = generate_hooks("gradient descent", self.voice)
        self.assertEqual(len(hooks), 5)
        self.assertTrue(all("gradient descent" in h for h in hooks))

    def test_empty_topic_raises(self):
        with self.assertRaises(ValueError):
            generate_hooks("  ", self.voice)

    def test_hashtags_unique_and_capped(self):
        tags = generate_hashtags("gradient descent basics", self.voice)
        self.assertLessEqual(len(tags), 8)
        self.assertEqual(len(tags), len(set(t.lower() for t in tags)))
        self.assertTrue(all(t.startswith("#") for t in tags))

    def test_caption_contains_cta(self):
        caption = generate_caption("k-means", "Stop scrolling: k-means", self.voice)
        self.assertIn("Save this", caption)

    def test_virality_score_bounds_and_breakdown(self):
        result = virality_score("Stop scrolling: most people get this wrong today",
                                "Save this post for later", ["#a", "#b", "#c"])
        self.assertGreaterEqual(result["total"], 0)
        self.assertLessEqual(result["total"], 100)
        self.assertEqual(result["total"], sum(result["breakdown"].values()))

    def test_calendar_shape(self):
        calendar = content_calendar("decision trees", self.voice, days=7)
        self.assertEqual(len(calendar), 7)
        self.assertEqual(calendar[0].day, "Monday")
        self.assertTrue(all(p.status == "pending" for p in calendar))

    def test_calendar_rejects_bad_days(self):
        with self.assertRaises(ValueError):
            content_calendar("x", self.voice, days=9)

    def test_approval_queue_flow(self):
        queue = ApprovalQueue()
        queue.add_all(content_calendar("svm", self.voice, days=3))
        queue.approve(0)
        queue.reject(1)
        self.assertEqual(queue.summary(),
                         {"pending": 1, "approved": 1, "rejected": 1})
        self.assertEqual(len(queue.pending()), 1)


if __name__ == "__main__":
    unittest.main()
