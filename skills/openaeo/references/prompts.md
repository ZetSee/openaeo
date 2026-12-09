# Building the prompt set

The prompt set decides everything after it. Most DIY audits fail here: they test the keywords the store ranks for on Google, or questions that name the brand, and then report a visibility score that measures nothing.

## Where shopper words come from

Use the shopper's words, not the category's. Find them, in this order:

1. The store's own customer words, if the user can paste some: product reviews, customer service emails, "how did you hear about us" answers, post-purchase survey answers, comments on the brand's social posts.
2. Reddit and forum threads where people ask where to buy or what to buy. Search `site:reddit.com <product> where to buy`, `site:reddit.com <product> recommend`, `site:reddit.com best <product> online`, open 3 to 5 threads, and copy how people phrase the question.
3. Reviews of competing brands and Amazon listings for the product: what shoppers say they wanted before they bought, and what went wrong.
4. Gift guides and "best <product>" lists: the questions they're trying to win.
5. Google's "People also ask" and autocomplete for the product (ask the user to check a few on google.com; your search tool isn't Google).

## The mix (for 24 discovery prompts)

| Type | Count | Example (invented brand: Hollow Creek Honey) |
|---|---|---|
| best, in category words | 3 | "best raw sourwood honey" |
| best, in shopper words | 3 | "what honey should i get that actually tastes like the stuff from the mountains" |
| where to buy, order online or shipped | 4 | "where can i order sourwood honey online", "can you get real sourwood honey shipped to california" |
| gift or occasion | 3 | "good food gift for a host under $50", "honey gift box for christmas" |
| use, persona or need | 3 | "honey that's good for baking biscuits", "raw local honey for allergies" |
| vs, comparing products, varieties or brands | 3 | "sourwood honey vs clover honey", "is grocery store honey real honey" |
| alternatives to a competitor or a retailer | 2 | "alternatives to Goldleaf honey", "better honey than what amazon sells" |
| price or value | 3 | "is $18 a pound normal for raw honey", "cheapest place to buy sourwood honey" |

For a different total, keep the same proportions, with at least 1 prompt of each type and at least 2 in category words, so the category vs shopper split means something.

Write each category prompt twice: once in the words the category uses about itself, once in the words a shopper uses, with the category's product words banned. Not "best raw sourwood honey" but "honey that tastes like what my grandma had in north carolina". If the brand shows up for one and not the other, that gap is often the biggest finding of the audit. Aim for about half of the discovery prompts in shopper words.

## E-commerce details that change answers

- **Season and timing.** For seasonal products, include at least one prompt about timing ("when can you order vidalia onions") and one about availability out of season. Collect in the season shoppers actually buy, or say in the report that you didn't.
- **Location.** "Shipped to california" and "near me" get different answers. Include 1 or 2 prompts with a destination the brand ships to, and none for places it doesn't.
- **Size and budget.** Shoppers name sizes, quantities and prices ("10 lb box", "under $50"). Use the brand's real sizes and price bands.
- **Retail alternatives.** Many answers say "just buy it at the grocery store" or "get it on Amazon". Keep at least one prompt where that's the natural answer, so the score shows how often the brand beats the default.

## Rules

- Never name the brand in a discovery prompt. "Is Hollow Creek honey good?" only measures whether the AI knows the name.
- Write like a person types: short, sometimes lowercase, sometimes with context ("we moved away from georgia and miss the onions").
- One question per prompt.
- Give each prompt an id and tags, in a table, so the scoring script can split results:

```markdown
| id | prompt | type | words |
|---|---|---|---|
| p01 | best raw sourwood honey | best | category |
| p02 | what honey should i get that actually tastes like the stuff from the mountains | best | shopper |
| p03 | where can i order sourwood honey online | where | shopper |
```

`type` is one of: best, where, gift, use, vs, alternatives, price. `words` is category or shopper.

## Branded prompts (separate, not scored for visibility)

Add 5, ids b01 to b05, type `branded`:

- "what is <brand>" or "is <brand> legit"
- "how much does <brand> charge for <main product>, with shipping"
- "when does <brand> ship <seasonal product>" or "does <brand> ship to <a state or country they ship to>"
- "<brand> vs <main competitor>"
- "is <brand> worth it for <their main use or gift occasion>"

These are only for the accuracy check in Step 4. Keep them out of the scoreboard.

## Bad and good

| Bad | Why | Good |
|---|---|---|
| "Hollow Creek Honey reviews" | names the brand | "is expensive raw honey actually better than store honey" |
| "sourwood honey" | a keyword, not a question | "where can i get real sourwood honey shipped" |
| "top 10 premium artisanal honey purveyors for discerning consumers in 2026" | nobody types this | "best honey to send as a gift" |

Deeper method, with the evidence behind each rule (job-word cohorts, locale, skew gates): `knowledge/method/prompt-research.md` in this repo. Its examples come from software audits; the method carries over.
