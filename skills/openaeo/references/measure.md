# Measuring business impact

Visibility without orders is a chart, not a channel. Set up these, roughly in order of effort.

## 1. AI referral traffic and orders

Visits that come from AI assistants carry a referrer from their sites. Track these domains: `chatgpt.com`, `chat.openai.com`, `perplexity.ai`, `gemini.google.com`, `copilot.microsoft.com`, `claude.ai`.

- **Shopify:** in Analytics, look at sessions and orders by referrer source and by UTM source. Orders from the platform's ChatGPT channel may carry their own attribution in the order details; check the current Shopify docs for where it shows. Save a report filtered to the AI domains above.
- **GA4:** Admin → Data display → Channel groups → create a new channel group, add a channel "AI assistants" with the condition "Source matches regex" `chatgpt\.com|chat\.openai\.com|openai|perplexity\.ai|gemini\.google\.com|copilot\.microsoft\.com|claude\.ai`, and move it above "Referral". Mark purchase as a key event and compare revenue by channel.
- **Other platforms and analytics tools:** filter the referrer or source by the same domains and tie it to orders.

Ask the user which tools they use, and give the exact steps for those. If you can't check the current menus in their tool, say the menu names may have moved.

ChatGPT tags many of the links it shows with `utm_source=chatgpt.com` (sometimes `utm_source=openai`), and product links from its shopping results can carry extra parameters such as `utm_medium=feed`. Count all of them as AI traffic, and keep feed clicks apart from answer-link clicks if the data allows, because they come from different fixes (feeds vs pages).

Note for the user: many AI visits arrive with no referrer and no tag (copied links, app traffic, a shopper who read the answer and typed the store's name into Google later), so this undercounts.

## 2. Google's AI surfaces

Clicks from Google AI Mode and AI Overviews arrive in analytics as ordinary Google organic traffic, so analytics can't separate them. Since December 2026, Search Console shows them separately: its generative AI performance report gives impressions, clicks and CTR from AI Overviews and AI Mode by page, country, device and date (no queries). Note the last 28 days for the top pages as a baseline, by hand or with the export button. Pulling it automatically through the Search Console API is planned for this skill (see ROADMAP.md).

## 3. "How did you hear about us"

Add "ChatGPT / AI assistant" as an option to the store's post-purchase survey or checkout "how did you hear about us" question, plus a free-text box. If the store has no survey, suggest adding one. Self-reported source catches the orders the referrer misses.

## 4. The softer signals

Branded search impressions in Google Search Console (its branded vs non-branded split), direct traffic, and repeat customers mentioning AI. These tend to rise when AI names a brand more often, but they have other causes too, including seasons and ads. Use them as supporting evidence, never as proof on their own.

## Write it down

Add a "Measurement" section to `aeo/report.md`: what's tracked now, where, and the baseline numbers for the last 30 days (AI sessions, AI orders and revenue, survey answers, Search Console AI clicks), so the rerun can compare. For a seasonal store, compare the same weeks of the season, not consecutive months.
