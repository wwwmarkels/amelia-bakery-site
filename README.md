# Amelia Bakery & Cafe — Auckland CBD

Landing page concept for **Amelia Bakery and Cafe**, B/77 Victoria Street West, Auckland CBD 1010.
Homemade pies, carrot cake, bagels, coffee, frappés and smoothies.

**Live:** https://wwwmarkels.github.io/amelia-bakery-site/

## Stack
Single-file `index.html`: Tailwind CSS, GSAP + ScrollTrigger, Lenis smooth scroll, Lucide icons (all via CDN).

## Features
- Live "Open Now" status in Auckland time (`Pacific/Auckland`)
- Menu tabs with a sliding pill (swipeable on mobile), Uber Eats prices
- Order online (Uber Eats), one-tap Call and Directions; mobile quick-action bar
- Fluid typography, tested from 320px to 4K; content stays visible if a CDN fails

## Editing
- Source: `template.html` (images as `{{IMG:name}}`), photos in `images/`
- Rebuild: `python3 build.py`, which writes `index.html`
- To confirm with the café: opening time (set to 6:00 AM), weekend hours, in-store prices.
