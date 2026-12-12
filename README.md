# Un código postal, dos realidades de fibra

**318 códigos postales** agrupan municipios con una diferencia de al menos 50 puntos porcentuales en la cobertura de fibra hasta el hogar (FTTH). Son el 16,1 % de los 1.971 códigos compartidos de la tabla. En 34 casos, los extremos municipales son 0 % y 100 % según los datos publicados.

En la provincia de Valencia, el **46891** reúne a Bufali (20,59 %) y el Palomar (94,57 %). Si un buscador devuelve un solo resultado para ese código, puede ocultar una diferencia de casi 74 puntos. La primera pregunta útil para quien consulta la cobertura es en qué municipio se encuentra el domicilio.

## Consulta local

Descarga `index.html` y ábrelo en el navegador. Prueba **46891**, **01001** y **50687**. La consulta funciona sin conexión y no pide calle, número ni datos personales.

## Qué mide la diferencia

Para cada código postal calculamos el máximo menos el mínimo de los porcentajes municipales de hogares con FTTH. Contamos una vez cada código compartido, incluso si hay diez municipios. No ponderamos por población ni asignamos un porcentaje al código postal. Un municipio puede aparecer en varios códigos.

Los porcentajes se refieren al municipio completo. No permiten saber si hay fibra en una calle, si es posible contratarla hoy o qué operador presta servicio. Las dos fuentes corresponden a fechas diferentes.

## Reproducción del análisis

1. Guarda el [callejero agrupado](https://fibrabarata.net/datos/codigos-postales-municipios-ine-julio-2026.csv) y la [tabla de cobertura](https://fibrabarata.net/datos/municipios-ftth-y-100-mbps-2025.csv) en la misma carpeta que [cruce.py](cruce.py).
2. Ejecuta el comando con Python 3.9 o posterior. No requiere paquetes adicionales.

```sh
python3 cruce.py codigos-postales-municipios-ine-julio-2026.csv municipios-ftth-y-100-mbps-2025.csv
```

3. Compara el resultado con [las 1.971 filas de referencia](amplitudes.csv). Al importar, trata los identificadores como texto para conservar los ceros iniciales.

La unión utiliza la clave municipal de cinco cifras. El programa comprueba que las claves sean válidas, únicas en cada grupo y estén presentes en la tabla municipal. Trabaja con decimales antes de redondear. Cuando varios municipios empatan, el fichero muestra la primera clave ordenada para el mínimo y la última para el máximo. La columna final conserva todas las claves del grupo.

### Fuentes y fecha de corte

- INE, callejero del Censo Electoral de julio de 2026, agrupado por código postal. Hay 10.797 códigos, 8.132 municipios y 13.987 asociaciones.
- Ministerio para la Transformación Digital y de la Función Pública, cobertura de banda ancha a 30 de junio de 2025, hogares con FTTH por municipio.
- Cruce realizado por Fibra Barata el 12 de diciembre de 2026. Consulta la [metodología de los códigos postales compartidos](https://fibrabarata.net/estudios/codigos-postales-compartidos/).

## Resultados por umbral

| Diferencia mínima entre municipios | Códigos postales compartidos |
|---|---:|
| 10 puntos | 1.006 |
| 25 puntos | 554 |
| 50 puntos | 318 |
| 75 puntos | 238 |
| 100 puntos | 34 |

Los recuentos son acumulativos. Los 34 códigos de la última fila ya figuran en las anteriores. Para comprobar los cinco recuentos y la integridad del CSV, ejecuta `python3 pruebas.py` en la carpeta del proyecto.

### Dos formas de comprobar el resultado

- En Valencia, busca **46140**. Ademuz alcanza el 86,37 % y Puebla de San Miguel figura con el 0 % en el corte municipal utilizado.
- En Zaragoza, busca **50687**. La tabla asigna un 0 % a Isuerre y un 100 % a Lobera de Onsella. Las cifras de este ejemplo corresponden a junio de 2025 y no acreditan el servicio disponible hoy en un domicilio.
