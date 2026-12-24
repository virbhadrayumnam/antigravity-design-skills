---
name: ecommerce-design
description: Design or improve online store experiences, including product discovery, product detail pages, cart, checkout and account flows. Use when working on an e-commerce website or shopping journey.
---

# E-commerce Design

Design the shopping experience around product understanding, buyer confidence and a clear path to purchase. Do not optimize conversion by hiding important information, creating false urgency or making cancellation and checkout choices confusing.

## 1. Understand the store

Inspect the product catalogue, categories, variants, inventory rules, pricing, shipping regions, taxes, payment methods, returns policy, customer account model and existing commerce platform. Identify the primary customer groups and shopping contexts.

Use actual product data and business rules. Never invent prices, stock, delivery promises, reviews, ratings, discounts or guarantees.

## 2. Design product discovery

Plan category navigation, search, filters, sorting and collection pages around how customers describe and compare products.

- Use clear category names and useful breadcrumbs.
- Make filters understandable and easy to clear.
- Preserve selected filters and sort state where practical.
- Show meaningful product information in listing cards.
- Provide useful empty states when no products match.
- Avoid filters that cannot be supported by the catalogue data.

## 3. Design product detail pages

Prioritize the information needed to make a confident decision:

- Product name and accurate price.
- Clear images with useful views and zoom where appropriate.
- Variant selection and availability.
- Concise description and specifications.
- Delivery, shipping and return information.
- Authentic reviews or questions where available.
- A visible purchase action and clear feedback.

Explain unavailable variants and stock states. Do not make an unavailable purchase action appear functional.

## 4. Design cart and checkout

Keep the cart easy to inspect and edit. Show product, selected variant, quantity, price and relevant costs. Make removal and quantity changes understandable.

For checkout:

- Ask only for information needed to complete the order.
- Label fields and explain validation errors.
- Show costs and delivery information before final confirmation.
- Make guest checkout available when the business rules permit it.
- Preserve entered information after recoverable errors.
- Clearly distinguish payment submission from order confirmation.
- Never imply an order is placed until the system confirms it.

Do not obscure fees, preselect optional paid extras or use deceptive urgency.

## 5. Account and post-purchase experience

Design order history, order detail, tracking, address management, returns and support entry points according to actual platform capabilities. Provide clear confirmation and next steps after purchase.

## 6. Responsive and accessible behaviour

Ensure product images, variant controls, filters, cart summaries and checkout forms work on small screens. Use keyboard-operable controls, visible focus, labels, clear errors and status announcements. Do not rely on hover for essential information.

## 7. Platform-aware implementation

Inspect the active commerce platform and its extension points before changing templates. For WooCommerce, preserve product types, variations, stock, taxes, shipping, coupons, cart fragments, checkout, account and payment integrations. Do not replace platform business logic with presentation code.

## 8. Validate

Test discovery, filters, variants, add-to-cart, quantity changes, cart persistence, checkout validation and confirmation in a safe test environment. Check desktop and mobile layouts. Do not use live payment actions for testing unless explicitly authorized and safely configured.

## Deliverable

Summarize the shopping journey, key screens, business rules preserved, files changed, flows tested and any unverified payment, shipping or integration behaviour.
