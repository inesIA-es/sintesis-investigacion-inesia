---
name: sintesis_investigacion
description: "Sintetizar comentarios, reseñas, encuestas, entrevistas o tickets en hallazgos priorizados por frecuencia e impacto con evidencia y confianza, para decidir contenido, producto o roadmap de inesIA y campusIA. Usar cuando haya una pila de opiniones o datos cualitativos que ordenar."
---

# Síntesis de investigación inesIA

Skill propia creada el 2026-12-30 adaptando la idea de Synthesize Research de
Anthropic (knowledge-work-plugins, Apache-2.0), reescrita para inesIA.
No se instala nada externo ni se conectan cuentas por esta vía.

## Cuándo usarla

- Comentarios de redes, reseñas, encuestas, entrevistas, tickets de soporte o
  notas de Jose que hay que convertir en decisiones.
- Antes de un radar, una especificación o un cambio de rumbo: primero qué
  duele y a quién, después qué se hace.

## Procedimiento

1. **Inventario**: qué fuentes hay, cuántas, de cuándo y qué decisión deben
   informar. Sin decisión a la vista, la síntesis es literatura.
2. **Extracción por fuente**: observaciones, citas literales que ilustren,
   comportamiento real frente a lo que se dice querer, dolores, apaño que usa
   la gente (necesidad disfrazada) y señales positivas. La cita es evidencia,
   no hallazgo.
3. **Temas**: agrupar códigos en temas que emergen de los datos, sin categorías
   prefijadas. Contar frecuencia entre fuentes y valorar impacto. Las
   contradicciones y los casos raros se conservan: suelen señalar segmentos.
4. **Matriz de prioridad**: frecuencia alta e impacto alto manda; frecuencia
   baja e impacto alto importa para su segmento; lo demás se anota y espera.
5. **Hallazgos (5-8)**, ordenados por frecuencia por impacto, cada uno con:
   frase clara, evidencia atribuida, frecuencia con denominador, impacto y
   confianza (alta, media o baja según la evidencia). Sin denominador
   verificable no hay porcentaje.
6. **Segmentos** solo si emergen del comportamiento, nunca de demografía
   imaginada: qué hacen, qué les duele, qué valoran.
7. **Recomendaciones** ligadas a hallazgos concretos, priorizadas por impacto
   y viabilidad, y **preguntas abiertas** con cómo responderlas.

## Reglas inesIA

- Español de España; citas en su idioma original cuando se responde o publica.
- Distinguir siempre lo que la gente hace de lo que dice que quiere; el
  comportamiento pesa más.
- Encuestas pequeñas: no sobreinterpretar diferencias; mirar la distribución,
  no solo la media; declarar sesgo de quien no respondió.
- Datos de clientes o personales: solo material que Jose autorice, sin subirlo
  a niveles gratuitos que lo usen para entrenar.
- La síntesis propone; Jose decide. Nada se publica ni se programa solo por
  salir en un hallazgo.

## Puerta de datos sucios y validación antes de compartir

Adaptado el 2026-12-30 con OK de Jose de la idea de
`analyze-data-quality`, `validate-data` y `build-dashboard` del pack
`data-analytics` de https://github.com/openai/plugins (licencia
propietaria verificada en su `plugin.json` el 2026-12-30: solo la idea,
texto y código propios, pack no instalado ni conectado a cuentas).
Aplica cuando la síntesis o un panel salen de una tabla, no solo de
opiniones: ningún panel se construye sobre datos sin vetar.

1. **Vetar la tabla antes de resumirla**, con denominador siempre:
   completitud (nulos y centinelas tipo `''`, `unknown`, `n/a`, `0`,
   `-1` por columna y por segmento/periodo, distinguiendo hueco
   esperado de rotura), unicidad (filas exactas duplicadas y clave
   primaria o compuesta duplicada al grano declarado; normalizar
   espacios y mayúsculas antes de juzgar duplicados), validez (tipos,
   formatos, fechas futuras, rangos), consistencia (unidades, moneda,
   estado contra fecha), integridad al cruzar (huérfanos, filas antes y
   después del cruce: un cruce que multiplica filas infla cualquier
   suma), frescura (fecha «a día de», particiones que faltan,
   reescrituras históricas sin anotar) y atípicos con método robusto
   (cuantiles/MAD), no a ojo. Tasas, no solo conteos; por tiempo y
   segmento cuando se pueda. Cada hallazgo: qué falló, evidencia con
   conteo y denominador, por qué importa, severidad, causa probable y
   arreglo o prueba automática solo si la regla es estable.
2. **Validar la afirmación, no el aspecto.** Recalcular la cifra titular
   desde numerador y denominador crudos, seguir unas filas de principio
   a fin y reconciliar un total contra una fuente de confianza. Trampas
   que se buscan a propósito: denominador que cambia entre periodos,
   media de medias sin ponderar, periodo parcial contra completo,
   sesgo de supervivencia (quién falta en la tabla), segmentos definidos
   por el resultado, paradoja de Simpson, correlación vendida como
   causa, subtotales que no suman el total, zonas horarias y cortes de
   día distintos, saltos de tendencia y 0 %/100 % sin explicación. En
   gráficos: barras desde cero salvo motivo declarado, escalas
   comparables, ejes y unidades rotulados, título que dice lo que el
   dato sostiene y salvedades junto a la afirmación que matizan.
3. **Veredicto antes de compartir:** listo para compartir, compartir
   con salvedades (nombradas, visibles junto a la cifra) o necesita
   revisión. Lo no verificable se etiqueta como tal con qué haría falta
   para verificarlo; los bloqueos de entrega van aparte de las mejoras.
- **Herramienta propia:** `calidad_datos.py`, junto a esta skill, veta
  un CSV en local (duplicados, clave, nulos/centinelas con denominador,
  fechas futuras, atípicos MAD y reconciliación de una suma declarada)
  y devuelve ese veredicto. Coste 0 €. Prueba 2026-12-30 en
  `~/workspace/especialistas/openai-plugins-adaptacion-2026-12-30/`.
