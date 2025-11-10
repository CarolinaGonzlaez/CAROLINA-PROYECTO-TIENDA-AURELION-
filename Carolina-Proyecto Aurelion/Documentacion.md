# Documentación del Proyecto – Chatbot Tienda del Grupo 4
## Sprint 1:
## 1. Planteamiento del problema
Somos una nueva tienda pequeña que acaba de abrir al público.
Como llevamos poco tiempo de funcionamiento, queremos conocer mejor a nuestros clientes y optimizar la operación de la tienda.
Por esta razón, hemos estado recopilando información para responder a las siguientes preguntas:
1.	¿Cuáles son los productos más comprados y con mayor frecuencia? (para planificar el reabastecimiento).
2.	¿Qué días se presentan las mayores ventas? (para diseñar estrategias de promoción).
3.	¿Cuáles son los medios de pago más utilizados? (para mejorar la experiencia del cliente y la gestión del negocio).
El objetivo del proyecto es diseñar un chatbot que permita consultar y analizar esta información de manera automática, ayudando en la toma de decisiones del negocio.
________________________________________
## 2. Dataset de referencia
Fuente: bases de datos proporcionadas por el equipo del proyecto Aurelion.
Descripción general:
El dataset está compuesto por cuatro tablas principales (Ventas, Productos, Clientes y Detalles_Venta) que contienen información detallada sobre las operaciones de la tienda.
El chatbot utilizará estos datos para responder preguntas sobre ventas, productos y comportamiento de los clientes.

### Especificaciones generales
- Fecha: formato YYYY-MM-DD
- Moneda: sin especificar
- Totales del dataset:
  - Clientes: 100
  - Productos: 100
  - Ventas: 120


### Tabla 1: Ventas
| Campo       | Tipo de dato | Descripción                                 | Escala |
|:-----------:|:------------:|:--------------------------------------------|:------:|
| id_venta    | Entero       | Identificador único de la venta              | Nominal|
| fecha       | Fecha        | Fecha de la venta (YYYY-MM-DD)               | Intervalo |
| id_cliente  | Entero       | FK -> Clientes.id_cliente                    | Nominal |
| medio_pago  | Texto        | Método de pago (efectivo, tarjeta, transferencia, QR) | Nominal |
| total       | Decimal      | Importe total de la venta                    | Razón  |

### Tabla 2: Detalles_Ventas
| Campo         | Tipo de dato | Descripción                            | Escala |
|:-------------:|:------------:|:---------------------------------------|:------:|
| id_detalle    | Entero       | PK del detalle                         | Nominal|
| id_venta      | Entero       | FK -> Ventas.id_venta                  | Nominal|
| id_producto   | Entero       | FK -> Productos.id_producto            | Nominal|
| cantidad      | Entero       | Unidades vendidas                      | Razón  |
| precio_unitario | Decimal    | Precio en la venta                     | Razón  |
| importe       | Decimal      | cantidad × precio_unitario             | Razón  |

### Tabla 3: Productos
| Campo         | Tipo de dato | Descripción                            | Escala |
|:-------------:|:------------:|:---------------------------------------|:------:|
| id_producto   | Entero       | Identificador único del producto       | Nominal|
| nombre_producto | Texto      | Nombre del producto                    | Nominal|
| categoria     | Texto        | Ej. Alimentos, Limpieza                | Nominal|
| precio_unitario | Decimal    | Precio de venta al público             | Razón  |

### Tabla 4: Clientes
| Campo         | Tipo de dato | Descripción                            | Escala |
|:-------------:|:------------:|:---------------------------------------|:------:|
| id_cliente    | Entero       | Identificador único del cliente        | Nominal|
| nombre_cliente| Texto        | Nombre del cliente                     | Nominal|
| email         | Texto        | Correo electrónico                      | Nominal|
| medio_pago    | Texto        | Medio de pago preferido                 | Nominal|
| ciudad        | Texto        | Ciudad de residencia                    | Nominal|
| fecha_alta    | Fecha        | Fecha de registro (YYYY-MM-DD)          | Intervalo |

---
_______________________________
## 3. Relación entre tablas
- Detalles_Ventas.id_producto → Productos.id_producto  
- Ventas.id_cliente → Clientes.id_cliente  
- Detalles_Ventas.id_venta → Ventas.id_venta

Usos: productos más vendidos, frecuencia por categoría, medios de pago usados, días con mayor volumen.
________________________________________
## 4. Pseudocódigo del chatbot (resumen)
Pantalla de Bienvenida
1.	Mostrar mensaje de bienvenida al usuario.
2.	Desplegar menú con los departamentos o categorías de productos.
3.	Solicitar al usuario seleccionar los productos que desea comprar.
4.	Confirmar la selección de productos.
5.	Solicitar el tipo de pago (efectivo o tarjeta).
6.	Generar e imprimir el ticket de compra.
Pantalla de Tienda
1.	Registrar cada venta y almacenar la información en la base de datos.
2.	Permitir la generación de reportes diarios y semanales.
3.	Identificar los productos más vendidos durante la semana.
4.	Analizar los días de mayor venta.
5.	Mostrar un resumen general al administrador.
________________________________________
## 5. Objetivos funcionales del chatbot
- Registrar ventas y consultar productos de forma interactiva.
- Responder consultas de los administradores sobre desempeño del negocio.
- Analizar tendencias de ventas y comportamiento de los clientes.
- Facilitar la toma de decisiones basadas en datos.
________________________________________
## 6. Sugerencias y mejoras aplicadas por Copilot
- Estructura del documento: Se reorganizaron las secciones 2, 3 y 5 para mantener  un orden lógico entre dataset, relaciones y objetivos.
- Redacción técnica: Se simplificaron textos y se usó un lenguaje más claro y profesional.
- Relaciones entre tablas (FK): En la sección 3 se añadió la notación FK → Tabla.Campo para describir vínculos entre Ventas, Detalles_Ventas, Productos y Clientes.
- Dataset: En la sección 2 se incluyeron formato de fecha y totales de registros
## Sprint 2:
## Caso de estudio 1: ¿Cuáles son los productos más comprados y con mayor frecuencia?

### Variables
Solo se empleó la base de datos **Detalles_Venta** y las variables consideradas fueron:

| Variable | Tipo de dato | Descripción | Uso en el análisis |
|-----------|---------------|--------------|--------------------|
| nombre_producto | Entero | Identificador del producto | Variable clave — agrupa los registros por tipo de producto |
| cantidad | Entero | Número de unidades vendidas | Se usa en limpieza para eliminar registros con 0 o negativos |
| importe | Decimal | Total de la venta (cantidad × precio_unitario) | Variable clave — se promedia por producto para conocer rendimiento |

### Estadística usada
Se aplicó la **media o promedio** para determinar el importe promedio por producto, lo que permite identificar los productos más vendidos.

**Top 5 productos por promedio de importe:**

| Producto | Importe promedio |
|-----------|------------------|
| Sprite 1.5L | 19,856 |
| Empanadas Congeladas | 19,112 |
| Vino Tinto Malbec 750ml | 18,876 |
| Pizza Congelada Muzzarella | 17,144 |
| Avena Instantánea 250g | 15,812 |

**Top 5 productos por promedio de cantidad vendida:**

| Producto | Cantidad promedio |
|-----------|-------------------|
| Lentejas Secas 500g | 5.0 |
| Jabón de Tocador | 5.0 |
| Helado Chocolate 1L | 5.0 |
| Fideos Spaghetti 500g | 4.5 |
| Coca Cola 1.5L | 4.5 |

### Outliers
Se calcularon según la metodología de [Outlier.org](https://articles.outlier.org/calculate-outlier-formula), detectando valores atípicos en el importe de ciertos productos.  
Algunos ejemplos:

| Producto | Importe |
|-----------|----------|
| Toallas Húmedas x50 | 2,902 |
| Aceitunas Negras 200g | 11,970 |
| Helado Vainilla 1L | 2,345 |
| Fernet 750ml | 8,122 |
| Medialunas de Manteca | 2,069 |

### Hallazgo
En base a la base de datos **Detalle_Ventas**, se establece la relación entre producto, cantidad e importe, determinando el **Top 10 de productos más vendidos**.

### Correlación de las variables
|                | cantidad | precio_unitario | importe |
|----------------|-----------|-----------------|----------|
| cantidad | 1.000 | -0.074 | 0.600 |
| precio_unitario | -0.074 | 1.000 | 0.679 |
| importe | 0.600 | 0.679 | 1.000 |

El análisis muestra que el importe total está influido tanto por la cantidad vendida (r = 0.60) como por el precio unitario (r = 0.68).  
No existe relación importante entre cantidad y precio unitario (r = −0.07), lo que indica que las ventas dependen más de la **demanda** que del precio.
La correlación entre cantidad e importe es de 0.60, indicando que a mayor cantidad vendida, mayor importe total de venta.

### Distribución de las variables
Se empleo la metdodologia descrita en de (https://www.universoformulas.com/estadistica/descriptiva/asimetria-curtosis/), ademas de emplear uan libreria llamada scipy, la cual permite desarrollar este apartado de una manera mas sencilla: 
- **Asimetría:** 0.87  
- **Curtosis:** 0.12  
- **Tipo de distribución:** Asimétrica positiva (sesgo a la derecha), más picuda.  
La variable presenta una distribución asimétrica positiva (sesgo a la derecha), con pocos valores muy altos y la mayoría concentrados cerca de la media.  

**Conclusión:**  
La mayoría de los productos presentan importes moderados, pero existen algunos con valores altos que elevan el promedio.  
La distribución está sesgada hacia la derecha y concentrada cerca de la media.

---

## Caso de estudio 2: ¿Qué días se presentan las mayores ventas?

### Variables
Se emplearon las bases de datos **Detalles_Venta** y **Ventas**, y las variables consideradas fueron:

| Variable | Tipo de dato | Descripción | Uso en el análisis | Base de datos |
|-----------|---------------|--------------|--------------------|----------------|
| id_venta | Ordinario | Identificador de la venta | Se empleó para empalmar las dos bases de datos | Detalles_Venta, Ventas |
| fecha | Ordinario | Fecha de la venta realizada | Se usa para analizar los días con mayores y menores ventas | Ventas |
| importe | Decimal | Total de la venta (cantidad × precio_unitario) | Variable clave — se promedia por fecha para conocer el rendimiento diario | Detalles_Venta |

### Estadística usada
Se utilizaron medidas de tendencia central:

- **Promedio:** valor representativo de las ventas diarias.  
- **Mediana:** evidencia irregularidad en las ventas (el promedio es mayor que la mediana).  
- **Máximo y mínimo:** permiten identificar los días con ventas extremas.

| Medida | Valor |
|--------|--------|
| Promedio diario de ventas | $28,510 |
| Mediana diaria de ventas | $24,434 |
| Día con mayores ventas | 2024-01-10 – $84,236 |
| Día con menores ventas | 2024-01-04 – $1,876 |

**Conclusión estadística:**  
Las ventas no son constantes, presentando picos significativos a inicios y mediados de año.

### Outliers
| Fecha | Importe |
|--------|----------|
| 2024-01-10 | 84,236 |
| 2024-06-02 | 76,427 |
| 2024-06-11 | 74,312 |
| 2024-06-19 | 74,961 |

### Correlación de las variables
|                | fecha_ordinal | cantidad | importe |
|----------------|----------------|-----------|----------|
| fecha_ordinal | 1.000 | 0.038 | 0.100 |
| cantidad | 0.038 | 1.000 | 0.900 |
| importe | 0.100 | 0.900 | 1.000 |

El análisis muestra una correlación fuerte entre **cantidad** e **importe** (r = 0.90), indicando que el volumen de ventas es el factor más influyente en los ingresos diarios.  
La relación con la fecha es débil (r < 0.10), lo que sugiere que el tiempo no afecta significativamente las ventas en el periodo analizado.

### Distribución de las variables
- **Asimetría:** 0.86  
- **Curtosis:** 0.24  
- **Tipo de distribución:** Asimétrica positiva y levemente picuda.
La variable presenta una distribución asimétrica positiva (sesgo a la derecha), con pocos valores muy altos y la mayoría concentrados cerca de la media.  

**Conclusión:**  
La mayoría de los días presentan ventas moderadas, aunque algunos días excepcionales con ventas muy altas elevan el promedio.

---

## Caso de estudio 3: ¿Cuáles son los medios de pago más utilizados?

### Variables
Solo se empleó la base de datos **Ventas**, y las variables consideradas fueron:

| Variable | Tipo de dato | Descripción | Uso en el análisis |
|-----------|---------------|--------------|--------------------|
| fecha | Ordinario | Fecha de la venta realizada | Permite observar la tendencia de métodos de pago en el tiempo |
| medio_pago | Ordinario | Método de pago utilizado | Variable clave — se cuenta para establecer los medios más usados |

### Estadística usada
Se utilizó la **moda** para identificar el método de pago más utilizado, complementado con un conteo general:

| Medio de pago | Frecuencia |
|----------------|-------------|
| Efectivo | 37 |
| QR | 30 |
| Transferencia | 27 |
| Tarjeta | 26 |

**Conclusión:**  
El **efectivo** es el medio de pago más utilizado, seguido de **QR**, que se mantiene estable a lo largo del tiempo, mostrando una tendencia creciente y confiable entre los clientes.