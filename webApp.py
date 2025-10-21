import pandas as pd
import plotly.express as px
import dash
from dash import Dash, dcc, html, Input, Output

app = Dash(__name__)

df = pd.read_csv("Students Social Media Addiction.csv")
#cleaning and transforming data
df = df[['Age','Avg_Daily_Usage_Hours','Country']]
df.loc[df['Country']=='UK','Country']='United Kingdom'
df.loc[df['Country']=='USA','Country']='United States'
# In the dataset, only UK and USA are abbreviated while all other country names aren't
# I changed it to make sure all country names are in the same format
app.layout = html.Div([
    html.H1("Interactive Web Application Dashboard",style={'text-align': 'center',
                                                           'font-family': 'Arial, Helvetica, sans-serif'}),
    html.Br(),
    dcc.Input(id="country_input",value = '', type="text", placeholder="Enter Country Name, e.g United States, United Kingdom, etc",style = {'margin-left':'25%',
                                                                                                            'width':'50%'}),
    dcc.Graph(
        id="Graph"
    )
])

@app.callback(
    Output('Graph', 'figure'),
    Input('country_input', 'value'))
def update_bar_chart(country_name):
    dff = df.copy()
    country_name = country_name.lower()
    country_name = country_name.title()
    dff = dff[dff['Country'] == country_name]
    df_bar = dff.groupby('Age')['Avg_Daily_Usage_Hours'].mean()
    fig = px.bar(df_bar,title = "Social media usage hours for students in "+country_name)
    return fig

if __name__ == '__main__':
    app.run(debug=True)