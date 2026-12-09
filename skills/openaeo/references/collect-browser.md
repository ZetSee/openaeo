# Collecting answers in the browser

Use this when you have browser tools that act in the user's own browser (for example Claude in Chrome). It replaces the paste pack: you ask each engine yourself and save what it said. The user's browser is signed in to their accounts, so the most important rule is to keep their history and memory out of the answers and the audit out of their history.

## Before you start

1. Tell the user how long it will take (about a minute per answer: 25 prompts × 5 engines is about two hours, plus the samples in Step 2) and ask them not to use the tabs you open.
2. Open a new tab for each engine. Don't reuse the user's own tabs.
3. Record for the report: the date, the country (and the city, if an engine shows one), and whether each engine was used signed in or signed out.
4. If an engine shows a sign-in wall, a CAPTCHA or a "verify you are human" check, stop for that engine and ask the user. Never solve CAPTCHAs, sign in, or accept terms for the user.

## One clean chat per prompt

| Engine | How to keep it clean |
|---|---|
| ChatGPT (chatgpt.com) | Turn on Temporary Chat before every prompt, and start a new temporary chat for each one. |
| Google AI Mode | Use the AI Mode tab on google.com (or google.com/search?udm=50&q=...). Prefer a signed-out or private window; if only the signed-in profile is available, say so in the report, because Google personalizes. Start a new AI Mode search per prompt. |
| Google AI Overview | Search the prompt on normal google.com results. If an AI Overview appears, save it to `aeo/answers/aioverview/<id>.md`; if none appears, write "No AI Overview" in that file. |
| Gemini (gemini.google.com) | Use a temporary chat if the app offers one; otherwise a new chat per prompt, and say in the report that Gemini was collected with history on. |
| Perplexity (perplexity.ai) | Use incognito mode if available; a new thread per prompt. |
| Copilot (copilot.microsoft.com) | A new conversation per prompt; signed out if possible. |
| Claude (claude.ai) | Only if you couldn't run Claude clean from the command line: an incognito chat, a new one per prompt. |

Type the prompt exactly as written in `aeo/prompts.md`. Don't add context, a location or "please". Wait until the answer has finished (no more text arriving, sources shown) before you read it.

## What to save

One file per answer, `aeo/answers/<engine>/<id>.md`, in this format:

```markdown
<the answer text, word for word, including headings and lists>

## Sources
- https://the-first-cited-url
- https://the-second-cited-url

## Product cards
- <product name> | <merchant or brand shown> | <price shown>
- <product name> | <merchant or brand shown> | <price shown>
```

- **Answer text:** read it from the page (page text, not a screenshot) and save it word for word. Don't summarize, fix or trim it. If the engine wrote something like "I can't browse right now", save that too.
- **Sources:** every link the answer cites, in the order shown: inline citations, the sources panel, "learn more" links. Open the sources panel if it's collapsed. Save full URLs, not just domains.
- **Product cards:** many engines show a carousel or grid of products with a merchant and price. List each card in the order shown, one per line, as product | merchant | price. If there are no cards, leave the section out. The scorer reads this section separately, so a brand that only appears in cards is counted as a card appearance, not a mention in the answer.
- **Ads:** if the engine marks something as sponsored or an ad, keep it out of the answer text and product cards and list it under a `## Sponsored` section instead.

## Samples

For the sample runs in Step 2, repeat the same prompt in a fresh clean chat and save it under the same file name in `aeo/answers-s2/` and `aeo/answers-s3/`.

## Afterwards

Close the tabs you opened. Tell the user which engines were collected signed in, signed out or with history on, and list any prompt you couldn't collect and why.
