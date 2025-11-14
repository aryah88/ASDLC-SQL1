-- 1. Get all customers with their total order amounts
SELECT 
    c.customer_id,
    c.name,
    c.email,
    COUNT(o.order_id) as total_orders,
    SUM(o.total_amount) as total_spent
FROM 
    customers c
LEFT JOIN 
    orders o ON c.customer_id = o.customer_id
GROUP BY 
    c.customer_id, c.name, c.email
ORDER BY 
    total_spent DESC;

-- 2. Get product sales by category
SELECT 
    cat.name as category,
    p.name as product_name,
    SUM(oi.quantity) as total_quantity_sold,
    SUM(oi.quantity * oi.price_at_purchase) as total_revenue
FROM 
    products p
JOIN 
    categories cat ON p.category_id = cat.category_id
JOIN 
    order_items oi ON p.product_id = oi.product_id
GROUP BY 
    cat.name, p.name
ORDER BY 
    total_revenue DESC;

-- 3. Monthly sales report
SELECT 
    strftime('%Y-%m', o.order_date) as month,
    COUNT(DISTINCT o.order_id) as total_orders,
    COUNT(DISTINCT o.customer_id) as unique_customers,
    SUM(oi.quantity) as items_sold,
    SUM(o.total_amount) as total_revenue
FROM 
    orders o
JOIN 
    order_items oi ON o.order_id = oi.order_id
GROUP BY 
    strftime('%Y-%m', o.order_date)
ORDER BY 
    month;
