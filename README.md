# ClearMind

A skill for people who talk to their AI by voice, in long messy blocks, and are tired of the AI forgetting half of it.

You dictate 30 lines: a price you corrected twice, an attachment you forgot, three side questions, one "I'll send the logo tomorrow". ClearMind makes the agent list every request, keep the last correction, say what is missing, answer each item in order, and end with a checklist of what is actually done.

Works with Claude Code, Claude apps, and any agent that reads `SKILL.md`. One folder, no code to run.

## What changes

| Without | With ClearMind |
|---|---|
| Answers the first three requests, drops the fifth | One numbered answer per request, in your order |
| Keeps the price you said first | The last self-correction wins, everywhere |
| Guesses an attachment you never sent | Says first: "I did not receive it" |
| "Great idea!" | Verdict first, one real strength, what would change the verdict |
| 400 words, emojis, headings | Short blocks, plain words, numbered steps (ADHD and autism friendly) |
| "Done" with nothing behind it | Checklist: `[x]` with one line of proof, `[ ]` with the reason and next action |

Real before/after on a dictated message: [examples/before-after.md](examples/before-after.md).

## Results

Method, cases and raw answers are in [bench/](bench/). Same model (Claude Sonnet 5.5, low effort), isolated sessions, a separate judge that only scores content, length counted by script ([rules](bench/RULES.md)). The large runs were made on a pre-release build; the released file was retested once on the realistic set.

**76 cases** (50 general cases, 14 long dictated messages, 12 dictation reversals such as "no wait, I mean..."):

| Setup | Cases passed (content and length) | Answers with every content criterion met | Average words | Passes |
|---|---|---|---|---|
| No skill | 25 / 76 | 54 / 76 | 205 | 1 |
| ClearMind (pre-release) | **52 / 76** | **185 / 228 (81 %)** | **116** | 3, majority |

**Realistic dictation** (12 sentences written the way a real user dictates: misheard names, numbers spoken in words, a withdrawal at the end of the message, vague references to things the AI has not seen):

| Setup | Content correct | Passes |
|---|---|---|
| No skill | 21 / 36 answers | 3 |
| ClearMind (pre-release) | 30 / 36 answers | 3 |
| ClearMind 1.0.0 (released file) | 11 / 12 answers, 138 words on average | 1 |

On 4 long messages really dictated by a heavy voice-dictation user (pasted as they came, 3 passes = 12 answers, not published for privacy, so not reproducible from this repo): **7 / 12** with ClearMind (pre-release) against **0 / 12** without.

Why these rules: research on dictation shows the errors are homophones, proper names and numbers, and that AI "correction" breaks those most often ([Should We Type or Talk to LLM Agents?](https://arxiv.org/abs/2608.03970), [text-only LLM correctors break correct transcripts](https://arxiv.org/abs/2610.30385), [AssemblyAI on transcript correction](https://www.assemblyai.com/blog/best-llm-transcript-correction)). So ClearMind reads a doubtful word as the likeliest one, shows its reading in a few words, and never swaps a name, number or date silently.

What these numbers do not prove:
- Noise is about plus or minus 3 cases between two passes of the same skill.
- Rules were tuned on part of these cases.
- One model, one judge, cases written by the author (French, voice-dictation style). No human rating yet.
- 52 / 76 is not "perfect": about one answer in five still misses a content criterion, and about one in seven is longer than its cap.

## Install

Claude Code:
```
git clone https://github.com/horizonchapter/clearmind && cd clearmind
mkdir -p ~/.claude/skills/clearmind
cp SKILL.md ~/.claude/skills/clearmind/SKILL.md
cp -r references ~/.claude/skills/clearmind/
```
Other agents: put `SKILL.md` where your agent loads skills, or paste it as a system prompt.

Size: about 9,900 characters, loaded once per session. Say "normal mode" to switch the layout off.

## How it works

Four short sections: Read, Think, Reach the goal and prove it, Reply. The thinking methods are named (Rogers, Feynman, Einstein, Munger, Kahneman, Disney) so the agent applies them silently and only reports what changes an action. They work in any field. `references/` holds extra material opened only when needed.

## Run the tests yourself

```
cd bench
BENCH_GO=1 python bench2.py ../SKILL.md my-run cases/cas50.json,cases/pave.json 3
```
Needs the `claude` CLI. Pass `-` instead of the skill path to test without a skill. A case passes when every content criterion passes and the answer stays under its word cap, in the majority of passes.

## FAQ

**Does it make answers shorter?** Yes: 116 words on average against 205 without a skill, on the same 76 cases. It never cuts a requested item, a proof or a warning, so long messages stay long.

**Will it agree with me?** No. Verdict first, then why. It concedes only when you give a new fact.

**Does it work in other languages?** It answers in your language, labels included. The test cases are French.

## License

MIT.
