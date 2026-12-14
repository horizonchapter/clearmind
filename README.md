<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/clearmind-logo-white.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/clearmind-logo-black.png">
    <img src="assets/clearmind-logo-white.png" width="360" alt="ClearMind">
  </picture>
</p>

<p align="center">A model-independent skill for voice dictation. Speak naturally and get a shorter, structured answer that keeps your requests, corrections and next steps.</p>

<p align="center">
  <a href="https://github.com/restdigital/clearmind/releases/latest"><img src="https://img.shields.io/github/v/release/restdigital/clearmind?style=flat-square&labelColor=151515&color=ffffff&label=release" alt="Release"></a>
  <a href="bench/"><img src="https://img.shields.io/badge/tested-76%20cases-ffffff?style=flat-square&labelColor=151515" alt="Tested on 76 cases"></a>
  <img src="https://img.shields.io/badge/runs%20code-none-ffffff?style=flat-square&labelColor=151515" alt="The skill runs no code">
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-ffffff?style=flat-square&labelColor=151515" alt="MIT license"></a>
</p>

<p align="center">
  <a href="#-install">Install</a> · <a href="#-see-the-difference">See the difference</a> · <a href="#-who-it-is-for">Who it is for</a> · <a href="#-whats-inside">What's inside</a> · <a href="#-test-results">Tests</a> · <a href="#-command-reference">Commands</a> · <a href="#-faq">FAQ</a>
</p>

```bash
npx skills add restdigital/clearmind
```

<div align="center">

| 76 test cases · Claude Opus 5.5, high effort | Without | With ClearMind | Difference |
|:---|:---:|:---:|:---:|
| Passed on content and length | 17 (22%) | **33 (43%)** | **+21 points** |
| Every content criterion met | 56 (74%) | **70 (92%)** | **+18 points** |
| Average words per answer | 312 | **205** | **34% fewer words** |

**26% fewer output tokens** on the same 76 cases with Claude Sonnet 5.5 (622 → 461).

<sub>Over 500 graded answers across the two models. <a href="#-test-results">Setup, figures and limits</a>.</sub>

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
| **Length** | 279 words | **224 words (20% shorter)** |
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

<sub>Real outputs from Claude Sonnet 5.5, one run each, so an illustration rather than a measurement. Full message: <a href="examples/english-message.txt">english-message.txt</a>. A longer pair in French: <a href="examples/french-before-after.md">french-before-after.md</a>.</sub>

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
| **Lose the thread in long replies** (hard to find the point in a wall of text) | Short blocks, literal words, numbered steps, one next action |

Skip it if you only ask one-line questions, or if you like a chatty assistant.

## ✦ What's inside

| File | What is in it |
|:---|:---|
| [`SKILL.md`](skills/clearmind/SKILL.md) | The instructions your agent follows from reading your message to checking its answer. |
| [`references/examples.md`](skills/clearmind/references/examples.md) | Side-by-side replies for missed requests, mid-sentence corrections and unsupported claims. |
| [`references/thinking-tools.md`](skills/clearmind/references/thinking-tools.md) | Richard Feynman for explaining from basics, Albert Einstein for testing an extreme case, Charlie Munger for asking how a plan could fail, Daniel Kahneman for checking base rates, and Carl Sagan for testing claims. |
| [`references/sources.md`](skills/clearmind/references/sources.md) | How to find the original source, check its date and show uncertainty when a claim cannot be verified. |
| [`references/ai-patterns.md`](skills/clearmind/references/ai-patterns.md) | Examples of stock phrases and repetitive patterns, with edits that put useful details first. |
| [`references/relais-handoff.md`](skills/clearmind/references/relais-handoff.md) | How to carry decisions, evidence and unfinished work into a new conversation. |

Your agent opens the reference files only when it needs them.

**Before you install.** [Read the instructions](skills/clearmind/SKILL.md) your agent will follow. The package contains text instructions and examples. Installing it adds no script, background process or connection to an external service.

## ✦ Test results

Every case is answered with and without the skill, in isolated sessions. A separate judge scores content only, a script counts words and tokens. Over 500 answers graded in total.

### Claude Opus 5.5, high effort

| 76 test cases | No skill | ClearMind |
|---|---|---|
| Cases passed (content and length) | 17 / 76 (22 %) | **33 / 76 (43 %)** |
| Answers meeting every content criterion | 56 / 76 (74 %) | **70 / 76 (92 %)** |
| Average words per answer | 312 | **205 (34 % fewer)** |

On 12 dictated messages, ClearMind met every content criterion on 9.

### Claude Sonnet 5.5, low effort (pre-release build)

| 76 test cases | No skill | ClearMind |
|---|---|---|
| Cases passed (content and length) | 25 / 76 (33 %) | **52 / 76 (68 %)** |
| Average words per answer | 206 | **117 (43 % fewer)** |
| Average output tokens | 622 | **461 (26 % fewer)** |

| 12 dictated messages, three runs each | No skill | ClearMind |
|---|---|---|
| Answers with correct content | 21 / 36 (58 %) | **30 / 36 (83 %)** |

Read these with care:

- Results move by a few cases from one run to the next.
- Token savings depend on the model. On Opus 5.5 at high effort, output tokens include thinking and were not lower (1,268 against 1,083), although the answers were shorter. Loading the skill also adds input tokens.
- One judge, cases written by me, in French.

The [test prompts](bench/cases), [model answers and scores](bench/results) and [script](bench/bench2.py) are public.

## ✦ Install

### Any app that supports Agent Skills

```bash
npx skills add restdigital/clearmind
```

### Claude Code · Plugin

![Claude Code plugin](https://img.shields.io/badge/Install-Claude_Code_plugin-ffffff?style=flat-square&labelColor=151515)

```
/plugin marketplace add restdigital/clearmind
/plugin install clearmind@clearmind
```

### Claude.ai · Web and desktop

Download `clearmind.zip` from the [latest release](https://github.com/restdigital/clearmind/releases/latest) and upload it in your skills settings.

### Claude Code · Manual install

```bash
git clone https://github.com/restdigital/clearmind
mkdir -p ~/.claude/skills
cp -r clearmind/skills/clearmind ~/.claude/skills/
```

The same [Agent Skills](https://agentskills.io/specification) file works with compatible apps, regardless of which model you select. In any other chat app, copy [SKILL.md](skills/clearmind/SKILL.md) into your instructions or paste it into the chat. The published benchmarks were run on Claude Opus 5.5 (high effort) and Claude Sonnet 5.5 (low effort).

## ✦ Use it

Talk as usual. To load it at the start of every session, add one line to your `CLAUDE.md` or `AGENTS.md`:

```
Use ClearMind at session start and after compaction. Respect the latest ClearMind mode I set.
```

Once loaded, say **ClearMind off** for your agent’s normal reply style and **ClearMind on** to bring it back. Use the [slash shortcuts](#-command-reference) in apps that expose them.

## ✦ How it works

```mermaid
flowchart TD
    A["Read · catch every request and correction"] --> B["Think · test the idea and find what matters"]
    B --> C["Do and verify · check the result against the request"]
    C --> D["Reply · verdict, evidence and what is still open"]
    classDef step fill:#151515,color:#FAFAFA,stroke:#B88C48,stroke-width:2px
    class A,B,C,D step
```

The [thinking reference](skills/clearmind/references/thinking-tools.md) maps each method to a decision. It also covers Carl Rogers for clarifying intent and the Disney strategy for developing ideas.

## ✦ FAQ

**I don't use voice. Is it still useful?** Yes, for any message with several requests.

**Will my answers get shorter?** Yes: 205 words against 312 on Opus 5.5. It never cuts a requested item, a proof or a warning, so a long message still gets a full answer.

**Will it just agree with me?** It is written not to. Verdict first, and it holds its position until you bring a new fact.

**Other languages?** It answers in yours, labels included.

**Does it save tokens?** Answers are shorter: 34% fewer words on Opus 5.5, and 26% fewer output tokens on Sonnet 5.5. On Opus 5.5 at high effort, total output tokens (thinking included) were not lower, and loading the skill adds input tokens.

## ✦ Command reference

| What you want | Any chat with the skill loaded | Native slash shortcuts |
|---|---|---|
| Turn ClearMind on | Say **ClearMind on** | `/clearmind on` |
| Return to normal replies | Say **ClearMind off** | `/clearmind off` |
| Check the current mode | Ask **ClearMind status** | `/clearmind status` |

The app decides which slash shortcuts are available. The direct shortcuts above were verified in Claude Code. If your app intercepts or does not register them, use the plain-text commands in the table.

Modes apply to the current conversation. If the app summarizes a long chat, the mode carries through when the summary preserves it.

## ✦ Contributing

The best contribution is a message it got wrong. [Open an issue](https://github.com/restdigital/clearmind/issues/new/choose) with what you sent (remove anything private), what you got and what you expected. See [CONTRIBUTING.md](CONTRIBUTING.md).

## ✦ Star history

<a href="https://www.star-history.com/#restdigital/clearmind&Date">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=restdigital/clearmind&type=Date&theme=dark">
    <img alt="Star history chart for restdigital/clearmind" src="https://api.star-history.com/svg?repos=restdigital/clearmind&type=Date">
  </picture>
</a>

If ClearMind saved you from repeating yourself, a star helps other people find it.

## ✦ License

[MIT](LICENSE)
