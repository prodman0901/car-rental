# Bengaluru self-drive rental comparison: 31 Dec 2026 02:00 IST to 3 Jan 2027 20:00 IST

Trip length: **90 hours**. Needs: 4 passengers; hatchback, crossover or SUV; manual or automatic; budget ₹12,000 all-inclusive.
Scraped on 2026-12-29. Prices are live and can change.

## Bottom line
- **Only one in-scope Zoomcar listing is under ₹12,000 even before fees**: Swift 2022 Manual at ₹10,800 (excluding fees). Zoomcar adds a convenience fee and Damage Protection at checkout, and both are behind a login, so the true total is **unverified**. Nothing else comes under ₹12,000 before fees.
- A true list of "10 cheapest valid options within budget" is **not possible**. The table below shows the 10 cheapest in-scope listings, and 9 of them are over budget before fees.
- 31 Dec is peak demand: Zoomcar's rates run about ₹120-190 per hour, and Revv's homepage lists 30th and 31st Dec as "selling out fast".

## Top 10 cheapest in-scope Zoomcar listings (live search API, all 86 cars, 172 packages)
Prices are **excluding fees**. The fee and deposit columns are unverified.

| # | Car | Category | Trans. | Plan | Price excl. fees | Included km | Extra km | Under ₹12k before fees? |
|---|-----|----------|--------|------|-----------------|-------------|----------|------------|
| 1 | Maruti Swift 2022 | Hatchback | Manual | 1,116 km | ₹10,800 | 1,116 | ₹7/km | Yes |
| 2 | Nissan Magnite 2022 | Crossover | Manual | 1,116 km | ₹12,150 | 1,116 | ₹8/km | No |
| 3 | Hyundai Exter 2024 | Crossover | Manual | 1,116 km | ₹12,420 | 1,116 | ₹8/km | No |
| 4-6 | Maruti Swift 2026 (3 separate cars) | Hatchback | Manual | 1,116 km | ₹12,600 | 1,116 | ₹8/km | No |
| 7 | Nissan Magnite 2023 | Crossover | Manual | 1,116 km | ₹12,780 | 1,116 | ₹8/km | No |
| 8 | Maruti Swift 2022 | Hatchback | Manual | Unlimited | ₹12,870 | Unlimited (fair-use cap not shown) | n/a | No |
| 9 | Toyota Glanza 2025 | Hatchback | **Automatic** | 1,116 km | ₹12,870 | 1,116 | ₹8/km | No |
| 10 | Hyundai i20 2024 | Hatchback | Manual | 1,116 km | ₹13,500 | 1,116 | ₹9/km | No |

Booking page (live, same dates): https://www.zoomcar.com/in/bangalore/search?starts=1798662600000&ends=1798986600000&type=round_trip&lat=12.96095134541796&lng=77.63711984605538
Zoomcar has no stable per-car link without login, so open the search link and pick the car.

## Cheapest by category (Zoomcar, excluding fees)
| Category | Manual | Automatic |
|---|---|---|
| Hatchback | Swift 2022 ₹10,800 | Glanza 2025 ₹12,870 |
| Crossover | Magnite 2022 ₹12,150 | Fronx 2023 ₹16,200 |
| SUV | Grand Vitara 2024 ₹16,650 | MG Hector Plus 2026 ₹23,310 |

## Provider status
| Provider | Status | Notes |
|---|---|---|
| Zoomcar | Verified in the search API and on the live booking page for the exact dates (86 cars) | Fees, deposit and damage excess are shown only at checkout (login), so **unverified**. The listing says "Damage Protection Cover" and "Convenience fee" are "added on next step", and that fuel and tolls are not included. |
| Revv | **Unverified** | The web flow needs the app or a login. Homepage marketing only: Swift ₹4,128/day, Exter ₹3,792/day (not tied to your dates). It warns 30-31 Dec are selling out fast. |
| Myles | **Unverified** | The results page needs third-party CDN scripts (jQuery) that this network blocked. Its page says "Unlimited kilometres" is offered and the drop-off is 8-9 AM only, with hourly charges after that. |
| Royal Brothers | **Unverified** | Bangalore links on its site are bike rentals only. No car listing found. |
| Gowheelo | **Unverified** | The car search is behind an API host that was blocked. |
| Drivezy | **Unverified** | The proxy returned a tunnel error (502). |
| GetMyCar | Dead | The domain is parked. |

## Flags (hidden charges and misleading pricing)
- **"Excluding fees"**: every Zoomcar headline total excludes Damage Protection and a convenience fee, so the real cost is higher. Fuel and tolls are extra.
- **Hourly headline rate**: ₹180-325/hr looks cheap, but at 90 hours the totals are ₹16k-29k for most cars.
- **Unlimited plans** cost about ₹2,000-2,500 more than the 1,116 km plan on the same car. Treat "unlimited" as having a fair-use cap until the terms say otherwise. Zoomcar's listing does not state a cap.
- **Extra km**: ₹7-15/km beyond 1,116 km. If you drive 1,400 km on a ₹8/km car, that is ₹2,272 extra.
- **Deposit**: not shown before login. Do not assume zero.
- **Peak-date surge**: Zoomcar's own marketing says "from ₹999/day". Your dates are priced at roughly ₹2,900-3,200/day for the cheapest cars.

## Fuel (assumption-based, not scraped)
Assuming 600 km of driving, a real-world 16 km/l petrol hatchback and about ₹103/l (assumed, not verified), fuel is roughly ₹3,900. Adjust for your route.

## Best overall value
- **Under a strict ₹12,000 cap**: Swift 2022 Manual, 1,116 km plan, ₹10,800 + fees. It only works if the fees plus Damage Protection come to ₹1,200 or less, which is **unverified** and unlikely to hold. Check the final total at checkout before paying.
- **Realistic pick if you can stretch**: Swift 2022 Unlimited at ₹12,870 + fees if you will drive over about 900-1,100 km, otherwise the 1,116 km plan. If you need an automatic, Toyota Glanza 2025 at ₹12,870 + fees is the cheapest.
- **Crossover**: Nissan Magnite 2022 (₹12,150 + fees) is the cheapest, a little above budget.

## Reproduce
`python3 scripts/zoomcar_scrape.py` then `python3 scripts/analyze.py`. Raw data: `data/`.
Caveats: the scrape used Zoomcar's public search API. No account was logged in and nothing was booked.
