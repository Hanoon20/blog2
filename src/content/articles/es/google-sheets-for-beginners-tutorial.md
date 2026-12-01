---
title: "Google Sheets para principiantes: tutorial completo paso a paso"
description: "¿Primera vez con Google Sheets? Aprende lo básico en una sola guía: datos, fórmulas, formato, orden, filtros, cómo compartir y atajos que te ahorran tiempo."
category: google-sheets
image: /images/google-sheets-for-beginners-tutorial.png
imageAlt: "Ilustración de portada de un tutorial de Google Sheets para principiantes con una hoja de cálculo, una fórmula de suma y una barra de formato."
tags: ["tutorial de Google Sheets", "principiantes", "hojas de cálculo", "estudiantes"]
publishedDate: 2026-11-30
seoTitle: "Google Sheets para principiantes: tutorial paso a paso"
seoDescription: "Aprende Google Sheets desde cero: datos, SUMA y PROMEDIO, formato, orden, filtros, cómo compartir y atajos. Guía clara para estudiantes y trabajadores."
related: ["excel-basic-formulas-for-beginners"]
featured: true
status: published
---
Google Sheets es una hoja de cálculo gratuita que funciona en tu navegador. Sirve para llevar un presupuesto, anotar las notas de un curso, gestionar un pequeño negocio o compartir una lista de tareas con tu equipo. Como se guarda sola y vive en línea, puedes abrir el mismo archivo desde el móvil, un portátil o el ordenador del trabajo.

Este tutorial te lleva de una hoja en blanco a una tabla útil que puedes compartir. No necesitas experiencia previa.

## Paso 1: crea tu primera hoja de cálculo

1. Entra en **sheets.google.com** e inicia sesión con una cuenta de Google.
2. Haz clic en **Hoja de cálculo en blanco**.
3. Haz clic en "Hoja de cálculo sin título", arriba a la izquierda, y ponle un nombre claro, por ejemplo `Notas de clase`.

Una hoja de cálculo es una cuadrícula. Cada recuadro es una **celda**, cada línea horizontal es una **fila** (1, 2, 3) y cada línea vertical es una **columna** (A, B, C). La dirección de una celda es su columna seguida de su fila, por ejemplo `B2`.

## Paso 2: introduce datos

Haz clic en una celda y escribe. Pulsa **Intro** para bajar o **Tab** para ir a la derecha. Escribe esta tabla a partir de **A1**:

| Nombre | Matemáticas | Ciencias | Total | Promedio |
|---|---|---|---|---|
| Asha | 78 | 85 | | |
| Ben | 64 | 72 | | |
| Chen | 91 | 88 | | |

Pon los encabezados en la primera fila, un dato por celda y no dejes filas vacías dentro de la tabla. Así, ordenar, filtrar y usar fórmulas funcionará bien más adelante.

## Paso 3: tus primeras fórmulas

Toda fórmula empieza con `=`. Haz clic en **D2** y escribe:

```text
=SUMA(B2:C2)
```

Pulsa Intro. Obtienes **163** (78 + 85). Ahora haz clic en **E2** y escribe:

```text
=PROMEDIO(B2:C2)
```

Obtienes **81.5**. Para copiar una fórmula hacia abajo, selecciona D2:E2 y arrastra el cuadradito de la esquina inferior derecha hasta la fila 4. Sheets ajusta las referencias de cada fila automáticamente. Debes ver esto:

| Nombre | Total | Promedio |
|---|---|---|
| Asha | 163 | 81.5 |
| Ben | 136 | 68 |
| Chen | 179 | 89.5 |

Prueba algunas más:

```text
=MAX(B2:B4)      → 91, la nota más alta en Matemáticas
=MIN(B2:B4)      → 64, la nota más baja en Matemáticas
=REDONDEAR(PROMEDIO(B2:B4); 1)   → 77.7, el promedio de la clase en Matemáticas
```

<div class="callout">

**Importante:** los nombres de las funciones y el separador de argumentos dependen del idioma y de la configuración regional de tu hoja. En español se usa `SUMA` y `PROMEDIO`. El separador puede ser punto y coma (`;`) o coma (`,`), y los decimales pueden verse con coma (81,5). Si una fórmula da error de análisis, prueba con el otro separador.

</div>

## Paso 4: dale formato para que se lea bien

- Selecciona la fila de encabezados y pulsa **Negrita** (o Ctrl + B).
- Usa **Formato → Número** para mostrar moneda, porcentajes o fechas.
- Usa el botón de **color de relleno** para sombrear el encabezado.
- Haz doble clic en la línea entre dos letras de columna para ajustar el ancho automáticamente.

## Paso 5: inmoviliza la fila de encabezados

Cuando la tabla se alarga, los encabezados desaparecen al desplazarte. Haz clic en **Ver → Inmovilizar → 1 fila** para que sigan visibles.

## Paso 6: ordena y filtra

- **Ordenar:** selecciona la tabla y elige **Datos → Ordenar intervalo → Opciones avanzadas de ordenación de intervalo**. Marca "Los datos tienen una fila de encabezado" y ordena por Total de Z a A para ver primero a la persona con mejor resultado.
- **Filtrar:** selecciona la tabla y haz clic en **Datos → Crear un filtro**. Aparecen flechas en los encabezados para mostrar solo ciertas filas.

## Paso 7: resalta con formato condicional

Para colorear en rojo los totales por debajo de 140, selecciona **D2:D4**, elige **Formato → Formato condicional**, configura la regla **Es menor que** `140`, elige un relleno rojo y haz clic en **Listo**. El 136 de Ben queda resaltado.

## Paso 8: comparte tu hoja

Haz clic en el botón verde **Compartir**, escribe un correo electrónico y elige un rol:

| Rol | ¿Puede editar? |
|---|---|
| Lector | No, solo lee |
| Comentarista | Puede comentar, no cambiar datos |
| Editor | Sí, edición completa |

Si cometes un error, usa **Archivo → Historial de versiones → Ver historial de versiones** para volver a una copia anterior.

## Atajos que vale la pena aprender

| Windows | Mac | Qué hace |
|---|---|---|
| Ctrl + Z | Cmd + Z | Deshacer |
| Ctrl + C / V | Cmd + C / V | Copiar y pegar |
| Ctrl + Mayús + V | Cmd + Mayús + V | Pegar solo los valores |
| Ctrl + ; | Cmd + ; | Insertar la fecha de hoy |
| Ctrl + Espacio | Ctrl + Espacio | Seleccionar la columna |
| Mayús + Espacio | Mayús + Espacio | Seleccionar la fila |

## Errores frecuentes de principiantes

- **Escribir números con símbolos** (como `50 USD`). Escribe 50 y da formato a la celda.
- **Combinar celdas** dentro de una tabla de datos. Rompe el orden y las fórmulas.
- **Dejar filas vacías** dentro de la tabla.
- **Escribir el resultado en lugar de la fórmula.** El número no se actualizará cuando cambien los datos.

## Qué aprender después

Cuando te sientas cómodo, practica con las [12 fórmulas de Excel para empleados nuevos](/es/excel/excel-basic-formulas-for-beginners/), que funcionan de forma muy parecida en Google Sheets. También puedes leer sobre las [10 funciones que todo dueño de un pequeño negocio debería conocer](/google-sheets/google-sheets-functions-small-business/) (en inglés).
