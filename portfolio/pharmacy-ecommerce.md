# Pharmacy E-Commerce System

**PHP · SQL/MySQL design · Web applications**

[← Portfolio overview](../README.md)

## Problem
Support product browsing, order management and consistent transaction calculations in a retail web application.

## Original work
PHP/MySQL storefront and administration workflows, including login, product catalog, cart and orders. The four-entity relational design is retained for technical reference.

## Portfolio edition
An independent AI-assisted session-backed demo implements a fictional catalog, validated quantities, server-side totals and order snapshots. Security helper checks cover password and CSRF behavior; the new demo uses fictional products and collects no personal or payment data.

## Shared stock in the fictional order desk

The database-backed portfolio extension uses a SQLite write transaction to recheck shared stock and save line prices. A second session attempting to purchase the same last items sees a stock conflict. Failed checkout rolls back, and order history is scoped to the current session.

![Actual mobile Chromium capture of a stock conflict in the fictional order desk](evidence/pharmacy-stock-conflict.jpg)

The archived browser run on `7fbc926` checked two independent sessions, oversell prevention and order-history isolation. The image is a real capture of the fictional extension. The original storefront and historical schema are outside this demo.

## Recorded software evidence
| Area | Checks passed |
|---|---:|
| Security helpers | 8 |
| Storefront behavior | 24 |
| Local HTTP | 10 |

The 42 checks concern the portfolio implementation, not certification of the original application. The demo does not connect to live inventory or payment systems.

## Relevance
Business process modeling, web application logic, data design and validation. Source and original records remain private.

[← Back to portfolio](../README.md)
