
import os
from pathlib import Path
import pandas as pd


def main():
    # Rutas configurables mediante variables de entorno
    input_file = Path(os.getenv("INPUT_FILE", "input/datos.csv"))
    output_dir = Path(os.getenv("OUTPUT_DIR", "output"))

    # Crear carpeta de salida
    output_dir.mkdir(parents=True, exist_ok=True)

    # Leer archivo CSV
    df = pd.read_csv(input_file)
    registros_originales = len(df)

    # Eliminar duplicados y valores faltantes
    df = df.drop_duplicates()
    df = df.dropna()

    # Calcular estadisticas de columnas numericas
    estadisticas = df.describe()

    # Guardar resultados
    df.to_csv(output_dir / "datos_limpios.csv", index=False)
    estadisticas.to_csv(output_dir / "estadisticas.csv")

    # Mostrar resumen del procesamiento
    print("Procesamiento completado correctamente")
    print(f"Registros originales: {registros_originales}")
    print(f"Registros finales: {len(df)}")
    print(f"Registros eliminados: {registros_originales - len(df)}")
    print(f"Resultados guardados en: {output_dir}")


if __name__ == "__main__":
    main()
