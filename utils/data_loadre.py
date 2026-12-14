
import pandas as pd
from pathlib import Path


def load_data():
    columns = [
        "plot_name",
        "metric",
        "value_prefix",
        "value_suffix",
        "timestamp",
        "value",
        "archivo"
    ]

    # Buscar todos los archivos CSV dentro de data
    data_folder = Path(__file__).resolve().parent.parent / "data"
    csv_files = list(data_folder.glob("*.csv"))

    if not csv_files:
        return pd.DataFrame(columns=columns)

    all_data = []

    for file in csv_files:
        try:
            df = pd.read_csv(file)
            if file == csv_files[0]:
                print("ARCHIVO:", file.name)
                print("COLUMNAS:", df.columns.tolist())
                print("PRIMERAS FILAS:")
                print(df.head(2).to_string())

            metadata_columns = [
                "Plot name",
                "metric (sf_metric)",
                "Value Prefix",
                "Value Suffix"
            ]

            required_columns = [
                "Plot name",
                "metric (sf_metric)"
            ]

            if not all(col in df.columns for col in required_columns):
                print(f"Formato no compatible: {file.name}")
                continue

            time_columns = [
                col for col in df.columns
                if col not in metadata_columns
            ]

            if not time_columns:
                continue

            df = df.melt(
                id_vars=[
                    col for col in metadata_columns
                    if col in df.columns
                ],
                value_vars=time_columns,
                var_name="timestamp",
                value_name="value"
            )

            df = df.rename(columns={
                "Plot name": "plot_name",
                "metric (sf_metric)": "metric",
                "Value Prefix": "value_prefix",
                "Value Suffix": "value_suffix"
            })

            df["timestamp"] = (
                df["timestamp"]
                .astype(str)
                .str.strip()
                .str.replace(
                    r" \(hora estándar de Colombia\)$",
                    "",
                    regex=True
                )
            )

            df["timestamp"] = pd.to_datetime(
                df["timestamp"],
                format="%a %b %d %Y %H:%M:%S GMT%z",
                errors="coerce",
                utc=True
            )

            print("Archivo:", file.name)
            print("Fechas válidas:", df["timestamp"].notna().sum())
            print("Valores válidos:", pd.to_numeric(df["value"], errors="coerce").notna().sum())

            df["value"] = pd.to_numeric(
                df["value"],
                errors="coerce"
            )

            df["archivo"] = file.name

            df = df.dropna(subset=["timestamp", "value"])

            for col in columns:
                if col not in df.columns:
                    df[col] = None

            all_data.append(df[columns])

        except Exception as error:
            print(f"Error al procesar {file.name}: {error}")

    if not all_data:
        return pd.DataFrame(columns=columns)

    return pd.concat(all_data, ignore_index=True)
