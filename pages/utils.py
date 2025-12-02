import matplotlib.pyplot as plt
import seaborn as sns 
import pandas as pd
import io
import base64

def create_dashboard(file_path):
    df = pd.read_csv(file_path)

    total_volume = df['Sales_Volume'].sum()

    average_price = df['Sales_Price'].mean()

    df['Revenue'] = (df['Sales_Price'] * df['Sales_Volume'])

    total_revenue = df['Revenue'].sum()

    # CHART - Sales Trendover Time
    plt.figure(figsize = (10, 6))
    yearly_sales = df.groupby('Year')['Sales_Volume'].sum().reset_index()
    sns.lineplot(data = yearly_sales, x = 'Year', y = 'Sales_Volume', marker = 'o', color = 'blue')
    plt.title('Sales Trend over Time')
    plt.grid(True, linestyle = '--', alpha = 0.6)

    # covert to Base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format= 'png', bbox_inches = 'tight')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    chart_sales_trend = base64.b64encode(image_png).decode('utf-8')
    plt.close()

    # CHART - 2 - Best Selling Models
    plt.figure(figsize=(10, 6))
    model_sales = df.groupby('Model')['Sales_Volume'].sum().sort_values(ascending=False).reset_index()
    sns.barplot(x='Sales_Volume', y='Model', data=model_sales, palette='viridis')
    plt.title('Total Sales Volume by Model')
    
    # Convert to Base64
    buffer = io.BytesIO()
    plt.savefig(buffer, format='png', bbox_inches='tight')
    buffer.seek(0)
    image_png = buffer.getvalue()
    buffer.close()
    chart_bar = base64.b64encode(image_png).decode('utf-8')
    plt.close()

    context = {
        'total_volume': f"{total_volume:,.0f}",  # Format: 1,234
        'avg_price': f"${average_price:,.2f}",       # Format: $1,234.00
        'total_revenue': f"${total_revenue:,.0f}",
        'chart_trend': chart_sales_trend,
        'chart_bar': chart_bar,
        'table_data': df.head(10).to_html(classes='table table-striped', index=False)
    }
    
    return context

