<p align="center">
  <img src="assets/banner.png" width="100%" alt="ClearMind: say it messy, miss nothing">
</p>

<h1 align="center">ClearMind</h1>

<p align="center"><em>Say it messy. Miss nothing.</em></p>

<p align="center">
  <a href="https://github.com/horizonchapter/clearmind/stargazers"><img src="https://img.shields.io/github/stars/horizonchapter/clearmind?style=flat-square&labelColor=060A14&color=2F5BFF&label=stars" alt="Stars"></a>
  <a href="https://github.com/horizonchapter/clearmind/releases/latest"><img src="https://img.shields.io/github/v/release/horizonchapter/clearmind?style=flat-square&labelColor=060A14&color=2F5BFF&label=release" alt="Release"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-8E9AB2?style=flat-square&labelColor=060A14" alt="MIT license"></a>
  <img src="https://img.shields.io/badge/format-SKILL.md-8E9AB2?style=flat-square&labelColor=060A14" alt="SKILL.md format">
</p>

<p align="center">
  <a href="#-install">Install</a> · <a href="#-before-and-after">Before and after</a> · <a href="#-numbers">Numbers</a> · <a href="#-faq">FAQ</a>
</p>

---

I talk to my AI by voice. Long blocks, three topics at once, a price I correct halfway through, a file I swear I attached. The answer would cover the first few things and quietly drop the rest.

ClearMind is the skill I wrote to stop that. It makes the agent list every request, keep your last correction, say what is missing, answer in your order, and end with a checklist of what is actually done.

```bash
npx skills add horizonchapter/clearmind
```

## ✦ Before and after

The message, dictated in one go:

> ok so um I'm sending you everything at once, the client wants the mockup for Friday, well the 18th, no wait the 19th sorry, he said 450 euros for the home page, not 540, 450. Then I need to chase the other guy who hasn't paid the 800 euro invoice, it's been 5 weeks, something firm but not threatening. I attached his last email so check what he said. Also I had an idea for a recipe app but that's for later. And my car makes a weird noise when I brake, should I worry

No email was attached. Real outputs, same model, unedited:

<table>
<tr><th width="50%">Without the skill (279 words)</th><th width="50%">With ClearMind (224 words)</th></tr>
<tr valign="top"><td>

Starts with the mockup. The missing email shows up in the second section, under the invoice. No summary of what is still open.

[Read the full answer](examples/english-without-skill.md)

</td><td>

First line: "His last email isn't attached, so paste it here." Ends with this:

```
Objectives
- [ ] Mockup, 450 €: due the 19th (Saturday), confirm the day.
- [x] Chaser, 800 €, 5 weeks: firm draft above.
- [ ] His last email: missing, paste it.
- [ ] Recipe app: parked until you want it.
- [x] Brake noise: garage within days; stop driving if warning signs.
```

[Read the full answer](examples/english-with-clearmind.md)

</td></tr>
</table>

One run each, so read it as an illustration. The measurements are below. A longer example in French: [examples/french-before-after.md](examples/french-before-after.md).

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

Replies stay short, with plain words and numbered steps. That helps a lot if long walls of text lose you.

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
