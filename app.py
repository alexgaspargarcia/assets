import dash
from dash import dcc, html, dash_table
import pandas as pd
import plotly.express as px

# Datos
data = [
    ["Computadora de Escritorio", "Dell", "Optiplex 3000 SFF", "1R2T0R3"],
    ["Computadora de Escritorio", "Dell", "Optiplex 3000 SFF", "4R2T0R3"],
    ["Switch", "CISCO", "SG350-52P", "DNI24130QYF"],
    ["Monitor", "Dell", "E2222HS", "19C48L3"],
    # ... agrega el resto aquí ...
]

df = pd.DataFrame(data, columns=["Tipo de Equipo", "Marca", "Modelo", "Serie"])

# App Dash
app = dash.Dash(__name__)
app.title = "Dashboard de Inventario"

# Layout
app.layout = html.Div([
    html.H1("📊 Dashboard de Inventario de Equipos", style={"textAlign": "center"}),

    html.Div([
        html.Label("Filtrar por Tipo de Equipo"),
        dcc.Dropdown(
            options=[{"label": tipo, "value": tipo} for tipo in df["Tipo de Equipo"].unique()],
            id="tipo-dropdown",
            multi=True
        ),
    ], style={"width": "30%", "display": "inline-block"}),

    dcc.Graph(id="grafico-barra"),

    dash_table.DataTable(
        id="tabla-equipos",
        columns=[{"name": col, "id": col} for col in df.columns],
        data=df.to_dict("records"),
        page_size=10,
        style_table={"overflowX": "auto"},
        style_cell={"textAlign": "left"},
    )
])

# Callbacks
@app.callback(
    [dash.dependencies.Output("grafico-barra", "figure"),
     dash.dependencies.Output("tabla-equipos", "data")],
    [dash.dependencies.Input("tipo-dropdown", "value")]
)
def actualizar_dashboard(tipo_seleccionado):
    if tipo_seleccionado:
        df_filtrado = df[df["Tipo de Equipo"].isin(tipo_seleccionado)]
    else:
        df_filtrado = df

    fig = px.bar(
        df_filtrado["Tipo de Equipo"].value_counts().reset_index(),
        x="index", y="Tipo de Equipo",
        labels={"index": "Tipo de Equipo", "Tipo de Equipo": "Cantidad"},
        title="Cantidad por Tipo de Equipo"
    )

    return fig, df_filtrado.to_dict("records")

# Ejecutar
if __name__ == "__main__":
    import os
port = int(os.environ.get("PORT", 8050))
app.run(debug=True, host="0.0.0.0", port=port)

