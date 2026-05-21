import pandas as pd
import dash
from dash import dcc, html
from dash.dependencies import Input, Output
import plotly.express as px

# Load dataset
df = pd.read_csv("pizza_sales.csv")

# Fix date format
df["order_date"] = pd.to_datetime(df["order_date"], dayfirst=True)

# Extract day and month
df["day"] = df["order_date"].dt.day_name()
df["month"] = df["order_date"].dt.month_name()

# KPI calculations
total_revenue = df["total_price"].sum()
total_orders = df["order_id"].nunique()
total_pizzas = df["quantity"].sum()

avg_order_value = total_revenue / total_orders
avg_pizzas_per_order = total_pizzas / total_orders

# Create Dash app
app = dash.Dash(__name__)

app.layout = html.Div([

html.H1("Pizza Sales Dashboard", style={"textAlign":"center"}),

# Dropdown filter
dcc.Dropdown(
    id="category_filter",
    options=[{"label":i,"value":i} for i in df["pizza_category"].unique()],
    multi=True,
    placeholder="Filter by Pizza Category"
),

html.Br(),

# KPI Cards
html.Div([

html.Div([
html.H4("Total Revenue"),
html.H2(f"${total_revenue:,.0f}")
]),

html.Div([
html.H4("Average Order Value"),
html.H2(f"${avg_order_value:,.2f}")
]),

html.Div([
html.H4("Total Pizzas Sold"),
html.H2(total_pizzas)
]),

html.Div([
html.H4("Total Orders"),
html.H2(total_orders)
]),

html.Div([
html.H4("Avg Pizzas / Order"),
html.H2(round(avg_pizzas_per_order,2))
])

], style={"display":"flex","justifyContent":"space-around"}),

html.Br(),

# Charts
dcc.Graph(id="daily_orders"),
dcc.Graph(id="monthly_orders"),
dcc.Graph(id="category_sales"),
dcc.Graph(id="size_sales"),
dcc.Graph(id="category_funnel"),
dcc.Graph(id="top5"),
dcc.Graph(id="bottom5")

])

# Callback
@app.callback(
[
Output("daily_orders","figure"),
Output("monthly_orders","figure"),
Output("category_sales","figure"),
Output("size_sales","figure"),
Output("category_funnel","figure"),
Output("top5","figure"),
Output("bottom5","figure")
],
Input("category_filter","value")
)

def update_dashboard(category):

    dff = df.copy()

    if category:
        dff = dff[dff["pizza_category"].isin(category)]

    # Daily Orders
    daily = dff.groupby("day")["order_id"].nunique().reset_index()

    fig_daily = px.bar(
        daily,
        x="day",
        y="order_id",
        title="Daily Trend for Total Orders"
    )

    # Monthly Orders
    monthly = dff.groupby("month")["order_id"].nunique().reset_index()

    fig_month = px.line(
        monthly,
        x="month",
        y="order_id",
        title="Monthly Trend for Total Orders"
    )

    # Sales by Category
    cat_sales = dff.groupby("pizza_category")["total_price"].sum().reset_index()

    fig_cat = px.pie(
        cat_sales,
        names="pizza_category",
        values="total_price",
        title="Percentage of Sales by Pizza Category"
    )

    # Sales by Size
    size_sales = dff.groupby("pizza_size")["total_price"].sum().reset_index()

    fig_size = px.pie(
        size_sales,
        names="pizza_size",
        values="total_price",
        title="Percentage of Sales by Pizza Size"
    )

    # Funnel chart
    cat_qty = dff.groupby("pizza_category")["quantity"].sum().reset_index()

    fig_funnel = px.funnel(
        cat_qty,
        x="quantity",
        y="pizza_category",
        title="Total Pizzas Sold by Pizza Category"
    )

    # Top 5 pizzas
    top5 = dff.groupby("pizza_name").agg({
        "total_price":"sum",
        "quantity":"sum",
        "order_id":"nunique"
    }).reset_index()

    top5 = top5.sort_values("total_price",ascending=False).head(5)

    top5_melt = top5.melt(
        id_vars="pizza_name",
        value_vars=["total_price","quantity","order_id"],
        var_name="Metric",
        value_name="Value"
    )

    fig_top5 = px.bar(
        top5_melt,
        x="pizza_name",
        y="Value",
        color="Metric",
        barmode="group",
        title="Top 5 Best Sellers by Revenue, Quantity, Orders"
    )

    # Bottom 5 pizzas
    bottom5 = dff.groupby("pizza_name").agg({
        "total_price":"sum",
        "quantity":"sum",
        "order_id":"nunique"
    }).reset_index()

    bottom5 = bottom5.sort_values("total_price").head(5)

    bottom5_melt = bottom5.melt(
        id_vars="pizza_name",
        value_vars=["total_price","quantity","order_id"],
        var_name="Metric",
        value_name="Value"
    )

    fig_bottom5 = px.bar(
        bottom5_melt,
        x="pizza_name",
        y="Value",
        color="Metric",
        barmode="group",
        title="Bottom 5 Worst Sellers by Revenue, Quantity, Orders"
    )

    return fig_daily, fig_month, fig_cat, fig_size, fig_funnel, fig_top5, fig_bottom5


if __name__ == "__main__":
    app.run(debug=True)