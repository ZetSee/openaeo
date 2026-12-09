# OpenAEO for e-commerce

An AEO audit for online stores and consumer product brands: how to get a brand's products recommended when shoppers ask ChatGPT, Google AI Mode, Gemini, Perplexity, Copilot and Claude what to buy and where to buy it.

This is ZetSee's fork of [wespreadjam/openaeo](https://github.com/wespreadjam/openaeo) (MIT), the original free AEO skill by Jam. The original is built for software and B2B brands. This fork:

- rewrites the skill for e-commerce: shopper questions (where to buy, gifts, season, price with shipping), retailers like Amazon tracked next to competing brands, product cards scored separately, product page and feed checks, review comparisons and store-focused fixes;
- collects answers in the user's own browser when browser tools are available, instead of a paste pack;
- removes the developer-tool step and the Jam promotion and hand-off;
- keeps the original knowledge base for reference, with a note that it comes from software audits.

To pick up later improvements from the original, compare with the upstream repo by hand; the skill files have diverged too far for a clean merge.

## The skill

| Step | What happens |
|---|---|
| Inputs | Brand, products, prices, shipping, season, competing brands and the retailers shoppers buy from instead. |
| Prompts | 20 to 25 questions shoppers ask AI, in their words and in the category's words: best, where to buy, gift, use, vs, alternatives, price. Branded questions stay out of the score. |
| Answers | Asks each engine in a clean temporary chat in the browser and saves the answer, its sources and its product cards. Claude runs from a clean folder. Three samples for the questions closest to buying. |
| Score | Separates mentions, citations, recommendations and product cards. Position, share of voice against each brand and retailer, untracked competitors, and questions nobody wins. |
| Accuracy | Checks what AI says about prices, shipping, seasons, origin and products against the live store and traces each wrong claim to its source. |
| Why others win | The pages AI cites, what ranks on Google, the gift guides, lists, Reddit threads and videos that name others and not the brand, and profiles and reviews across the web. |
| Store | AI crawler access, product page schema (price, availability, shipping, returns, ratings), text without JavaScript, seasonal and sold-out pages, sitemaps. |
| Shopping | Product cards per engine, Merchant Center and platform feeds, marketplace listings, reviews next to the winners. |
| Fixes | A ranked fix list where every fix points to its evidence, then drafts: shopper-question pages, gift and season guides, product page edits and schema, correction and outreach emails, review requests. |
| Measure | AI referral sessions, orders and revenue, a "how did you hear about us" option, and the Search Console AI report as a baseline. |
| Rerun | Same questions, same way, same point in the season, to see what moved. |

After the audit, open `aeo/report.md` for the ranked fixes and `aeo/fixes/` for the drafts. Client audits hold client data: keep the `aeo/` folder out of public repositories.

### Install (Claude Code)

```
/plugin marketplace add ZetSee/openaeo
/plugin install openaeo@zetsee
```

Then ask: "run an OpenAEO audit for example.com". Or type `/openaeo:openaeo`.

Other agents: clone this repo, point your agent at `skills/openaeo/SKILL.md` and ask it to follow it. The helper scripts need Python 3 and nothing else. Their tests: `python3 -I skills/openaeo/scripts/tests/test_scripts.py`.

## The knowledge base

[`knowledge/`](knowledge/) is the method, playbooks and case studies from the original repo, written from audits of mostly software and app brands. The method carries over; treat the examples and numbers as reference, not as e-commerce benchmarks.

## Planned

See [ROADMAP.md](ROADMAP.md). Next up: pulling Google's AI Overviews and AI Mode performance from the Search Console API into the measurement and rerun steps.

## License

MIT. Original work by the openaeo contributors at Jam; e-commerce changes by ZetSee.
