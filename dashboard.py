import dash
from dash import dcc, html, Input, Output
import pandas as pd
import plotly.express as px

# Load aggregated data
df = pd.read_csv('aggregated_sales.csv')
df['date_day'] = pd.to_datetime(df['date_day'])

app = dash.Dash(__name__)

app.layout = html.Div([
    html.H1("Sales Analytics Dashboard"),
    
    html.Div([
        html.Label("Select Category:"),
        dcc.Dropdown(
            id='category-dropdown',
            options=[{'label': cat, 'value': cat} for cat in df['category'].unique()],
            value=df['category'].unique().tolist(),
            multi=True
        ),
    ]),
    
    html.Div([
        html.Label("Select Date Range:"),
        dcc.DatePickerRange(
            id='date-picker',
            min_date_allowed=df['date_day'].min(),
            max_date_allowed=df['date_day'].max(),
            start_date=df['date_day'].min(),
            end_date=df['date_day'].max()
        ),
    ]),
    
    dcc.Graph(id='sales-line-chart'),
    dcc.Graph(id='sales-bar-chart')
])

@app.callback(
    [Output('sales-line-chart', 'figure'),
     Output('sales-bar-chart', 'figure')],
    [Input('category-dropdown', 'value'),
     Input('date-picker', 'start_date'),
     Input('date-picker', 'end_date')]
)
def update_charts(selected_categories, start_date, end_date):
    filtered_df = df[df['category'].isin(selected_categories)]
    filtered_df = filtered_df[(filtered_df['date_day'] >= start_date) & (filtered_df['date_day'] <= end_date)]
    
    # Line chart: Sales over time
    line_fig = px.line(filtered_df, x='date_day', y='sales', color='category', title='Daily Sales Trend')
    
    # Bar chart: Total sales by category
    total_sales = filtered_df.groupby('category')['sales'].sum().reset_index()
    bar_fig = px.bar(total_sales, x='category', y='sales', title='Total Sales by Category')
    
    return line_fig, bar_fig

if __name__ == '__main__':
    app.run(debug=True)