import pandas as pd


def load_data(uploaded_files):
    columns = [
        "plot_name",
        "metric",
        "value_prefix",
        "value_suffix",
        "timestamp",
        "value",
        "archivo"
    ]

    if not uploaded_files:
        return pd.DataFrame(columns=columns)

    all_data = []

    for file in uploaded_files:
        try:
            df = pd.read_csv(file)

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

            df["timestamp"] = pd.to_datetime(
                df["timestamp"],
                errors="coerce"
            )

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
