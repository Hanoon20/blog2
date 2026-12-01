---
title: "12 fórmulas de Excel que todo empleado nuevo debería conocer (con ejemplos)"
description: "Aprende las 12 fórmulas básicas de Excel que se usan en casi cualquier oficina, con ejemplos sencillos y resultados que puedes comprobar: SUMA, SI, REDONDEAR, HOY y más."
category: excel
image: /images/excel-basic-formulas-for-beginners.png
imageAlt: "Ilustración de portada con tarjetas de fórmulas de Excel apiladas: SUMA, PROMEDIO y SI con sus resultados."
tags: ["fórmulas de Excel", "Excel para principiantes", "habilidades de oficina", "SUMA y PROMEDIO"]
publishedDate: 2026-11-30
seoTitle: "12 fórmulas básicas de Excel que todo principiante debe saber"
seoDescription: "Las 12 fórmulas básicas de Excel para empleados nuevos y estudiantes, con ejemplos que puedes comprobar: SUMA, PROMEDIO, SI, REDONDEAR, ESPACIOS, HOY y más."
related: ["google-sheets-for-beginners-tutorial"]
status: published
---
La mayor parte del trabajo de oficina con hojas de cálculo usa un conjunto pequeño de fórmulas. Aprende estas doce y podrás sumar un pedido, encontrar la venta más alta, limpiar texto desordenado y mostrar la fecha de hoy. Todos los ejemplos usan una misma tabla pequeña para que puedas escribirla y comprobar cada resultado.

Los ejemplos usan el punto como separador decimal. Si tu configuración regional usa la coma, verás por ejemplo 47,25 en lugar de 47.25. Lo mismo ocurre con el separador de argumentos: en muchas configuraciones en español es el punto y coma (`;`), y en otras es la coma (`,`). Usamos `;` en los ejemplos; cámbialo si Excel te lo pide.

## Los datos de ejemplo

Escribe esto en las celdas **A1:D4**. En **D2** escribe `=B2*C2` y copia la fórmula hacia abajo hasta D4.

| Artículo | Cantidad | Precio | Total de línea |
|---|---|---|---|
| Bolígrafos | 10 | 1.50 | 15.00 |
| Cuadernos | 5 | 3.25 | 16.25 |
| Grapadoras | 2 | 8.00 | 16.00 |

Las fórmulas siempre empiezan con `=`. Un rango como `D2:D4` significa "desde D2 hasta D4".

## 1. SUMA: sumar números

```text
=SUMA(D2:D4)
```

Resultado: **47.25** (15 + 16.25 + 16).

## 2. PROMEDIO: la media

```text
=PROMEDIO(D2:D4)
```

Resultado: **15.75**.

## 3. CONTAR: cuántos números hay

```text
=CONTAR(B2:B4)
```

Resultado: **3**. CONTAR solo cuenta las celdas que contienen números.

## 4. CONTARA: cuántas celdas tienen contenido

```text
=CONTARA(A1:A4)
```

Resultado: **4**. CONTARA cuenta cualquier celda que no esté vacía, incluido el encabezado y el texto.

## 5. MAX y 6. MIN

```text
=MAX(D2:D4)    → 16.25
=MIN(D2:D4)    → 15
```

## 7. REDONDEAR: ordenar los decimales

```text
=REDONDEAR(PROMEDIO(D2:D4); 1)
```

Resultado: **15.8**. El segundo número indica cuántos decimales conservar.

## 8. SI: tomar una decisión

```text
=SI(D2>=16; "Pedido grande"; "Pedido pequeño")
```

Para D2 (15) el resultado es **Pedido pequeño**. Copia la fórmula hacia abajo y D3 mostrará **Pedido grande**. El patrón es `SI(prueba; resultado si es verdadero; resultado si es falso)`.

## 9. SUMAR.SI: sumar solo algunas filas

```text
=SUMAR.SI(B2:B4; ">=5"; D2:D4)
```

Resultado: **31.25**. Suma los totales de línea solo donde la cantidad es 5 o más (15 + 16.25).

## 10. ESPACIOS: quitar espacios sobrantes

Si A6 contiene `  hola    mundo ` con espacios de más:

```text
=ESPACIOS(A6)
```

Resultado: **hola mundo**. ESPACIOS es lo primero que conviene probar cuando una búsqueda falla sin motivo aparente.

## 11. Unir texto con &

```text
=A2&" x"&B2
```

Resultado: **Bolígrafos x10**. El símbolo `&` une texto y valores de celdas.

## 12. HOY: la fecha actual

```text
=HOY()
```

Muestra la fecha de hoy y se actualiza cada día, lo que es útil para fechas de vencimiento y cálculos de "días restantes" como `=D8-HOY()`.

## Dos hábitos que te ahorran horas

**Referencias absolutas.** Al copiar una fórmula, las referencias de celda se desplazan. Para fijar una, añade signos de dólar: `$B$1`. Pulsa **F4** después de hacer clic en una referencia para añadirlos. Úsalo con un impuesto o un precio fijo al que deban referirse todas las filas.

**Comprueba el resultado.** Después de escribir una fórmula, pregúntate si la respuesta tiene el tamaño correcto. Si tres totales de línea de unos 16 dan 47.25, es creíble. Si te sale 4725, algo va mal.

## Errores comunes y qué significan

| Error | Significado | Solución habitual |
|---|---|---|
| `#¡DIV/0!` | División entre cero o entre una celda vacía | Revisa el divisor |
| `#¿NOMBRE?` | Excel no reconoce un nombre | Revisa cómo escribiste la función |
| `#¡VALOR!` | Tipo de dato incorrecto, por ejemplo texto en un cálculo | Busca texto donde debería haber un número |
| `#¡REF!` | Se eliminó una celda referenciada | Reescribe la referencia |
| `#####` | La columna es demasiado estrecha | Ensancha la columna |

## Practica esta semana

1. Reconstruye la tabla de arriba y comprueba cada resultado.
2. Añade una fila nueva y verifica que los totales se actualizan.
3. Sustituye los artículos por tu propio proyecto y escribe fórmulas para tus datos reales.

## Sigue aprendiendo

Compara con la versión gratuita de Google en el [tutorial de Google Sheets para principiantes](/es/google-sheets/google-sheets-for-beginners-tutorial/). Cuando domines estas fórmulas, sigue con [XLOOKUP vs VLOOKUP](/excel/xlookup-vs-vlookup/) y con las [tablas dinámicas](/excel/excel-pivot-table-beginners/) (ambos en inglés).
