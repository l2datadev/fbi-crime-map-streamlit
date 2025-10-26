# 🗺️ FBI Crime Map - Interactive US County Visualization

Interactive Streamlit web application visualizing 2024 FBI crime statistics at the US county level.

**🔗 Live App:** [View Demo](https://your-app-url.streamlit.app) *(add your URL after deployment)*

![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=Streamlit&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Plotly](https://img.shields.io/badge/Plotly-239120?style=for-the-badge&logo=plotly&logoColor=white)

---

## 📊 Overview

This interactive visualization displays FBI Crime Data Explorer statistics for all 3,235+ US counties and county-equivalents. Explore crime patterns, compare states, and analyze trends across 10 different offense categories.

### Features

- 🗺️ **Interactive Choropleth Map** - Color-coded counties based on crime statistics
- 📈 **10 Crime Categories** - Violent crime, property crime, and individual offense types
- 🔍 **State Filtering** - Focus on specific states or view nationwide data
- 🎨 **Multiple Color Scales** - Choose from 8 different visualization styles
- 📊 **Summary Statistics** - Total counts, averages, and top rankings
- 💾 **Data Export** - Download filtered data as CSV
- 🔎 **County Search** - Find and explore specific counties by name

---

## 🚀 Quick Start

### Run Locally

```bash
# Clone the repository
git clone https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit.git
cd fbi-crime-map-streamlit

# Install dependencies
pip install -r requirements.txt

# Run the app
streamlit run crime_map_app.py
```

Visit `http://localhost:8501` in your browser.

---

## 📸 Screenshots

*Interactive map showing violent crime rates by county*

*State filter and crime category selector*

*Top 10 counties ranking and data export*

---

## 📊 Dataset

**Source:** FBI Crime Data Explorer (CDE) API
**Year:** 2024
**Coverage:** 3,235 US counties and equivalents
**Agencies:** Data aggregated from 13,993 law enforcement agencies

### Crime Categories

1. **Homicide** - Murder and nonnegligent manslaughter
2. **Rape** - Rape (revised definition)
3. **Robbery** - Robbery offenses
4. **Aggravated Assault** - Aggravated assault
5. **Violent Crime (Total)** - Sum of all violent crimes
6. **Burglary** - Burglary offenses
7. **Larceny-Theft** - Larceny-theft
8. **Motor Vehicle Theft** - Motor vehicle theft
9. **Property Crime (Total)** - Sum of all property crimes
10. **Arson** - Arson offenses

---

## 🛠️ Technology Stack

- **Frontend/Backend:** [Streamlit](https://streamlit.io/) 1.50.0
- **Visualization:** [Plotly Express](https://plotly.com/python/plotly-express/)
- **Data Processing:** [Pandas](https://pandas.pydata.org/) 2.3.2
- **Map Data:** Plotly GeoJSON (US Counties)

---

## 📈 Key Statistics (2024)

- **3,235** total counties/equivalents visualized
- **79.9%** have complete reporting data
- **1,073,760** total violent crime offenses nationwide
- **5,293,731** total property crime offenses nationwide

### Top 5 Counties by Violent Crime
1. Los Angeles, CA - 56,646 offenses
2. Maricopa, AZ - 21,712 offenses
3. Cook, IL - 18,731 offenses
4. Harris, TX - 18,681 offenses
5. Shelby, TN - 16,357 offenses

---

## 🎯 Use Cases

- **Law Enforcement** - Identify crime trends and allocate resources
- **Researchers** - Analyze geographic crime patterns
- **Policy Makers** - Data-driven decision making
- **Journalists** - Crime statistics for reporting
- **Students** - Educational exploration of crime data
- **General Public** - Understand crime in your area

---

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

### Ideas for Enhancement
- Add per-capita crime rates (requires population data)
- Year-over-year comparison (2020-2024)
- Demographic overlays
- Time-series animations
- Export to additional formats (PDF, Excel)

---

## 📝 License

This project is open source and available under the [MIT License](LICENSE).

The underlying FBI crime data is public domain.

---

## 🙏 Acknowledgments

- **FBI Crime Data Explorer** - Crime statistics
- **US Census Bureau** - County boundaries and FIPS codes
- **Plotly** - County GeoJSON data
- **Streamlit** - Web framework

---

## 📞 Contact

- **Issues:** [GitHub Issues](https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit/issues)
- **Discussions:** [GitHub Discussions](https://github.com/YOUR_USERNAME/fbi-crime-map-streamlit/discussions)

---

## ⭐ Show Your Support

If you find this project useful, please consider giving it a star on GitHub! ⭐

---

**Built with ❤️ using Streamlit**
