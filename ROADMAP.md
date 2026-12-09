# Roadmap

## Planned: Search Console API module (optional step)

**Why.** On 9 December 2026 Google added generative AI performance data and platform properties to the Search Console API ([announcement](https://developers.google.com/search/blog/2026/12/search-console-api-ai-platforms)). Until then, clicks from AI Overviews and AI Mode were invisible in analytics. The skill now tells users to read the Search Console AI report by hand; this module would pull it automatically for the baseline and the rerun.

**What the API gives (as announced).**

- Search Analytics API, new optional `scope` parameter set to `generativeAi`: clicks, impressions and CTR from AI Overviews and AI Mode in Search, and generative AI features in Discover. No average position.
- Search types: web (text), web multimodal, Discover.
- Dimensions: page, country, device, date. No query dimension, so it can't say which shopper questions a page wins.
- History from 18 May 2026.
- Platform properties (YouTube, Instagram, TikTok, X accounts verified in Search Console) are queryable through the Sites and Search Analytics APIs with `sc-creator-profile:` site URLs. They can't be added through the API.
- Also useful from the 16 November 2026 update: `brandedClassification` (branded vs non-branded split) and `filterLists` (several countries or devices in one request).

**Where it plugs in.**

- Step 10 (measure): a baseline table of AI clicks and impressions by page for the last 28 and 90 days, plus branded vs non-branded totals.
- Step 11 (rerun): the same pull after fixes ship, compared page by page, for the same weeks of the season.
- Step 6 and Step 8: pages with AI impressions but few clicks are candidates for the "cited, not picked" fixes; product and guide pages with no AI impressions at all are candidates for crawl and content checks.
- Platform properties: if the brand's social or video accounts are verified in Search Console, how their posts perform in Google Search and AI features.

**Requirements.**

- A Google Cloud project with the Search Console API enabled.
- A service account (or OAuth for the user's own Google account) added as a user on the client's Search Console property, with at least restricted (read) access.
- Kept optional: the audit must still run with no API keys.

**Build notes.**

- A standard-library Python script, `scripts/gsc_ai.py`, in the style of the other two: reads credentials from a path the user gives, never from the repo; writes `aeo/gsc-ai.json`; tests with a recorded fixture response, no live calls.
- A reference file, `references/search-console.md`, with setup steps and how to read the numbers (no queries, Google only, data delays of a few days).
- Never commit credentials. Add `*.json` key file patterns to `.gitignore` before building.
