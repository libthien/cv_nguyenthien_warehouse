import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# Set page config
st.set_page_config(
    page_title="Smart Warehouse Dashboard",
    page_icon="📦",
    layout="wide",
)

# Custom CSS for aesthetics
st.markdown("""
<style>
    /* Main container styling */
    .main {
        background-color: #f8fafc;
    }
    
    /* Gradient Header */
    .header-container {
        background: linear-gradient(135deg, #2563eb 0%, #10b981 100%);
        padding: 3rem 2rem;
        border-radius: 0 0 2rem 2rem;
        color: white;
        margin-bottom: 2rem;
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    .header-title {
        font-size: 2.5rem;
        font-weight: 800;
        margin-bottom: 0.5rem;
    }
    
    .header-subtitle {
        font-size: 1.1rem;
        opacity: 0.9;
    }
    
    /* Metric Card Styling */
    .metric-card {
        background: white;
        padding: 1.5rem;
        border-radius: 1rem;
        border: 1px solid #e2e8f0;
        box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.05);
        transition: transform 0.2s;
    }
    
    .metric-card:hover {
        transform: translateY(-5px);
        box-shadow: 0 10px 15px -3px rgba(0, 0, 0, 0.1);
    }
    
    .metric-label {
        color: #64748b;
        font-size: 0.875rem;
        font-weight: 500;
        margin-bottom: 0.5rem;
    }
    
    .metric-value {
        color: #1e293b;
        font-size: 1.5rem;
        font-weight: 700;
    }
    
    .metric-trend {
        font-size: 0.875rem;
        font-weight: 600;
        margin-top: 0.5rem;
    }
    
    .trend-up {
        color: #10b981;
    }
    
    .trend-down {
        color: #f43f5e;
    }
    
    /* Sidebar info box */
    .info-box {
        background: white;
        padding: 1.5rem;
        border-radius: 0.75rem;
        border: 1px solid #e2e8f0;
        margin-bottom: 1rem;
    }
    
    .info-title {
        font-size: 1rem;
        font-weight: 600;
        color: #334155;
        margin-bottom: 1rem;
    }
</style>
""", unsafe_allow_html=True)

# App Header
st.markdown("""
<div class="header-container">
    <div class="header-title">📦 Bảng Điều Khiển Kho Hàng Thông Minh</div>
    <div class="header-subtitle">Quản lý tồn kho tối ưu • Phân tích dữ liệu thời gian thực • Đề xuất hành động thông minh</div>
</div>
""", unsafe_allow_html=True)

# Mock Data
metrics = [
    {"label": "Tổng số SKU", "value": "1,245", "change": "+12%", "trend": "up"},
    {"label": "Tổng lượng tiêu thụ", "value": "45,230", "change": "+8%", "trend": "up"},
    {"label": "TG giao hàng TB", "value": "7.5 ngày", "change": "-2%", "trend": "down"},
    {"label": "Vòng quay tồn kho", "value": "3.2x", "change": "+5%", "trend": "up"},
]

consumption_data = pd.DataFrame({
    'date': ['Jan 1', 'Jan 2', 'Jan 3', 'Jan 4', 'Jan 5', 'Jan 6', 'Jan 7'],
    'consumption': [2400, 2210, 2290, 2000, 2181, 2500, 2100],
    'stock': [2210, 2290, 2000, 2181, 2500, 2100, 2500]
})

category_data = pd.DataFrame({
    'name': ['Electronics', 'Accessories', 'Hardware', 'Software', 'Other'],
    'value': [420, 310, 260, 155, 100]
})

stock_data = [
    {'sku': 'SKU-001', 'category': 'Electronics', 'stock': 45, 'minStock': 50, 'maxStock': 200, 'status': 'low'},
    {'sku': 'SKU-002', 'category': 'Accessories', 'stock': 150, 'minStock': 30, 'maxStock': 200, 'status': 'normal'},
    {'sku': 'SKU-003', 'category': 'Hardware', 'stock': 185, 'minStock': 40, 'maxStock': 200, 'status': 'high'},
    {'sku': 'SKU-004', 'category': 'Electronics', 'stock': 35, 'minStock': 60, 'maxStock': 200, 'status': 'low'},
    {'sku': 'SKU-005', 'category': 'Software', 'stock': 120, 'minStock': 20, 'maxStock': 200, 'status': 'normal'},
    {'sku': 'SKU-006', 'category': 'Accessories', 'stock': 195, 'minStock': 50, 'maxStock': 200, 'status': 'high'},
    {'sku': 'SKU-007', 'category': 'Hardware', 'stock': 75, 'minStock': 80, 'maxStock': 200, 'status': 'low'},
    {'sku': 'SKU-008', 'category': 'Electronics', 'stock': 160, 'minStock': 50, 'maxStock': 200, 'status': 'normal'},
]

# Metrics Grid
cols = st.columns(4)
for i, metric in enumerate(metrics):
    with cols[i]:
        trend_class = "trend-up" if metric["trend"] == "up" else "trend-down"
        trend_icon = "↑" if metric["trend"] == "up" else "↓"
        st.markdown(f"""
        <div class="metric-card">
            <div class="metric-label">{metric['label']}</div>
            <div class="metric-value">{metric['value']}</div>
            <div class="metric-trend {trend_class}">{trend_icon} {metric['change']}</div>
        </div>
        """, unsafe_allow_html=True)

st.write("") # Spacer

# Tabs
tab1, tab2, tab3, tab4 = st.tabs(["📊 Tổng Quan", "📦 Phân Tích Tồn Kho", "⚠️ Cảnh Báo", "💡 Đề Xuất"])

with tab1:
    col_chart, col_stats = st.columns([2, 1])
    
    with col_chart:
        # Line Chart
        fig_line = px.line(consumption_data, x='date', y=['consumption', 'stock'], 
                          title="📈 Xu Hướng Tiêu Thụ & Tồn Kho",
                          labels={'value': 'Số lượng', 'date': 'Ngày', 'variable': 'Chỉ số'},
                          color_discrete_map={'consumption': '#2563eb', 'stock': '#10b981'})
        fig_line.update_layout(
            hovermode="x unified",
            plot_bgcolor="rgba(0,0,0,0)",
            paper_bgcolor="rgba(0,0,0,0)",
            margin=dict(l=0, r=0, t=40, b=0),
            legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
        )
        st.plotly_chart(fig_line, use_container_width=True)
        
        # Pie Chart
        fig_pie = px.pie(category_data, values='value', names='name', 
                         title="📁 Phân Phối SKU Theo Danh Mục",
                         color_discrete_sequence=px.colors.qualitative.Safe)
        fig_pie.update_traces(textposition='inside', textinfo='percent+label')
        fig_pie.update_layout(
            margin=dict(l=0, r=0, t=40, b=0),
            legend=dict(orientation="h", yanchor="bottom", y=-0.1, xanchor="center", x=0.5)
        )
        st.plotly_chart(fig_pie, use_container_width=True)

    with col_stats:
        st.markdown("""
        <div class="info-box">
            <div class="info-title">📊 Thông Tin Chi Tiết</div>
            <p style='font-size: 0.8rem; color: #64748b; margin-bottom: 0.2rem;'>Dữ liệu cập nhật</p>
            <p style='font-weight: 600; margin-bottom: 1rem;'>21/01/2026</p>
            <p style='font-size: 0.8rem; color: #64748b; margin-bottom: 0.2rem;'>Top 3 danh mục</p>
            <ul style='font-size: 0.9rem; color: #334155; margin-left: 1.2rem;'>
                <li>Electronics: 12,450</li>
                <li>Accessories: 8,320</li>
                <li>Hardware: 6,180</li>
            </ul>
            <p style='font-size: 0.8rem; color: #64748b; margin-bottom: 0.2rem; margin-top: 1rem;'>Nhà cung cấp</p>
            <p style='font-weight: 600;'>42 suppliers</p>
        </div>
        """, unsafe_allow_html=True)
        
        st.markdown("""
        <div class="info-box">
            <div class="info-title">🎯 Tóm Tắt Trạng Thái</div>
            <div style='background: #eff6ff; border: 1px solid #bfdbfe; padding: 0.75rem; border-radius: 0.5rem; display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
                <span style='color: #1d4ed8; font-weight: 500;'>Bình thường</span>
                <span style='color: #2563eb; font-weight: 700;'>856</span>
            </div>
            <div style='background: #fff7ed; border: 1px solid #fed7aa; padding: 0.75rem; border-radius: 0.5rem; display: flex; justify-content: space-between; margin-bottom: 0.5rem;'>
                <span style='color: #c2410c; font-weight: 500;'>Thấp</span>
                <span style='color: #ea580c; font-weight: 700;'>23</span>
            </div>
            <div style='background: #f0fdf4; border: 1px solid #bbf7d0; padding: 0.75rem; border-radius: 0.5rem; display: flex; justify-content: space-between;'>
                <span style='color: #15803d; font-weight: 500;'>Cao</span>
                <span style='color: #16a34a; font-weight: 700;'>366</span>
            </div>
        </div>
        """, unsafe_allow_html=True)

with tab2:
    st.subheader("Bảng Chi Tiết Tồn Kho")
    
    # Process data for display
    df_stock = pd.DataFrame(stock_data)
    
    # Status formatting
    def format_status(status):
        if status == 'low': return '📉 Thấp'
        if status == 'normal': return '✅ Bình thường'
        if status == 'high': return '📈 Cao'
        return status

    df_stock['status'] = df_stock['status'].apply(format_status)
    df_stock['min_max'] = df_stock.apply(lambda x: f"{x['minStock']} - {x['maxStock']}", axis=1)
    
    # Calculate percentage
    df_stock['percentage'] = ((df_stock['stock'] - df_stock['minStock']) / (df_stock['maxStock'] - df_stock['minStock']) * 100).clip(0, 100).round(0).astype(int)
    
    # Display table
    st.dataframe(
        df_stock[['sku', 'category', 'stock', 'min_max', 'status', 'percentage']],
        column_config={
            "sku": "SKU",
            "category": "Danh mục",
            "stock": "Tồn kho",
            "min_max": "Min - Max",
            "status": "Trạng thái",
            "percentage": st.column_config.ProgressColumn(
                "Tỷ lệ",
                help="Tỷ lệ tồn kho so với giới hạn",
                format="%d%%",
                min_value=0,
                max_value=100,
            ),
        },
        use_container_width=True,
        hide_index=True
    )

with tab3:
    st.markdown("### ⚠️ Danh Sách Cảnh Báo")
    
    warnings = [
        {"type": "error", "title": "⚠️ TỒN KHO THẤP", "message": "Có 23 SKU dưới mức tồn kho tối thiểu", "count": 23},
        {"type": "info", "title": "⏳ THỜI GIAN GIAO HÀNG DÀI", "message": "Có 15 SKU có thời gian giao hàng > 15 ngày", "count": 15},
        {"type": "success", "title": "📦 TỒN KHO CAO", "message": "Có 34 SKU vượt 90% dung lượng tối đa", "count": 34},
    ]
    
    for w in warnings:
        if w['type'] == 'error':
            st.error(f"**{w['title']}**\n\n{w['message']} ({w['count']})")
        elif w['type'] == 'success':
            st.success(f"**{w['title']}**\n\n{w['message']} ({w['count']})")
        else:
            st.info(f"**{w['title']}**\n\n{w['message']} ({w['count']})")

with tab4:
    st.markdown("### 💡 Đề Xuất Hành Động")
    
    st.info("""
    **Ưu tiên cao: Bổ sung 23 SKU thấp**
    Các sản phẩm này đang dưới mức an toàn.
    """)
    
    st.warning("""
    **Kiểm tra nhà cung cấp**
    15 SKU có thời gian giao hàng dài, xem xét thay đổi nhà cung cấp.
    """)
    
    st.success("""
    **Tối ưu hóa tồn kho cao**
    Xem xét giảm đơn đặt hàng cho 34 SKU có tồn kho cao.
    """)
