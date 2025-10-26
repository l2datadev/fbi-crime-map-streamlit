"""
crime_map_app.py

Interactive Streamlit app to visualize 2024 FBI crime data at the county level.
Displays an interactive choropleth map of US counties colored by crime statistics.
"""

import streamlit as st
import pandas as pd
import plotly.express as px
from urllib.request import urlopen
import json

# Page configuration
st.set_page_config(
    page_title="US County Crime Map 2024",
    page_icon="🗺️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for better styling
st.markdown("""
    <style>
    .main {
        padding: 0rem 1rem;
    }
    h1 {
        color: #1f77b4;
        padding-bottom: 1rem;
    }
    .stMetric {
        background-color: #f0f2f6;
        padding: 10px;
        border-radius: 5px;
    }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_crime_data():
    """Load the crime data CSV."""
    df = pd.read_csv('usa_county_crime_summary_2024.csv', dtype={'county_fips': str})
    # Ensure FIPS codes are 5 digits with leading zeros
    df['county_fips'] = df['county_fips'].str.zfill(5)
    return df

@st.cache_data
def load_geojson():
    """Load US counties GeoJSON from Plotly's built-in dataset."""
    with urlopen('https://raw.githubusercontent.com/plotly/datasets/master/geojson-counties-fips.json') as response:
        counties = json.load(response)
    return counties

def create_choropleth_map(df, offense_type, color_scale='YlOrRd'):
    """
    Create an interactive choropleth map of US counties.

    Args:
        df: DataFrame with crime data
        offense_type: Column name for the offense to visualize
        color_scale: Plotly color scale name

    Returns:
        Plotly figure object
    """
    # Load GeoJSON for county boundaries
    counties_geojson = load_geojson()

    # Filter out rows with no data
    df_filtered = df[df[offense_type].notna()].copy()

    # Create hover text with detailed information
    df_filtered['hover_text'] = (
        '<b>' + df_filtered['county_name'] + ', ' + df_filtered['state_abbr'] + '</b><br>' +
        'FIPS: ' + df_filtered['county_fips'] + '<br>' +
        offense_type.replace('_', ' ').title() + ': ' + df_filtered[offense_type].astype(str) + '<br>' +
        '<i>' + df_filtered['comments'] + '</i>'
    )

    # Create the choropleth map
    fig = px.choropleth(
        df_filtered,
        geojson=counties_geojson,
        locations='county_fips',
        color=offense_type,
        color_continuous_scale=color_scale,
        range_color=(df_filtered[offense_type].quantile(0.01), df_filtered[offense_type].quantile(0.99)),
        scope="usa",
        hover_name='county_name',
        hover_data={
            'county_fips': False,
            offense_type: ':,',
            'state_abbr': True,
            'hover_text': False
        },
        labels={offense_type: offense_type.replace('_', ' ').title()},
        title=f"{offense_type.replace('_', ' ').title()} by County (2024)"
    )

    # Update layout for better appearance
    fig.update_layout(
        margin={"r": 0, "t": 50, "l": 0, "b": 0},
        height=700,
        geo=dict(
            showlakes=True,
            lakecolor='rgb(255, 255, 255)',
        ),
        font=dict(family="Arial, sans-serif", size=12),
        hoverlabel=dict(
            bgcolor="white",
            font_size=13,
            font_family="Arial"
        )
    )

    # Update traces for better hover behavior
    fig.update_traces(
        hovertemplate='<b>%{hovertext}</b><br>' +
                      'FIPS: %{location}<br>' +
                      offense_type.replace('_', ' ').title() + ': %{z:,}<br>' +
                      '<extra></extra>',
        hovertext=df_filtered['county_name'] + ', ' + df_filtered['state_abbr']
    )

    return fig

def main():
    """Main application logic."""

    # Header
    st.title("🗺️ US County Crime Statistics Map - 2024")
    st.markdown("""
    Interactive visualization of FBI Crime Data Explorer statistics aggregated to the county level.
    Select a crime category below to explore the data across all US counties.
    """)

    # Load data
    with st.spinner("Loading crime data..."):
        df = load_crime_data()

    # Sidebar controls
    st.sidebar.header("Map Controls")

    # Offense type selector
    offense_types = {
        'homicide': 'Homicide',
        'rape': 'Rape',
        'robbery': 'Robbery',
        'aggravated_assault': 'Aggravated Assault',
        'violent_crime': 'Violent Crime (Total)',
        'burglary': 'Burglary',
        'larceny': 'Larceny-Theft',
        'motor_vehicle_theft': 'Motor Vehicle Theft',
        'property_crime': 'Property Crime (Total)',
        'arson': 'Arson'
    }

    selected_offense = st.sidebar.selectbox(
        "Select Crime Category",
        options=list(offense_types.keys()),
        format_func=lambda x: offense_types[x],
        index=4  # Default to violent_crime
    )

    # Color scale selector
    color_scales = ['YlOrRd', 'Reds', 'OrRd', 'Oranges', 'YlOrBr', 'Viridis', 'Plasma', 'Inferno']
    selected_color_scale = st.sidebar.selectbox(
        "Color Scale",
        options=color_scales,
        index=0
    )

    # State filter (optional)
    st.sidebar.markdown("---")
    all_states = ['All States'] + sorted(df['state_abbr'].unique().tolist())
    selected_state = st.sidebar.selectbox(
        "Filter by State (Optional)",
        options=all_states,
        index=0
    )

    # Filter data by state if selected
    if selected_state != 'All States':
        df_display = df[df['state_abbr'] == selected_state].copy()
    else:
        df_display = df.copy()

    # Display summary statistics
    st.markdown("---")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        total_counties = len(df_display)
        st.metric("Total Counties", f"{total_counties:,}")

    with col2:
        total_offenses = df_display[selected_offense].sum()
        st.metric(f"Total {offense_types[selected_offense]}", f"{int(total_offenses):,}")

    with col3:
        avg_offenses = df_display[selected_offense].mean()
        st.metric(f"Average per County", f"{avg_offenses:.1f}")

    with col4:
        max_county = df_display.loc[df_display[selected_offense].idxmax()]
        st.metric(
            "Highest County",
            f"{max_county['county_name']}, {max_county['state_abbr']}",
            f"{int(max_county[selected_offense]):,}"
        )

    # Create and display the map
    st.markdown("---")
    with st.spinner("Generating map..."):
        fig = create_choropleth_map(df_display, selected_offense, selected_color_scale)
        st.plotly_chart(fig, use_container_width=True)

    # Data quality information
    st.markdown("---")
    st.subheader("📊 Data Quality Summary")

    data_status = df_display['comments'].value_counts()

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("**Data Availability**")
        for status, count in data_status.items():
            st.write(f"• {status}: {count:,} counties")

    with col2:
        st.markdown("**Top 10 Counties by " + offense_types[selected_offense] + "**")
        top_counties = df_display.nlargest(10, selected_offense)[
            ['county_name', 'state_abbr', selected_offense]
        ].reset_index(drop=True)
        top_counties.index = top_counties.index + 1
        top_counties.columns = ['County', 'State', offense_types[selected_offense]]
        st.dataframe(top_counties, use_container_width=True)

    # Expandable data explorer
    st.markdown("---")
    with st.expander("🔍 Explore Raw Data"):
        st.markdown(f"Showing data for **{len(df_display):,}** counties")

        # Add search functionality
        search_term = st.text_input("Search by county name:", "")
        if search_term:
            df_search = df_display[
                df_display['county_name'].str.contains(search_term.upper(), na=False)
            ]
            st.dataframe(df_search, use_container_width=True, height=400)
        else:
            st.dataframe(df_display, use_container_width=True, height=400)

        # Download button
        csv = df_display.to_csv(index=False)
        st.download_button(
            label="📥 Download Filtered Data as CSV",
            data=csv,
            file_name=f"crime_data_{selected_state}_{selected_offense}.csv",
            mime="text/csv"
        )

    # Footer
    st.markdown("---")
    st.markdown("""
    **Data Source:** FBI Crime Data Explorer (CDE) API • **Year:** 2024
    **Note:** Data aggregated from county-level law enforcement agencies. Coverage varies by jurisdiction.
    """)

if __name__ == "__main__":
    main()
