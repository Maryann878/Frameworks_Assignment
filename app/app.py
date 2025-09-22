# app/app.py - Enhanced CORD-19 Data Explorer
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import numpy as np
from wordcloud import WordCloud, STOPWORDS
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# Page configuration
st.set_page_config(
    page_title="CORD-19 Data Explorer", 
    layout='wide',
    initial_sidebar_state='expanded'
)

# Custom CSS for better styling
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 5px solid #1f77b4;
    }
    .stTabs [data-baseweb="tab-list"] {
        gap: 2px;
    }
    .stTabs [data-baseweb="tab"] {
        height: 50px;
        padding-left: 20px;
        padding-right: 20px;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<h1 class="main-header">🔬 CORD-19 Research Explorer</h1>', unsafe_allow_html=True)
st.markdown("### Discover COVID-19 research papers through interactive visualizations and analysis")

@st.cache_data
def load_data(path='data/clean_metadata.csv'):
    """Load and cache the cleaned dataset"""
    return pd.read_csv(path, parse_dates=['publish_time'], low_memory=False)

# Load data
with st.spinner('Loading COVID-19 research data...'):
    df = load_data()

# Sidebar filters
st.sidebar.header("🔍 Filters & Controls")

# Year range filter
min_year = int(df['year'].dropna().min())
max_year = int(df['year'].dropna().max())
year_range = st.sidebar.slider(
    "📅 Select Year Range", 
    min_year, max_year, 
    (min_year, max_year),
    help="Choose the range of years to analyze"
)

# Source filter
top_sources = df['source_x'].fillna('Unknown').value_counts().head(10).index.tolist()
selected_sources = st.sidebar.multiselect(
    "🌍 Select Sources", 
    top_sources, 
    default=top_sources[:3],
    help="Choose which data sources to include"
)

# Journal filter
top_journals = df['journal'].fillna('Unknown').value_counts().head(20).index.tolist()
selected_journal = st.sidebar.selectbox(
    "📚 Select Journal", 
    ['All'] + top_journals,
    help="Filter by specific journal"
)

# Abstract length filter
abstract_length = st.sidebar.slider(
    "📝 Abstract Length (words)",
    0, int(df['abstract_word_count'].max()),
    (0, int(df['abstract_word_count'].max())),
    help="Filter papers by abstract length"
)

# Apply filters
mask = df['year'].between(year_range[0], year_range[1])
if selected_sources:
    mask &= df['source_x'].fillna('Unknown').isin(selected_sources)
if selected_journal != 'All':
    mask &= df['journal'].fillna('Unknown') == selected_journal
mask &= df['abstract_word_count'].between(abstract_length[0], abstract_length[1])

filtered = df[mask]

# Main content with tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs(["📊 Overview", "📈 Trends", "📚 Journals", "☁️ Word Analysis", "🔍 Papers"])

with tab1:
    st.header("📊 Dataset Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    
    with col1:
        st.metric("📄 Total Papers", f"{len(filtered):,}")
    
    with col2:
        st.metric("📅 Date Range", f"{filtered['year'].min()}-{filtered['year'].max()}")
    
    with col3:
        st.metric("📚 Unique Journals", f"{filtered['journal'].nunique():,}")
    
    with col4:
        st.metric("🌍 Unique Sources", f"{filtered['source_x'].nunique()}")

    # Source distribution
    st.subheader("🌍 Data Sources Distribution")
    source_counts = filtered['source_x'].value_counts().head(10)
    
    fig_pie = px.pie(
        values=source_counts.values, 
        names=source_counts.index,
        title="Distribution of Papers by Source",
        color_discrete_sequence=px.colors.qualitative.Set3
    )
    fig_pie.update_traces(textposition='inside', textinfo='percent+label')
    st.plotly_chart(fig_pie, use_container_width=True)

with tab2:
    st.header("📈 Publication Trends Over Time")
    
    # Publications by year
    year_counts = filtered['year'].value_counts().sort_index()
    
    fig_trend = px.bar(
        x=year_counts.index, 
        y=year_counts.values,
        title="Number of Papers Published Each Year",
        labels={'x': 'Year', 'y': 'Number of Papers'},
        color=year_counts.values,
        color_continuous_scale='Blues'
    )
    fig_trend.update_layout(showlegend=False)
    st.plotly_chart(fig_trend, use_container_width=True)
    
    # Monthly trends (if we have enough data)
    if len(filtered) > 100:
        filtered['month'] = filtered['publish_time'].dt.to_period('M')
        monthly_counts = filtered['month'].value_counts().sort_index()
        
        fig_monthly = px.line(
            x=monthly_counts.index.astype(str), 
            y=monthly_counts.values,
            title="Monthly Publication Trends",
            labels={'x': 'Month', 'y': 'Number of Papers'}
        )
        fig_monthly.update_xaxes(tickangle=45)
        st.plotly_chart(fig_monthly, use_container_width=True)

with tab3:
    st.header("📚 Journal Analysis")
    
    # Top journals
    top_j = filtered['journal'].value_counts().head(15)
    
    fig_journals = px.bar(
        x=top_j.values, 
        y=top_j.index,
        orientation='h',
        title="Top 15 Journals by Publication Count",
        labels={'x': 'Number of Papers', 'y': 'Journal Name'},
        color=top_j.values,
        color_continuous_scale='Viridis'
    )
    fig_journals.update_layout(height=600)
    st.plotly_chart(fig_journals, use_container_width=True)
    
    # Journal statistics
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("📊 Journal Statistics")
        st.write(f"**Total Journals:** {filtered['journal'].nunique():,}")
        st.write(f"**Most Productive Journal:** {top_j.index[0]} ({top_j.iloc[0]:,} papers)")
        st.write(f"**Average Papers per Journal:** {len(filtered) / filtered['journal'].nunique():.1f}")
    
    with col2:
        st.subheader("🏆 Top 5 Journals")
        for i, (journal, count) in enumerate(top_j.head(5).items(), 1):
            st.write(f"{i}. **{journal}**: {count:,} papers")

with tab4:
    st.header("☁️ Word Analysis")
    
    # Word cloud
    st.subheader("☁️ Word Cloud of Paper Titles")
    text = " ".join(filtered['title'].dropna().astype(str).str.lower().tolist())
    
    if text.strip():
        # Create word cloud
        wordcloud = WordCloud(
            width=800, height=400, 
            background_color='white',
            colormap='viridis',
            max_words=100,
            relative_scaling=0.5,
            random_state=42
        ).generate(text)
        
        fig_wc, ax = plt.subplots(figsize=(12, 6))
        ax.imshow(wordcloud, interpolation='bilinear')
        ax.axis('off')
        ax.set_title('Most Common Words in Paper Titles', fontsize=16, fontweight='bold')
        st.pyplot(fig_wc)
    else:
        st.write("No titles available for the selected filters.")
    
    # Abstract length distribution
    st.subheader("📏 Abstract Length Distribution")
    fig_abstract = px.histogram(
        filtered, 
        x='abstract_word_count',
        nbins=50,
        title="Distribution of Abstract Word Counts",
        labels={'abstract_word_count': 'Number of Words', 'count': 'Number of Papers'}
    )
    fig_abstract.add_vline(x=filtered['abstract_word_count'].mean(), 
                          line_dash="dash", line_color="red",
                          annotation_text=f"Mean: {filtered['abstract_word_count'].mean():.0f} words")
    st.plotly_chart(fig_abstract, use_container_width=True)

with tab5:
    st.header("🔍 Explore Individual Papers")
    
    # Search functionality
    search_term = st.text_input("🔍 Search Papers", placeholder="Enter keywords to search in titles or abstracts...")
    
    if search_term:
        search_mask = (
            filtered['title'].str.contains(search_term, case=False, na=False) |
            filtered['abstract'].str.contains(search_term, case=False, na=False)
        )
        search_results = filtered[search_mask]
        st.write(f"Found {len(search_results)} papers matching '{search_term}'")
    else:
        search_results = filtered
    
    # Display papers
    st.subheader(f"📄 Papers ({len(search_results):,} total)")
    
    # Pagination
    papers_per_page = 20
    total_pages = (len(search_results) - 1) // papers_per_page + 1
    
    if total_pages > 1:
        page = st.selectbox("📄 Page", range(1, total_pages + 1))
        start_idx = (page - 1) * papers_per_page
        end_idx = start_idx + papers_per_page
        display_results = search_results.iloc[start_idx:end_idx]
    else:
        display_results = search_results
    
    # Display each paper
    for idx, paper in display_results.iterrows():
        with st.expander(f"📄 {paper['title'][:100]}{'...' if len(paper['title']) > 100 else ''}"):
            col1, col2 = st.columns([2, 1])
            
            with col1:
                st.write(f"**Authors:** {paper['authors']}")
                st.write(f"**Journal:** {paper['journal']}")
                st.write(f"**Year:** {paper['year']}")
                st.write(f"**Source:** {paper['source_x']}")
                
            with col2:
                st.write(f"**Abstract Length:** {paper['abstract_word_count']} words")
                if paper['doi']:
                    st.write(f"**DOI:** {paper['doi']}")
            
            # Show abstract
            if pd.notna(paper['abstract']) and paper['abstract'].strip():
                st.write("**Abstract:**")
                st.write(paper['abstract'][:500] + "..." if len(paper['abstract']) > 500 else paper['abstract'])

# Download section
st.sidebar.markdown("---")
st.sidebar.header("💾 Download Data")
st.sidebar.download_button(
    label="📥 Download Filtered Data",
    data=filtered.to_csv(index=False),
    file_name=f'cord19_filtered_{year_range[0]}_{year_range[1]}.csv',
    mime='text/csv'
)

# Footer
st.markdown("---")
st.markdown("**🔬 CORD-19 Research Explorer** - Built with Streamlit | Data from Allen Institute for AI")
st.markdown("*This tool helps researchers and students explore COVID-19 research papers through interactive visualizations and analysis.*")
