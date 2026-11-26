# Working with AI: Ask Better, Share Less

You do not need a special "astronomy AI." A general assistant is a good
thinking partner if you give it clear context and check the facts. This lesson
is about getting useful answers without handing over your life story or
believing every number that appears on screen.

## Pick a tool you can live with

Any of these patterns can work:

- **A general chat assistant** in a browser or app. Easiest to start.
- **A local model** running on your own computer through a tool such as Ollama
  or LM Studio. Private by default, but slower and less capable on small
  machines.
- **An offline planetarium app** such as Stellarium or KStars. Not an AI, but
  the right tool for positions and sky maps.

You can mix them. Many people use a local planetarium app for "where is it
tonight?" and a chat assistant for "explain it like I am new."

## The privacy baseline

You never need to give an AI your home address, phone number, workplace,
medical details, or exact observing coordinates. For astronomy help, a region
is enough:

- Good: "northern Indiana, suburban backyard, late October."
- Also good: "about 40 degrees north latitude."
- Not needed: your street address, GPS pin, or a photo with location data.

Practical habits:

1. **Use a nickname, not your full name,** if a tool asks who you are.
2. **Round your location** to a state, province, or region.
3. **Strip photo metadata** before uploading an image. Most phones can remove
   location when sharing.
4. **Do not paste private logs** into a cloud tool. Summarize them, or use a
   local model, or keep the personal details out.
5. **Turn off training** on your data if the tool offers that setting and you
   care about it.

This manual contains no API keys, accounts, or personal data, and you should
not add any to your own copies of these files.

## The four-part prompt

A useful astronomy prompt usually has four parts:

1. **Role** — who the assistant should be.
2. **Context** — your experience, gear, region, and time.
3. **Task** — the specific thing you want.
4. **Constraints** — length, tone, format, and what to avoid.

Example:

```text
You are a patient amateur astronomy mentor.

Context: I am a complete beginner in northern Indiana. I have 10x50
binoculars and a backyard with moderate light pollution. I can observe for
about 90 minutes after 9 p.m. this Saturday in late October.

Task: Give me a realistic target list of five objects, in the order I should
try them, with one sentence on what each looks like through binoculars.

Constraints: Plain English. No more than 350 words. Mark any fact I should
verify, and name the official source I could use.
```

That prompt works because the assistant does not have to guess your situation.
It also asks for verification pointers instead of blind trust.

## Ask for the shape you want

AI is happy to reformat. Useful requests:

- "Give me a table with columns: target, how to find it, what I will see,
  difficulty."
- "Turn this into a checklist I can print."
- "Explain it twice: once in two sentences, once in eight."
- "Ask me three questions to check whether I understood."
- "List the assumptions you made."

If an answer is too long, say "cut this to five bullets." If it is too vague,
say "be specific about direction and time." You are allowed to steer.

## Follow-ups are where the value is

The first answer is a draft. The second and third are usually better.

Try:

- "Which part of that is most likely to be out of date?"
- "What would a local astronomy club tell me that you cannot?"
- "Show me how to verify the moon phase and planet positions myself."
- "Rewrite that for someone who is tired and reading on a phone."

## Watch for confident nonsense

Common AI slips in astronomy:

| Slip | What it looks like | How to catch it |
| --- | --- | --- |
| Stale sky | Planet in the wrong constellation tonight | Check a planetarium app or JPL |
| Invented catalog | A neat-sounding NGC number that does not exist | Look it up in SIMBAD |
| Wrong scale | "Magnitude 1 is dimmer than magnitude 6" | Remember: lower magnitude = brighter |
| Time zone fog | "Visible at 8 p.m." with no zone or date | Ask for date, time, and time zone |
| Distance drift | A galaxy distance that changed last year | Prefer NASA, Gaia, or NED |
| Hype | "Once-in-a-lifetime supermoon" | Check NASA or your local club |

None of these make AI useless. They make it a drafting tool. The next lessons
build the checking habit into every workflow.

## A simple division of labor

| Job | Best tool |
| --- | --- |
| Explain a concept | AI chat |
| Draft a plan or checklist | AI chat |
| Suggest targets for a season | AI chat, then verify |
| Show the sky right now | Planetarium app |
| Confirm a name or catalog entry | SIMBAD or IAU |
| Confirm a planet position | JPL or planetarium app |
| Confirm a meteor shower peak | International Meteor Organization |
| Confirm a variable star | AAVSO |
| Learn your own gear | The manufacturer's manual |

## Accessibility and low-energy options

AI can make astronomy easier to reach:

- Ask for large-print versions of checklists.
- Ask for audio-friendly scripts you can read aloud.
- Ask for a seated observing plan if standing is hard.
- Ask for a 20-minute "low spoons" session when you are tired.
- Ask for a text description of an image if screens are difficult.

The sky does not require a marathon. A ten-minute look at the Moon counts.

## Exercise: build your own prompt

Take this skeleton and fill it in:

```text
You are a patient amateur astronomy mentor.

Context: I am a [beginner / returning / intermediate] observer in
[region]. I have [eyes / binoculars / telescope / camera]. I can observe
for [minutes] on [night] and the sky is [dark / suburban / city].

Task: [one specific thing].

Constraints: Plain English, [length], and tell me which facts to verify
against an official source.
```

Run it twice with two different targets. Compare the answers. Notice which
parts are stable and which parts change. That is your first lesson in what to
trust and what to check.

Next: [Planning a Session](02-planning-a-session.md)
