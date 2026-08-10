import pandas as pd
import plotly.express as px
from dash import Dash,dcc,html,Input,Output

df=pd.read_csv("spacex.csv")
df["Date"]=pd.to_datetime(df["Date"]); df["Year"]=df["Date"].dt.year

app=Dash(__name__)
app.title="SpaceX Falcon 9 Landing Dashboard"
app.layout=html.Div([
    html.H1("SpaceX Falcon 9 Landing Success Dashboard"),
    html.Label("Launch Site"),
    dcc.Dropdown(
        id="site",
        options=[{"label":"All Sites","value":"ALL"}]+
        [{"label":x,"value":x} for x in sorted(df.LaunchSite.dropna().unique())],
        value="ALL",clearable=False),
    html.Br(),
    html.Label("Statistic"),
    dcc.Dropdown(id="stat",options=[
        {"label":"Yearly Launches","value":"launches"},
        {"label":"Yearly Success Rate","value":"success"}],
        value="launches",clearable=False),
    dcc.Graph(id="output-graph")
])
@app.callback(Output("output-graph","figure"),Input("site","value"),Input("stat","value"))
def update_graph(site,stat):
    d=df if site=="ALL" else df[df.LaunchSite==site]
    y=d.groupby("Year").agg(Launches=("Class","size"),Success_Rate=("Class","mean")).reset_index()
    y["Success_Rate"]*=100
    if stat=="launches":
        return px.line(y,x="Year",y="Launches",markers=True,title="Yearly Falcon 9 Launches")
    return px.line(y,x="Year",y="Success_Rate",markers=True,title="Yearly Landing Success Rate (%)")
if __name__=="__main__":
    app.run(debug=True)
