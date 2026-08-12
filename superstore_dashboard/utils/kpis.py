import pandas as pd


def calc_kpis(df: pd.DataFrame) -> dict:
    total_sales = df["Sales"].sum()
    total_profit = df["Profit"].sum()
    total_orders = df["Order ID"].nunique()
    total_customers = df["Customer ID"].nunique()
    total_quantity = df["Quantity"].sum()
    profit_margin = total_profit / total_sales * 100 if total_sales else 0.0
    avg_order_value = total_sales / total_orders if total_orders else 0.0
    return {
        "total_sales": total_sales,
        "total_profit": total_profit,
        "total_orders": total_orders,
        "total_customers": total_customers,
        "total_quantity": total_quantity,
        "profit_margin": profit_margin,
        "avg_order_value": avg_order_value,
    }


def top_bottom_summary(df: pd.DataFrame) -> dict:
    return {
        "best_region_sales": df.groupby("Region")["Sales"].sum().idxmax() if not df.empty else None,
        "best_category_sales": df.groupby("Category")["Sales"].sum().idxmax() if not df.empty else None,
        "highest_sales_month": df.groupby(df["Order Date"].dt.to_period("M"))["Sales"].sum().idxmax().strftime("%Y-%m") if not df.empty else None,
        "highest_profit_month": df.groupby(df["Order Date"].dt.to_period("M"))["Profit"].sum().idxmax().strftime("%Y-%m") if not df.empty else None,
    }
