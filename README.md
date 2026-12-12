<p align="center">
  <img src="assets/banner.png" width="100%" alt="ClearMind: say it messy, miss nothing">
</p>

<h1 align="center">ClearMind</h1>

<p align="center"><strong>You talk in a mess. Built so your AI agent answers every part of it.</strong><br>
One skill file for long, messy, voice-dictated messages.</p>

<p align="center">
  <a href="https://github.com/horizonchapter/clearmind/releases/latest"><img src="https://img.shields.io/github/v/release/horizonchapter/clearmind?style=flat-square&labelColor=060A14&color=2F5BFF&label=release" alt="Release"></a>
  <a href="bench/"><img src="https://img.shields.io/badge/tested-76%20cases-2F5BFF?style=flat-square&labelColor=060A14" alt="Tested on 76 cases"></a>
  <img src="https://img.shields.io/badge/runs%20code-none-2F5BFF?style=flat-square&labelColor=060A14" alt="The skill runs no code">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-8E9AB2?style=flat-square&labelColor=060A14" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#-install">Install</a> · <a href="#-see-the-difference">See the difference</a> · <a href="#-who-it-is-for">Who it is for</a> · <a href="#-whats-inside">What's inside</a> · <a href="#-numbers">Numbers</a> · <a href="#-faq">FAQ</a>
</p>

```bash
npx skills add horizonchapter/clearmind
```

<div align="center">

| Same model (Claude Sonnet 5.5) | Without | With ClearMind | Difference |
|:---|:---:|:---:|:---:|
| Test cases passed, out of 76 | 25 | **52** | **2x more** |
| Average words per answer | 205 | **116** | **43% shorter** |
| Right answers on dictated messages, out of 36 | 21 | **30** | **+9** |

<sub>Measured on a pre-release build. The 76-case run without the skill is 1 pass, the others are 3. <a href="#-numbers">Method and limits</a>.</sub>

</div>

---

I talk to my AI by voice. Long blocks, three topics at once, a price I correct halfway through, a file I swear I attached. The answer would cover the first few things and quietly drop the rest.

ClearMind is the skill I wrote to stop that.

## ✦ See the difference

One dictated message with a corrected date, a corrected price, a chaser to write, an email that was never attached, an app idea and a brake noise:

> "…the client wants the mockup for Friday, well the 18th, no wait the 19th sorry, he said 450 euros for the home page, not 540, 450. Then I need to chase the other guy who hasn't paid the 800 euro invoice… I attached his last email so check what he said…"

| | Without the skill | With ClearMind |
|:---|:---|:---|
| **The missing email** | Mentioned in the second section | **The first line of the answer** |
| **What is still open** | No summary | **Checklist, one line per request** |
| **Length** | 279 words | **224 words** |
| **Full answer** | [Read](examples/english-without-skill.md) | [Read](examples/english-with-clearmind.md) |

Both kept 450 and noticed that the 19th is a Saturday. The difference is that with ClearMind you can see at a glance what is done and what is waiting on you:

```
Objectives
- [ ] Mockup, 450 €: due the 19th (Saturday), confirm the day.
- [x] Chaser, 800 €, 5 weeks: firm draft above.
- [ ] His last email: missing, paste it.
- [ ] Recipe app: parked until you want it.
- [x] Brake noise: garage within days; stop driving if warning signs.
```

<sub>Real outputs, one run each, so an illustration rather than a measurement. Full message: <a href="examples/english-message.txt">english-message.txt</a>. A longer pair in French: <a href="examples/french-before-after.md">french-before-after.md</a>.</sub>

## ✦ What it changes

| You do this | It is written to |
|---|---|
| Fire off six requests in one message | Answer all six, in your order |
| Say "540, no, 450" | Use 450 everywhere |
| Mention an attachment you never sent | Say so first, not guess the content |
| Give a date that falls on the wrong day | Flag it |
| Dictate "pass word" | Read "password" and tell you it did |
| Ask "good idea, right?" | Give a verdict, one real strength, and what would change it |
| Ask for a fix | Say "done" only with proof, otherwise "not checked" |

## ✦ Who it is for

| If you… | ClearMind gives you |
|:---|:---|
| **Dictate** your messages (Wispr Flow, Superwhisper, your phone's mic) | Your last correction kept, misheard words read and shown |
| **Send five things at once** (freelancers, founders, operators) | Five answers, in your order, and what is still open |
| **Code with agents** (Claude Code, Codex, Cursor) | "Done" with proof, or "not checked" |
| **Lose the thread in long text** (written with ADHD and autistic readers in mind) | Short blocks, literal words, numbered steps, one next action |

Skip it if you only ask one-line questions, or if you like a chatty assistant.

## ✦ What's inside

| File | What is in it |
|:---|:---|
| [`SKILL.md`](skills/clearmind/SKILL.md) | The whole skill, about 9,900 characters |
| [`references/examples.md`](skills/clearmind/references/examples.md) | Weak replies next to strong ones |
| [`references/thinking-tools.md`](skills/clearmind/references/thinking-tools.md) | Which method for which problem |
| [`references/sources.md`](skills/clearmind/references/sources.md) | How to check a fact before citing it |
| [`references/ai-patterns.md`](skills/clearmind/references/ai-patterns.md) | Phrases that make text read as machine-written |
| [`references/relais-handoff.md`](skills/clearmind/references/relais-handoff.md) | How to hand a long chat over to a new one |

The `references/` files are opened only when needed. `SKILL.md` has four parts:

| Part | What the agent does |
|---|---|
| **1. Read** | Reads to the last line and every attachment. Lists every request. The last self-correction wins. Says what is missing instead of guessing. |
| **2. Think** | Finds the real need, tests the idea (first facts, extreme case, how it fails, base rates), gives a verdict and a better option. Never agrees or disagrees by reflex. |
| **3. Reach the goal, prove it** | Writes down what "done" means, checks before claiming, never invents a source or a figure, never deletes, asks before paying, sending or publishing. |
| **4. Reply** | Shortest complete answer. Verdict first. A ticked checklist when there are several requests. |

**Before you install.** It is plain Markdown: the skill contains no script, no hook and no network call. You can [read all of it](skills/clearmind/SKILL.md) in a few minutes, and remove it by deleting one folder.

## ✦ Numbers

Same model on both sides (Claude Sonnet 5.5, low effort), isolated sessions, a separate judge that only scores content, length counted by a script.

| 76 test cases | No skill | ClearMind |
|---|---|---|
| Cases passed (content and length) | 25 / 76 | **52 / 76** |
| Answers with every criterion met | 54 / 76 (71 %) | **185 / 228 (81 %)** |
| Average words per answer | 205 | **116** |

| 12 dictated sentences | No skill | ClearMind |
|---|---|---|
| Answers with correct content | 21 / 36 | **30 / 36** |

On 4 long messages dictated for real by a heavy voice user: 7 / 12 with ClearMind, 0 / 12 without (not published, they are private).

Read these with care:

- ClearMind was measured on a pre-release build over 3 passes (the no-skill 76-case run is 1 pass). The released file was retested once on the 12 sentences: 11 / 12.
- Two passes of the same skill can differ by about 3 cases.
- Some rules were tuned on part of these cases. One model, one judge, cases written by me, in French.
- It still misses things: about one answer in five fails a content criterion.

Cases, raw answers and the runner are in [bench/](bench/).

## ✦ Install

**Any agent that supports skills** (Claude Code, Codex, Cursor and others):

```bash
npx skills add horizonchapter/clearmind
```

**Claude Code, as a plugin:**

```
/plugin marketplace add horizonchapter/clearmind
/plugin install clearmind@clearmind
```

**Claude.ai or the Claude app:** download `clearmind.zip` from the [latest release](https://github.com/horizonchapter/clearmind/releases/latest) and upload it in your skills settings.

**By hand:**

```bash
git clone https://github.com/horizonchapter/clearmind
mkdir -p ~/.claude/skills
cp -r clearmind/skills/clearmind ~/.claude/skills/
```

The numbers above come from Claude. Other agents read the same `SKILL.md`, but I have not benchmarked them.

## ✦ Use it

Talk as usual. To load it at the start of every session, add one line to your `CLAUDE.md` or `AGENTS.md`:

```
Use the clearmind skill at session start and after compaction.
```

Say "normal mode" to drop the layout.

## ✦ How it works

One file, about 9,900 characters, four sections: **Read**, **Think**, **Reach the goal and prove it**, **Reply**.

The thinking part borrows from people who were good at it (Rogers, Feynman, Einstein, Munger, Kahneman, Disney). The agent applies them quietly and only tells you what changes your next move. `references/` holds extra material, opened only when needed.

Why so much care about misheard words: in dictation the errors are homophones, names and numbers, and AI "cleanup" tends to break exactly those ([study](https://arxiv.org/abs/2608.03970), [study](https://arxiv.org/abs/2610.30385)).

## ✦ FAQ

**I don't use voice. Is it still useful?** Yes, for any message with several requests.

**Will my answers get shorter?** On average, 116 words against 205. It never cuts a requested item, a proof or a warning, so a long message still gets a full answer.

**Will it just agree with me?** It is written not to. Verdict first, and it holds its position until you bring a new fact.

**Other languages?** It answers in yours, labels included.

**Does it cost tokens?** Yes, a little: the file is loaded once per session.

## ✦ Contributing

The best contribution is a message it got wrong. [Open an issue](https://github.com/horizonchapter/clearmind/issues/new/choose) with what you sent (remove anything private), what you got and what you expected. See [CONTRIBUTING.md](CONTRIBUTING.md).

## ✦ More from Horizon Chapter

[memoire-relais](https://github.com/horizonchapter/memoire-relais) · [filtre-ia](https://github.com/horizonchapter/filtre-ia) · [decision-business](https://github.com/horizonchapter/decision-business) · [all projects](https://github.com/horizonchapter)

## ✦ Star history

<a href="https://www.star-history.com/#horizonchapter/clearmind&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=horizonchapter/clearmind&type=Date&theme=dark">
    <img alt="Star history chart for horizonchapter/clearmind" src="https://api.star-history.com/svg?repos=horizonchapter/clearmind&type=Date">
  </picture>
</a>

If ClearMind saved you from repeating yourself, a star helps other people find it.

## ✦ License

[MIT](LICENSE)
