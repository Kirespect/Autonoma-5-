# Proyecto de anonimización de datos

Ejemplo académico con diez registros completamente ficticios.

## Archivos
- `anonimizar.py`: código Python comentado.
- `datos_ejemplo.csv`: registros sintéticos de entrada.
- `datos_anonimizados.csv`: archivo generado por el programa.

## Ejecución
Con Python 3.9 o superior, ejecutar `python anonimizar.py`.

El programa elimina nombre y correo, agrupa edades en rangos de diez años, generaliza la ciudad a una región y conserva grupos con al menos k=2 registros.

**Nota:** el k-anonimato reduce ciertos riesgos, pero no garantiza que sea imposible reidentificar a una persona.
