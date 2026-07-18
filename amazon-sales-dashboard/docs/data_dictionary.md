# Data Dictionary — Amazon Sale Report

| Column | Type | Description |
|---|---|---|
| Order ID | string | Unique order identifier |
| Date | date | Order date (parsed from MM-DD-YY) |
| Status | string | Order status (Shipped, Cancelled, Pending, etc.) |
| Fulfilment | string | Amazon or Merchant fulfilled |
| Sales Channel | string | Sales channel (e.g. Amazon.in) |
| ship-service-level | string | Shipping service level (Standard / Expedited) |
| Category | string | Product category (T-shirt, Shirt, Blazzer, Trousers, etc.) |
| Size | string | Product size |
| Courier Status | string | Courier delivery status |
| Qty | int | Quantity ordered |
| currency | string | Currency code (INR) |
| Amount | float | Order amount |
| ship-city / ship-state / ship-postal-code / ship-country | string | Shipping destination details |
| B2B | boolean | Whether the order is a business-to-business transaction |

**Source:** https://github.com/shivamverma26/Amazon_Sales_Analysis
**Raw rows:** 128,976 | **Cleaned rows:** ~120,201 unique orders (after removing duplicates/nulls)
**Period covered:** March–June 2022
