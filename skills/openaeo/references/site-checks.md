# Site checks

`scripts/site_check.py <domain>` does the checks marked (script). Read its output, then do the manual ones.

## Can AI reach the store?

- **robots.txt (script).** Checks whether these crawlers are blocked from `/`, `/products/`, `/collections/`, `/blogs/`, `/pages/` and the product page checked: OAI-SearchBot and ChatGPT-User (ChatGPT search and browsing), GPTBot (OpenAI training), PerplexityBot and Perplexity-User, ClaudeBot, Claude-User and Claude-SearchBot, Googlebot (Google search, Shopping, AI Overviews and AI Mode), Google-Extended, Bingbot (Copilot answers come from Bing's index), DuckAssistBot, MistralAI-User, Meta-ExternalAgent, Amazonbot, Applebot-Extended. If the sitemap or homepage links a `blog.`, `shop.` or `store.` subdomain, it checks that host's robots.txt too. Blocking a training bot (GPTBot, ClaudeBot, Meta-ExternalAgent, Amazonbot, Applebot-Extended) is a choice; blocking a search or user bot means that engine can't read those pages when it answers. Google-Extended is not only training: it also controls whether Gemini apps and Vertex AI grounding may use the site, so blocking it can remove the store from Gemini's citations. Store platforms ship a default robots.txt (Shopify's blocks cart, checkout, search and filtered collection URLs, which is fine); look for anything added on top of it.
- **CDN, firewall or bot protection (script).** The script fetches the homepage as a normal browser and as several AI crawlers and compares the status codes. A 403, 429 or challenge page for the crawlers only means the CDN or a bot-protection app is blocking AI even when robots.txt allows it. Fix it in the CDN or app's bot settings, not robots.txt. Caveat: the script fakes each crawler's user agent from your own IP. Cloudflare and other CDNs verify real bots by IP, so the result can be wrong both ways. Confirm in the CDN's bot or firewall logs before changing anything.
- **JavaScript (script).** The script measures how much readable text is in the raw HTML. Most AI crawlers don't run JavaScript. If product or collection pages have almost no text in the raw HTML (common with page builders and some headless stores), those engines see an empty page.
- **Platform (script).** Reports the store platform when it can tell (Shopify, WooCommerce, BigCommerce, Squarespace, Wix), so fixes can name the right setting or app.

## Can AI understand the products?

- **Product page (script).** On one product page (the first in the sitemap, or `--product <path>`): Product schema present; brand; offer price and currency; availability; shipping details; return policy; aggregate rating; identifiers (SKU, GTIN, MPN); the price written as text in the raw HTML; enough text on the page. Run it on each top product. Many store themes output a Product schema without shipping, returns or ratings; review apps often add ratings only if turned on.
- **Seasonal and sold-out products (script flags it).** A product marked OutOfStock, SoldOut or Discontinued may be described as unavailable or left out. For seasonal products, keep the page live with the next ship date and pre-order or waitlist, rather than deleting it or hiding it out of season.
- **Homepage schema (script).** Lists the JSON-LD types on the homepage. Organization (with logo, contact and social profile links) and WebSite are the useful ones; FAQPage only where the page really is questions and answers.
- **Canonical (script).** Whether the homepage declares a canonical URL. Product variants and collection paths (`/collections/x/products/y`) should point to one canonical product URL.
- **llms.txt (script).** Whether `/llms.txt` exists. It's cheap; don't expect it to move answers by itself.
- **Sitemap (script).** URL count, how many have a last-modified date, and the newest date. Missing or fake dates (every page "updated today") make freshness useless.

## Crawl of key pages (script, with --crawl N)

The script takes up to N pages from the sitemap (products, collections, guides, blog posts, recipes, FAQ, shipping and about pages first, one per section in turn; then other pages; legal, account and cart pages last) and checks each one for: a status other than 200, a `noindex` tag or header, a missing canonical, a canonical pointing to a different page (relative canonicals are resolved first), and almost no text in the raw HTML. For stores with thousands of products, it's a sample.

## Manual checks

- **Shipping, returns and FAQ pages.** Shipping costs, zones, ship dates and cutoffs, and the return or guarantee policy, written as text on pages that aren't blocked or noindexed. Engines answer "do they ship to X" and "how much is shipping" from these.
- **Dead pages AI still cites.** From `results.json`, take every cited URL on the brand's own domain and check its status (`curl -sI <url>`). Redirect every 404 to the closest live page; old seasonal and discontinued product URLs are the usual cause.
- **Server logs.** If the platform gives access logs or a bot report, count AI crawler visits by page. Pages crawlers never fetch can't be cited. Shopify doesn't expose raw logs; a CDN in front of the store, if there is one, may.
- **Bing.** Copilot answers from Bing's index. Check the store is verified in Bing Webmaster Tools with the sitemap submitted, and consider IndexNow so new pages get picked up quickly.
- **Google.** AI Overviews and AI Mode start from Google's index. In Search Console, check that the pages that matter are indexed, and look at the generative AI performance report (added to Search Console in December 2026) for which pages get impressions and clicks from AI Overviews and AI Mode. Note the numbers for the last 28 days as a baseline. Pulling this through the Search Console API is planned for this skill (see ROADMAP.md); for now, read it in the Search Console interface or export it.
- **Last updated dates.** Spot-check 3 key pages: does the "last updated" date match the content? A page claiming to be fresh with last year's prices loses trust.
