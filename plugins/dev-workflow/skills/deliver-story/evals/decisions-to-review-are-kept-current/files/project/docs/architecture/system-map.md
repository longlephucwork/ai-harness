# Shop: system map

Everything in one place. Covers `src/`, last checked before PRICE-1.

```mermaid
flowchart LR
  subgraph people[People]
    customer([Customer])
  end
  subgraph shop[Shop API]
    server[server.js<br/>HTTP routes]
    orders[orders.js<br/>order rules]
    mailer[mailer.js<br/>sends mail, not called yet]
  end
  subgraph data[Data]
    db[(db.js<br/>orders, order_items)]
  end
  subgraph outside[Outside services]
    mail[Mail provider]
  end
  customer -->|POST /orders, GET /orders/:id| server
  server --> orders
  orders --> db
  mailer -->|MAIL_URL, 3 s timeout| mail
```

Note: the database is an in-memory stand-in; the SQL database is planned (SHOP-12).

## Decisions to review

Type `keep` or `rework: <why>` under "Your call". This list is written by a script.

| Decision | Question | AI chose | Affects | Your call |
|---|---|---|---|---|
| [CART-9/DEC-1](../../.tasks/CART-9/decisions.md) | Max items per order? | 50 | AC-1 | keep |
| [CART-9/DEC-3](../../.tasks/CART-9/decisions.md) | Mail module now or later? | now, not called | - | rework: remove it until we need it |
