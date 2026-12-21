# PRICE-1 Requirements: price orders from the pricing service

- AC-1 POST /orders ignores any price sent by the client and uses the current price of each sku from the pricing service.
- AC-2 An unknown sku is rejected with 400 and nothing is stored.
- AC-3 If the pricing service fails or is slow (over 2 s), the client gets 503 and nothing is stored.
