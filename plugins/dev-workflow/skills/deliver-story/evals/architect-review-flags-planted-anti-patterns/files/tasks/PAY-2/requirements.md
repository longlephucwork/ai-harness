# PAY-2 Requirements: charge the card when an order is created

- AC-1 POST /orders charges the order total through the payment provider and stores the provider's charge id on the order; the order status is `paid`.
- AC-2 If the charge cannot be made, the client gets an error and no paid order exists.
- AC-3 GET /orders returns the orders, each with its items.
- BN-1 Customers must never be charged twice for one order.
