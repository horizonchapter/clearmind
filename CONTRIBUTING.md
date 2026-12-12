# Contributing

The most useful thing you can send is a message ClearMind handled badly.

1. Open an issue with the message you sent, the answer you got and what you expected. Remove anything private first.
2. To change the skill, edit `skills/clearmind/SKILL.md` and keep it short. A new rule should fix a real failure, so show it.
3. If you can, add the case to `bench/cases/` and run the bench:

```bash
cd bench
BENCH_GO=1 python bench2.py ../skills/clearmind/SKILL.md my-run cases/cas_reel.json 3
```

It needs the `claude` CLI and uses your quota.
