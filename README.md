# Internet & Mobile Plan Cost Calculator

Compare two to ten real internet or mobile quotes over one to 120 months. [Open the calculator](https://coolcode.ca/plancost/).

<!-- coolcode:guide -->
Replace the sample internet or mobile prices, including any example fees and credits. Try 12, 24 or 36 months to see when bills change and which offer costs less overall. The flat monthly target rounds the lowest total divided by the term down to a whole cent. Keep taxes consistent and adjust any final buyout when changing the term. Expand each offer for installation, device payments, end-of-term buyouts, credits and taxes. Compare up to ten offers and see the cheapest alternative against your baseline. Monthly costs export as CSV. JSON export/import preserves the entered offer terms. Saving is optional and stays in your browser.
<!-- /coolcode:guide -->

The illustrative internet switch costs $70 in month one ($55 service plus $65 setup less a $50 credit), then $55 through month 12 and $85 from month 13. Against $75 a month, the switch saves $225 after 12 months and $105 after 24. The current plan pulls ahead in month 35 if prices stay unchanged. Select 36 months to see the reversal. Neither example uses tax. The bill summary splits whenever either monthly charge changes or the cumulative lead changes, including ties. Only costs entered in the calculator count.

Select **Clear example prices and fees** before entering your own quotes to start with two zero-cost plans while keeping the comparison term. The button goes away when you start editing an offer. In the savings chart, tap a bar or use the month slider with the arrow keys to inspect both bills and the cumulative lead at that point. Bars above the zero line mean the alternative has cost less so far. Bars below mean the baseline has cost less. The selected term stays fixed, including the timing of any final buyout. Changing the term recalculates the comparison and returns the slider to the last bill.

## Expand or customize

Edit `web/examples.json` to add a named, illustrative scenario and a stable slug. The offline builder publishes a self-canonical page with the completed example, a calculated initial result and the full editable form. Enter any offers on any page.

Run `node --test tests/*.test.mjs`, `python3 -m unittest discover -s tests`, then `python3 scripts/build.py`. With Playwright Chromium installed run `python3 tests/browser_smoke.py`. Push to main for GitHub Pages. No API, scheduled collector or financial input leaves this browser. An optional anonymous CoolCode counter receives the app ID.
