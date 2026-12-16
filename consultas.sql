-- nombre: por_region
-- ¿Cuántos establecimientos vigentes hay en cada región?
SELECT region, COUNT(*) AS establecimientos
FROM vigentes
GROUP BY region
ORDER BY establecimientos DESC, region;

-- nombre: publico_privado_por_region
-- ¿Qué parte de cada región es pública y qué parte privada?
SELECT region,
       SUM(sistema = 'Público') AS publicos,
       SUM(sistema = 'Privado') AS privados,
       ROUND(100.0 * SUM(sistema = 'Público') / COUNT(*), 1) AS porcentaje_publico
FROM vigentes
GROUP BY region
ORDER BY porcentaje_publico DESC, region;

-- nombre: comunas_con_menos
-- ¿Qué 15 comunas tienen menos establecimientos?
SELECT region, comuna, COUNT(*) AS establecimientos
FROM vigentes
GROUP BY region, comuna
ORDER BY establecimientos, comuna
LIMIT 15;

-- nombre: urgencia_por_region
-- ¿Cuántos establecimientos con urgencia hay en cada región?
SELECT region, SUM(urgencia = 'Sí') AS con_urgencia, COUNT(*) AS establecimientos
FROM vigentes
GROUP BY region
ORDER BY con_urgencia DESC, region;

-- nombre: por_tipo
-- ¿Cuáles son los tipos de establecimiento más comunes?
SELECT tipo, COUNT(*) AS establecimientos
FROM vigentes
GROUP BY tipo
ORDER BY establecimientos DESC, tipo
LIMIT 10;
