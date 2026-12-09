# Shopping surfaces

AI engines show products in two ways: in the answer text, and in product cards (carousels or grids with a product, a merchant and a price). The cards mostly come from product feeds and listings, not from the pages the answer cites, so a brand can be recommended in the text and missing from the cards, or the reverse. Shopping features change often: check each engine's current merchant documentation before telling the user how to get in, and date what you write.

## 1. What the engines showed

From the `## Product cards` sections saved in Step 2 and the `product_card_brands` in `results.json`:

- For each engine: how many answers showed cards, how many of those included the brand's products, and which brands and merchants appeared most.
- For the brand's own cards: which product, which merchant (the brand's own store, Amazon, a reseller), and what price. A card that shows the brand's product sold by someone else at a different price is a finding.
- Prices in cards that don't match the store, and products shown as unavailable.

## 2. Product feeds

Ask the user (or check with them in the admin) and record:

- **Google Merchant Center:** is the store connected, are free listings on, how many products are approved, and are any disapproved or limited (missing GTIN, price mismatch, shipping not set)? Google's Shopping results and AI Mode product cards draw on this.
- **The store platform's AI and marketplace channels.** For example, Shopify can make merchants' products discoverable in ChatGPT through its catalog and storefront settings. Check what the platform offers today, whether it's turned on, and whether the product data it sends is complete.
- **Marketplaces:** Amazon, Walmart Marketplace or Etsy listings for the brand, who runs them (the brand or a reseller), and whether their titles, prices and photos match the store.
- **Engine merchant programs:** whether each engine runs a program for merchants to submit product feeds, and whether the brand is in it. Note these can be in limited rollout or regional.

## 3. Reviews and ratings next to the winners

For the brand and the 2 or 3 brands that win most often: review count and average rating on the store, in Google Shopping (seller and product ratings), on Amazon or Etsy if listed, and on any review site the answers cite. Engines lean on review volume when they pick products. A brand with 40 reviews against a competitor with 4,000 needs a review plan before it needs more pages.

## 4. Ads in the answers

Some engines now show sponsored products or ads inside answers. Record what was marked as sponsored (from the `## Sponsored` sections), and keep it out of the organic numbers. If the user runs or is considering ads on these engines, note which competitors appear as sponsored and for which prompts, so the organic and paid plans can be compared.

## Output

Save `aeo/shopping.md` with: a table per engine (answers with cards, brand in cards, top merchants in cards), the brand's card appearances with merchant and price, the feed checklist with what's missing, and the reviews comparison.
