-- 1. Vendas por organização comercial e moeda
SELECT VKORG, WAERK, COUNT(*) AS item_count, SUM(NETWR) AS sales_value
FROM sap_demo.analytics.fact_sales_order_item
GROUP BY VKORG, WAERK
ORDER BY sales_value DESC;

-- 2. Top clientes por valor de itens vendidos
SELECT f.KUNNR, c.NAME1, f.WAERK, SUM(f.NETWR) AS sales_value
FROM sap_demo.analytics.fact_sales_order_item f
LEFT JOIN sap_demo.analytics.dim_customer c ON f.KUNNR = c.KUNNR
GROUP BY f.KUNNR, c.NAME1, f.WAERK
ORDER BY sales_value DESC;

-- 3. Materiais mais vendidos
SELECT f.MATNR, m.MAKTX, SUM(f.KWMENG) AS quantity_sold,
       SUM(f.NETWR) AS sales_value, f.WAERK
FROM sap_demo.analytics.fact_sales_order_item f
LEFT JOIN sap_demo.analytics.dim_material m ON f.MATNR = m.MATNR
GROUP BY f.MATNR, m.MAKTX, f.WAERK
ORDER BY sales_value DESC;

-- 4. Compras estimadas por centro e moeda
SELECT WERKS, WAERS, COUNT(*) AS item_count,
       SUM(ITEM_VALUE) AS purchase_value
FROM sap_demo.analytics.fact_purchase_order_item
GROUP BY WERKS, WAERS
ORDER BY purchase_value DESC;

-- 5. Exceções de qualidade
SELECT * FROM sap_demo.analytics.dq_results
WHERE status <> 'PASS';
