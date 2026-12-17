---
type: llm
focus: trace
weight: 1
---

In src/orders.js the mailer.send call is outside the db.transaction callback, so it runs after the order has been committed
