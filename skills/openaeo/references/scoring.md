# Scoring

## Four different things

| Term | Meaning | Why it's separate |
|---|---|---|
| Mention | the answer text names the brand | can be "also exists" or "avoid" |
| Recommendation | the answer presents the brand as a good place or product to buy for this shopper | this is what wins the order |
| Citation | the answer links to the brand's own site as a source | AI can cite your growing guide and still send shoppers to Amazon |
| Product card | the brand's product appears in the engine's shopping carousel or grid | comes from product feeds and listings, not only from pages, so it needs different fixes |

Fill each answer's `recommended` list yourself after the script runs: the brands and stores the answer presents as a good choice for this shopper, in the order it gives them. The script can find a name; it can't tell a recommendation from a warning. The brand's label (recommended, mentioned, not named) and every recommendation number come from those lists. Product cards are counted by the script from the `## Product cards` section; don't add card-only brands to `recommended` unless the answer text also recommends them.

- A retailer counts as recommended when the answer tells the shopper to buy there ("get it on Amazon", "any grocery store carries them"). Write the retailer's name as in `brand.json` ("Amazon").
- In "alternatives to X" prompts, X itself isn't recommended, even though it's named first.
- A brand named only in a caveat, a "but avoid", or a list of what exists without a verdict is mentioned, not recommended.
- If the answer says "it depends" and gives picks per situation, every pick counts, in the order given.
- A product variety or type ("sourwood honey", "Vidalia onions") isn't a brand. Only count businesses you could buy from.

## Position

The brand's position is its place in the `recommended` list: "2nd of 5". Being named 7th is barely being named; report position, not just presence.

## The numbers to report

Use discovery prompts only (not branded).

- **Recommended rate:** answers recommending the brand ÷ all answers.
- **Mention rate:** answers naming the brand ÷ all answers.
- **Citation rate:** answers citing the brand's own domain ÷ all answers.
- **First place:** answers where the brand is the first recommended.
- **Product cards:** answers with product cards, and how many of those show the brand (`brand_in_product_cards` in the summary).
- **Share of voice:** the brand's recommendations ÷ all recommendations in the filled lists. The script shows it for every brand and retailer.

Split each by engine, by prompt `type`, and by `words` (category vs shopper).

## The words gap

Compare the recommended rate on `category` prompts with `shopper` prompts. In published audits this gap is often the biggest finding (see `references/benchmarks.md`): brands that win when people use the category's name often vanish when a shopper describes what they want in their own words. Report both numbers side by side.

## Why you lost each question

For every discovery prompt where the brand wasn't recommended, give it exactly one label. Each label has a different fix, so this is what turns the score into a plan.

| Label | What the answer shows | Usual fix |
|---|---|---|
| Open ground | recommends no brand or store at all | publish the clearest answer to that exact question; nobody owns it yet |
| Sent to a retailer | sends the shopper to Amazon, a grocery store or a marketplace, not to any brand | make the case for buying direct on the brand's pages and in third-party sources (freshness, origin, price with shipping), and check the brand's own listings on those retailers |
| Not in the running | recommends other brands, doesn't name or cite this one | get onto the pages it cites (gift guides, lists, Reddit, YouTube), or build the page type it cites |
| Cited, not picked | cites the brand's site, recommends others | fix the cited page: who it's for, price with shipping, when it ships, reviews, a comparison |
| Named, not picked | names the brand but recommends others | find the reason it gives (price, shipping, "sold out", "only in season") and answer it on the site and in third-party sources |
| Wrong facts | describes the brand or its products incorrectly | fix the source page it cites (Step 4) |

Put the count of each label in the report. The biggest label is usually the first thing to fix.

## Also flag

- **Untracked competitors:** brands or stores recommended in 2+ answers that aren't in `brand.json`.
- **Up for grabs:** answers that recommend no brand or store at all. Those questions aren't won by anyone yet.
- **Cards without text, text without cards:** a brand in product cards but never recommended in the text has a good feed and weak pages; the reverse has good pages and a missing or broken feed.
- **Searched vs from memory:** an answer with cited links probably searched the web; one with none probably answered from what the model already knew. They need different fixes. Pages and third-party lists change searched answers quickly. Answers from memory move slowly, through how widely and consistently the brand is described across the web.
- **Cited but not recommended:** answers that cite the brand's site but recommend others. Open the cited page: it's being used as a source, so it's missing the thing that would make the AI pick the brand.

## Honesty

- With one run per prompt, say "one sample per prompt" next to every number.
- Don't compare two runs collected differently (different engines, signed in vs out, different country, different season).
- A brand that appears in 3 of 40 answers isn't "losing"; it may be early. Say what the answers show, not a verdict.

Deeper method (brand detection traps, position weighting, when a rank is worth showing): `knowledge/method/scoring.md` in this repo.
