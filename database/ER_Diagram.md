# Entity Relationship Diagram

## Database Schema: E-Commerce Sample

```
┌─────────────────┐
│   CUSTOMERS     │
├─────────────────┤
│ customer_id (PK)│
│ first_name      │
│ last_name       │
│ email (UNIQUE)  │
│ phone           │
│ address         │
│ city            │
│ state           │
│ zip_code        │
│ country         │
│ created_at      │
│ updated_at      │
└────────┬────────┘
         │
         │ 1:N
         │
┌────────▼────────┐
│     ORDERS      │
├─────────────────┤
│ order_id (PK)   │
│ customer_id (FK)│──┐
│ order_date      │  │
│ status          │  │
│ total_amount    │  │
│ shipping_addr   │  │
│ notes           │  │
│ created_at      │  │
│ updated_at      │  │
└────────┬────────┘  │
         │           │
         │ 1:N       │
         │           │
┌────────▼────────┐  │
│   ORDER_ITEMS  │  │
├─────────────────┤  │
│order_item_id(PK)│  │
│ order_id (FK)   │──┘
│ product_id (FK) │──┐
│ quantity        │  │
│ unit_price      │  │
│ subtotal (VIRT) │  │
│ created_at      │  │
└─────────────────┘  │
                     │
                     │ N:1
                     │
         ┌───────────┘
         │
┌────────▼────────┐
│    PRODUCTS     │
├─────────────────┤
│ product_id (PK) │
│ product_name    │
│ description     │
│ category        │
│ unit_price      │
│ stock_quantity  │
│ supplier        │
│ created_at      │
│ updated_at      │
└─────────────────┘
```

## Relationships

1. **CUSTOMERS → ORDERS**: One-to-Many
   - One customer can have many orders
   - Foreign key: `orders.customer_id` references `customers.customer_id`

2. **ORDERS → ORDER_ITEMS**: One-to-Many
   - One order can have many order items
   - Foreign key: `order_items.order_id` references `orders.order_id`
   - Cascade delete: Deleting an order deletes all its items

3. **PRODUCTS → ORDER_ITEMS**: One-to-Many
   - One product can appear in many order items
   - Foreign key: `order_items.product_id` references `products.product_id`

## Indexes

- `idx_orders_customer_id`: Optimizes customer order lookups
- `idx_orders_order_date`: Optimizes date-based queries
- `idx_orders_status`: Optimizes status filtering
- `idx_order_items_order_id`: Optimizes order item retrieval
- `idx_order_items_product_id`: Optimizes product order history
- `idx_products_category`: Optimizes category filtering
- `idx_customers_email`: Optimizes email lookups (unique constraint also indexes)

## Triggers

- `trg_customers_updated`: Updates `updated_at` timestamp on customer updates
- `trg_products_updated`: Updates `updated_at` timestamp on product updates
- `trg_orders_updated`: Updates `updated_at` timestamp on order updates

