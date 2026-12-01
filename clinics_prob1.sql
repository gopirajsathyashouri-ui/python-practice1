SELECT
    c.clinic_name,
    COUNT(cp.payment_id) AS payment_count,
    COALESCE(SUM(cp.amount_inr), 0) AS total_collected_inr
FROM clinics AS c
LEFT JOIN clinic_payments AS cp
    ON c.clinic_id = cp.clinic_id
    AND cp.payment_date >= '2026-11-01'
    AND cp.payment_date < '2026-12-01'
GROUP BY c.clinic_id, c.clinic_name
ORDER BY total_collected_inr DESC, c.clinic_name ASC;