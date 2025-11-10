while True:#Importar la librerias necesarias
 import pandas as pd 
import matplotlib.pyplot as plt
from scipy.stats import skew, kurtosis

# Cargar base de datos
ruta_BD_Detalles_Venta = r"UBICAION_BASE_DE_DATOS_DETALLES_VENTAS.csv"
ruta_BD_Venta = r"UBICAION_BASE_DE_DATOS_VENTAS.csv"
ruta_BD_Cleinte = r"UBICAION_BASE_DE_DATOS_ClIENTES.csv"

#Declaracion de Funciones para cada caso de estudio propuesto 
def analizar_productos():
    print("\n ANÁLISIS: Productos más comprados y con mayor frecuencia")
    print("-------------------------------------------------------------")

    # Cargar base de datos
    dventa = pd.read_csv(ruta_BD_Detalles_Venta)

    # Limpieza de datos
    Ldventa = dventa.dropna(subset=['cantidad', 'precio_unitario', 'importe'])
    Ldventa = Ldventa[Ldventa['cantidad'] > 0]

    # Guardar la base de datos, ya actulaizada
    Ldventa.to_csv(r"UBICAION_BASE_DE_DATOS_DETALLES_VENTAS.csv",index = False)

    # Distribución (Asimetría y Curtosis)
    D_detalle = Ldventa['importe']
    asimetria = skew(D_detalle)
    curtosis_val = kurtosis(D_detalle)

    print(f"Asimetría: {asimetria:.3f}")
    print(f"Curtosis: {curtosis_val:.3f}")

    # Interpretación de la distribución
    if abs(asimetria) < 0.1:
        print("Distribución aproximadamente simétrica (normal).")
    elif asimetria > 0:
        print("Distribución asimétrica positiva: hay pocos valores muy altos.")
    else:
        print("Distribución asimétrica negativa: hay pocos valores muy bajos.")

    if abs(curtosis_val) < 0.1:
        print("Curtosis normal (campana clásica).")
    elif curtosis_val > 0:
        print("Distribución más picuda: valores concentrados cerca de la media.")
    else:
        print("Distribución achatada: valores más dispersos.")

    # Promedios de importe y cantidad
    promedio_importe = (
        Ldventa.groupby('nombre_producto')['importe']
        .mean()
        .reset_index()
        .sort_values(by='importe', ascending=False)
    )
    promedio_cantidad = (
        Ldventa.groupby('nombre_producto')['cantidad']
        .mean()
        .reset_index()
        .sort_values(by='cantidad', ascending=False)
    )

    print("\nTop 5 productos por promedio de importe:")
    print(promedio_importe.head(), "\n")

    print("Top 5 productos por promedio de cantidad vendida:")
    print(promedio_cantidad.head(), "\n")

    # Outliers
    SL = Ldventa[['nombre_producto', 'importe']]
    Q1 = SL['importe'].quantile(0.25)
    Q3 = SL['importe'].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
    outliers = SL[(SL['importe'] < limite_inferior) | (SL['importe'] > limite_superior)]

    print("Valores atípicos detectados:")
    print(outliers.head(10), "\n")

    # Correlación entre variables
    variables = Ldventa[['cantidad', 'precio_unitario', 'importe']]
    matriz_corr = variables.corr()
    print("Matriz de correlación:")
    print(matriz_corr, "\n")

    # Gráfico 
    top_10 = promedio_importe.head(10)
    plt.figure(figsize=(8, 8))
    plt.pie(
        top_10['importe'],
        labels=top_10['nombre_producto'],
        autopct='%1.1f%%'
    )
    plt.title('Top 10 productos con mayor importe promedio', fontsize=13)
    plt.show()

def analizar_dias():
    print("\n ANÁLISIS: Días con mas ventas")
    print("-------------------------------------------------------------")

    # Cargar base de datos
    dventa = pd.read_csv(ruta_BD_Detalles_Venta)
    venta = pd.read_csv(ruta_BD_Venta)

    # Limpieza de datos
    dventa.duplicated().sum()
    venta.duplicated().sum()

    Ldventa= dventa.dropna(subset= ['cantidad', 'precio_unitario', 'importe','id_venta'])
    Lventa= venta.dropna(subset= ['fecha', 'id_venta'])

    Ldventa = Ldventa[
    (Ldventa['cantidad'] > 0) &
    (Ldventa['precio_unitario'] > 0) &
    (Ldventa['importe'] > 0) &
    (Ldventa['id_venta'] > 0)]

    Lventa = Lventa[
    (Lventa['id_cliente'] > 0) &
    (Lventa['id_venta'] > 0)]

    # Guardar la base de datos, ya actulaizada
    Ldventa.to_csv(r"UBICAION_BASE_DE_DATOS_DETALLES_VENTAS.csv",index = False)
    Lventa.to_csv(r"UBICAION_BASE_DE_DATOS_VENTAS.csv",index = False)  

    #Realizar el emplame de la variables necesarias y organizar 
    ventas_totales = pd.merge(Ldventa, Lventa, on='id_venta')
    ventas_dia = ventas_totales.groupby('fecha')['importe'].sum().reset_index()
    ventas_dia_Ord = ventas_dia.sort_values(by='importe', ascending=False)

    # Distribución (Asimetría y Curtosis)
    asimetria = skew(ventas_dia['importe'])
    curtosis_val = kurtosis(ventas_dia['importe'])

    print(f"Asimetría: {asimetria:.3f}")
    print(f"Curtosis: {curtosis_val:.3f}")

 # Interpretación de la distribución
    if abs(asimetria) < 0.1:
        print("Distribución aproximadamente simétrica (normal).")
    elif asimetria > 0:
        print("Distribución asimétrica positiva: hay pocos valores muy altos.")
    else:
        print("Distribución asimétrica negativa: hay pocos valores muy bajos.")

    if abs(curtosis_val) < 0.1:
        print("Curtosis normal (campana clásica).")
    elif curtosis_val > 0:
        print("Distribución más picuda: valores concentrados cerca de la media.")
    else:
        print("Distribución achatada: valores más dispersos.")

    # Calculos varibles estadisticas 
    promedio = ventas_dia_Ord['importe'].mean()   
    mediana = ventas_dia_Ord['importe'].median()   
    maximo = ventas_dia_Ord['importe'].max()  
    minimo = ventas_dia_Ord['importe'].min() 
    dia_max= ventas_dia_Ord[ventas_dia_Ord['importe'] == maximo]['fecha']
    dia_min= ventas_dia_Ord[ventas_dia_Ord['importe'] == minimo]['fecha']

    print(f"Promedio diario de ventas es: ${promedio:,.0f}") 
    print(f"Mediana diaria de ventas es: ${mediana:,.0f}")
    print(f"Día con mayores ventas es : ${maximo:,.0f}:")
    print(dia_max.to_list())
    print(f"Día con menores ventas es : ${minimo:,.0f}")
    print(dia_min.to_list())

    # Outliers
    Q1 = ventas_dia['importe'].quantile(0.25)
    Q3 = ventas_dia['importe'].quantile(0.75)
    IQR = Q3 - Q1
    limite_inferior = Q1 - 1.5 * IQR
    limite_superior = Q3 + 1.5 * IQR
    outliers = ventas_dia[(ventas_dia['importe'] < limite_inferior) | (ventas_dia['importe'] > limite_superior)]

    print("Valores atípicos detectados:")
    print(outliers.head(10), "\n")

    # Correlación entre variables
    ventas_CR = ventas_totales.groupby('fecha')[['cantidad', 'importe']].sum().reset_index()
    ventas_CR['fecha'] = pd.to_datetime(ventas_CR['fecha'])
    ventas_CR['fecha_ordinal'] = ventas_CR['fecha'].map(lambda x: x.toordinal())
    corr = ventas_CR[['fecha_ordinal', 'cantidad', 'importe']].corr()
    print("Matriz de correlación:")
    print(corr, "\n")

    # Gráfico 
    top10 = ventas_dia_Ord.head(10)
    plt.figure(figsize=(8,4))
    plt.bar(top10['fecha'], top10['importe'], color='orange')
    plt.title('Top 10 días con mayores venta')
    plt.xlabel('Fecha')
    plt.ylabel('Importe total ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.show()

def analizar_metodos_pago():
    print("\n ANÁLISIS: Metodos de pago mas usados")
    print("-------------------------------------------------------------")

    # Cargar base de datos
    venta = pd.read_csv(ruta_BD_Venta)

    # Limpieza de datos
    venta.duplicated().sum()
    Lventa= venta.dropna(subset= ['medio_pago'])

    # Guardar la base de datos, ya actulaizada
    Lventa.to_csv(r"UBICAION_BASE_DE_DATOS_VENTAS.csv",index = False)

    # Establecer el uso de los metodos de pago 
    medio_PAG = Lventa['medio_pago'].value_counts()
    print(medio_PAG)

    # Calculos varibles estadisticas
    moda = medio_PAG.idxmax()
    print(f"La moda es: {moda}")

    # Gráfico 
    # Se realizo una transformación de la variable de fecha a variable de timepo, y se agrupa por mes 
    Lventa['fecha'] = pd.to_datetime(Lventa['fecha'])  
    ventas_AGR = Lventa.groupby([Lventa['fecha'].dt.to_period('M'), 'medio_pago']).size().reset_index(name='frecuencia')

    plt.figure(figsize=(10, 6))
    for medio in ventas_AGR['medio_pago'].unique():
      data = ventas_AGR[ventas_AGR['medio_pago'] == medio]
      plt.plot(data['fecha'].astype(str), data['frecuencia'], label=medio)
      
    plt.title('Tendencia de Uso de Medios de Pago a lo Largo del Tiempo')
    plt.xlabel('Fecha')
    plt.ylabel('Frecuencia de Uso')
    plt.xticks(rotation=45) 
    plt.legend(title="Medio de Pago")
    plt.tight_layout()

while True:
    print("\n*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
    print("🤑 Bienvenido al Chatbot - Tienda del Grupo 4")
    print("*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*-*")
    print("1. Tematica")
    print("2. Problema")
    print("3. Solución")
    print("4. Proceso y pasos")
    print("5. Base de datos")
    print("6. Integrantes")
    print("7. Análisis: Productos más vendidos")
    print("8. Análisis: Días con mas ventas")
    print("9. Análisis: Medios de pago mas usados")
    print("0. Salir")
    
    opcion = input("\nSelecciona una opción: ")

    match opcion:
        case "1":
            print("\n TEMÁTICA:")
            print("Diseño de un chatbot para una tienda pequeña que permita analizar las ventas y el comportamiento de compra en los clientes.")
        case "2":
            print("\n PROBLEMA:")
            print("La tienda quiere conocer qué productos se venden más, los días con mayores ventas y los medios de pago más usados.")
        case "3":
            print("\n SOLUCIÓN:")
            print("Crear un chatbot que permita consultar y analizar la información de ventas para facilitar la toma de decisiones.")
        case "4":
            print("1. Recolección de datos: reunir y organizar archivos Excel.")
            print("2. Conversión: pasar archivos a CSV (si es necesario) y cargarlos en Python.")
            print("3. Limpieza: eliminar duplicados, nulos y errores de formato.")
            print("4. Análisis: identificar productos más vendidos, días de mayor venta y medios de pago.")
            print("5. Visualización: crear gráficos y tablas con resultados.")
            print("6. Chatbot: conectar análisis con respuestas automáticas.")
            print("7. Pruebas: verificar funcionamiento y corregir errores.")
            print("8. Reportes: generar informes o dashboards finales.\n")
        case "5":
            print("\n BASE DE DATOS (Ventas, Detalles de Ventas, Clientes y Productos):")
            print("La base de datos utilizada para el chatbot está compuesta por cuatro documentos XLSX relacionados:")
            print("\n1 Ventas:")
            print("   - Campos: id_venta, fecha, id_cliente, nombre_cliente,email, medio_pago, importe")
            print("   - Contiene los registros de todas las transacciones realizadas en la tienda inluyendo la fecha y el medio de pago.")
            print("   - Es la tabla principal para el análisis de los dias con mayort cantidad de ventas y las tendecias de metodos de pago.")
            print("\n2 Clientes:")
            print("   - Campos: id_cliente, nombre_cliente, email")
            print("   - Permite identificar los clientes y analizar hábitos de compra.")
            print("\n3 Productos:")
            print("   - Campos: id_producto, nombre_producto, categoria, precio_unitario")
            print("   - Facilita conocer los productos más vendidos y su distribución por categoría.")
            print("\n4 Detalles de Ventas:")
            print("   - Campos: id_venta, id_producto, nombre_prodcuto, cantidad, precio_unitario, importe")
            print("   - Relaciona cada venta con los productos comprados.")
            print("   - Permite calcular cuántas unidades se venden por producto.")
            print("\n** Escala de la base de datos:")
            print("   - 120 ventas registradas")
            print("   - 100 productos disponibles")
            print("   - 100 clientes activos")
            print("\n** El chatbot usará esta información para mostrar:")
            print("   - El total de ventas por producto")
            print("   - Los productos más comprados")
            print("   - Los medios de pago más usados")
            print("   - Los días con mayor número de ventas")
        case "6":
            print("\n INTEGRANTES:")
            print("Juan Medina")
            print("Carolina Gonzalez")
            print("Jose Garcia")
            print("Sofia Quintana")
            print("Yusdeigly Soto")
            print("David Matos")
            print("Luis Parra")
            print("Daniel Duque")
        case "7":
            analizar_productos()
        case "8":
            analizar_dias()
        case "9":
            analizar_metodos_pago()
        case "0":
            print("\n Gracias por usar el Chatbot. ¡Hasta pronto!")
            break
        case _:
            print("\n Opción no válida. Intenta de nuevo.")

    input("\nPresiona ENTER para volver al menú principal...")