
USE Meesho_db;
Show Tables;
SELECT * FROM orders
LIMIT 10;
SELECT * FROM order_items
LIMIT 5;
-- TOTAL ORDERS
SELECT COUNT(*) as total_orders
FROM orders;
-- Delivered Order
SELECT COUNT(*) as delivered_orders
FROM orders
WHERE order_status = 'delivered';
-- Canceled Orders
SELECT COUNT(*) as canceled_orders
FROM orders
WHERE order_status = 'canceled';
-- Returened orders
SELECT COUNT(*) as unavailable_orders
FROM orders
WHERE order_status='unavailable';

-- success rate kpi
SELECT
(
    SUM(order_status = 'delivered')
    / COUNT(*)
) * 100 AS success_rate
FROM orders;
--- shadow loss 
SELECT 
(
    COUNT(
        CASE 
            WHEN order_status IN ('canceled','unavailable')
            THEN 1
        END
    ) * 100.0
) / COUNT(*) AS shadow_loss_rate
FROM orders;

-- status count
SELECT 
order_status,
COUNT(*) as total FROM orders
GROUP BY order_status;

