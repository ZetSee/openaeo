# Writing the fixes

Draft into `aeo/fixes/`, one file per fix, named after the action (`01-gift-box-page.md`). Each file starts with: the action, the evidence row it comes from, the prompts it should move, and where it goes (URL, product handle or theme file).

## Page types

**A page for one exact shopper question.** Title is the question in the shopper's words ("Where to order real sourwood honey online"). The first two sentences answer it directly, naming the brand only if it's a genuine answer. Then the detail: what to look for, prices and sizes, shipping and ship dates, where it comes from, a short honest comparison with the usual alternatives (grocery store, Amazon). AI traffic lands on pages like this, deep in the site, not on the homepage.

**Buying and season guides.** "When is <product> in season", "how to choose <product>", "how to store <product>", "how much <product> to order for <occasion>". These answer the questions engines get most often, and they're where a seasonal brand can explain when it ships and why.

**Gift pages.** One per real occasion from the prompt set (holidays, hosts, corporate gifts). Price, what's in the box, delivery dates and deadlines as text, a photo with alt text, and the gift message options.

**"<Product or variety> vs <product or variety>" and "<Brand> vs <Brand>".** A table on the same criteria for both, with real numbers (price per pound with shipping, sizes, season, origin). A section on where the other option is better and who should pick it. Pages that only praise the brand get ignored, or cited for the competitor.

**Origin and story page.** Who grows or makes it, where, since when, how, and any certifications or protected names, as facts with dates and places. Engines quote these when they describe the brand.

**Original data.** List what the brand knows that nobody else publishes: harvest dates by year, how long the product keeps, a taste test, a survey of its customers, shipping times by region. Suggest the one that's cheapest to produce and most likely to get cited. Never make up the data; write the method and leave the numbers for the user.

## Product page edits

- **Price, size, shipping cost and ship date as text** on every product page, not only in images, variant pickers or scripts.
- **Product schema** with name, brand, image, description, offers (price, currency, availability, shipping details, return policy), identifiers (SKU, GTIN if they have one) and aggregate rating if the product has reviews. Draft the JSON-LD, or the theme setting or app that adds it on their platform.
- **Seasonal products:** keep the page live all year with the next ship date, a waitlist or pre-order, and the season explained. Don't delete, redirect or noindex it out of season, and don't leave it as plain "sold out".
- **A short FAQ** on the product page with the questions from the branded prompts that engines got wrong.
- **Reviews** visible as text on the page, with a count.

## Edits to existing pages

- **Pages AI cites without recommending the brand:** add what's missing for a recommendation: who it's for, a clear answer to the question, price with shipping, ship dates, reviews, a comparison.
- **Pages with outdated prices, products, sizes, shipping areas or seasons:** fix them, and change the "last updated" date only if the content really changed.
- **Dead pages AI still cites:** redirect each to the closest live page.

## Emails and posts (drafts only; never send)

- **Correction request** to a site with a wrong fact: what's wrong, the correct fact, a link to the page that proves it, one line on why it matters to their readers. Under 100 words.
- **Gift guide or list inclusion request** to the author of a "best X" list or gift guide that names competitors: why the brand fits their criteria, one fact that makes it different, a link, and an offer of samples if the user agrees. Under 100 words. Expect most to be ignored, to ask for payment or to require an affiliate link; say so to the user.
- **Reddit or forum reply** in a thread that AI cites: only where the brand genuinely answers the question, written as a useful answer, with the affiliation stated plainly ("I work at X"). Never pretend not to be affiliated, never use fake accounts.
- **Review requests** to past customers, asking for an honest review on the platform AI cites most. Never offer anything in exchange for a positive review, never write reviews, and follow each platform's rules on asking.
- **Profile updates:** the exact text to paste into Google Business Profile, Amazon, Etsy, Facebook, Instagram and directories so the one-line description, products and season match everywhere.

## Review checklist (run on every draft)

- Every fact is true and checked against the brand's live store or the user.
- No invented numbers, customers, reviews, quotes or results.
- The first two sentences answer the question.
- Competitors and retailers are described fairly and accurately, with a source for any claim about them.
- Prices, sizes, shipping and dates are text, not images.
- Health or nutrition claims are only ones the brand can back up and is allowed to make; when in doubt, leave them out and flag them for the user.
- It's about one question or one comparison, not everything.

## Shipping

If the store's theme or code is in the working directory and the user says yes, add or edit the pages on a new branch and show the diff. Don't merge, publish, post or send anything. For each shipped fix, note the date in `aeo/fixes/shipped.md` so the rerun can compare before and after.
