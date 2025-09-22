# 🔬 CORD-19 Research Explorer

A comprehensive data analysis and visualization project exploring COVID-19 research papers from the CORD-19 dataset. This project demonstrates fundamental data science skills including data loading, cleaning, analysis, visualization, and interactive web application development.

## 📋 Project Overview

This assignment guides you through analyzing the CORD-19 research dataset and creating an interactive Streamlit application to display findings. The project focuses on fundamental data analysis skills appropriate for beginners while providing a solid foundation in data science workflows.

### 🎯 Learning Objectives

By completing this project, you will learn to:
- Practice loading and exploring real-world datasets
- Learn basic data cleaning techniques
- Create meaningful visualizations
- Build interactive web applications
- Present data insights effectively

## 📊 Dataset Information

We work with the `metadata.csv` file from the CORD-19 dataset, which contains information about COVID-19 research papers including:
- Paper titles and abstracts
- Publication dates
- Authors and journals
- Source information

**Dataset Source:** [CORD-19 Research Challenge on Kaggle](https://www.kaggle.com/allen-institute-for-ai/CORD-19-research-challenge)

## 🛠️ Required Tools

- **Python 3.7+**
- **pandas** - Data manipulation and analysis
- **matplotlib/seaborn** - Data visualization
- **streamlit** - Web application framework
- **plotly** - Interactive visualizations
- **wordcloud** - Word cloud generation
- **Jupyter Notebook** - Data exploration (optional)

## 📁 Project Structure

```
Python_Framework_Assignment/
├── app/
│   └── app.py                 # Streamlit web application
├── data/
│   ├── metadata.csv          # Raw CORD-19 metadata
│   └── clean_metadata.csv    # Cleaned dataset
├── notebooks/
│   └── exploration.ipynb      # Jupyter notebook for analysis
├── src/
│   └── cleaning.py           # Data cleaning functions
├── requirements.txt           # Python dependencies
└── README.md                # Project documentation
```

## 🚀 Getting Started

### 1. Installation

Install the required packages:

```bash
pip install pandas matplotlib seaborn streamlit plotly wordcloud jupyter
```

Or install from requirements.txt:

```bash
pip install -r requirements.txt
```

### 2. Data Preparation

The project includes data cleaning functionality in `src/cleaning.py`. Run the cleaning script to prepare the data:

```bash
python src/cleaning.py
```

This will create a cleaned version of the dataset at `data/clean_metadata.csv`.

### 3. Data Exploration

Open the Jupyter notebook to explore the data:

```bash
jupyter notebook notebooks/exploration.ipynb
```

The notebook provides a step-by-step guide through:
- Data loading and basic exploration
- Data cleaning and preparation
- Analysis and visualization
- Summary of findings

### 4. Run the Streamlit App

Launch the interactive web application:

```bash
streamlit run app/app.py
```

The app will open in your browser at `http://localhost:8501`.

## 📈 Features

### Jupyter Notebook Analysis
- **Data Loading**: Load and examine the CORD-19 metadata
- **Data Cleaning**: Handle missing values and data quality issues
- **Exploratory Analysis**: Basic statistics and data structure examination
- **Visualizations**: 
  - Publications by year
  - Top journals analysis
  - Source distribution
  - Word clouds
  - Abstract length distribution

### Streamlit Web Application
- **Interactive Filters**: Year range, sources, journals, abstract length
- **Multiple Tabs**:
  - 📊 Overview: Dataset summary and key metrics
  - 📈 Trends: Publication trends over time
  - 📚 Journals: Journal analysis and rankings
  - ☁️ Word Analysis: Word clouds and text analysis
  - 🔍 Papers: Individual paper exploration with search
- **Interactive Visualizations**: Plotly charts with zoom, pan, and hover
- **Data Export**: Download filtered datasets as CSV

## 🔍 Key Findings

The analysis reveals several interesting patterns in COVID-19 research:

1. **Publication Trends**: Significant increase in COVID-19 research papers during 2020-2021
2. **Journal Distribution**: Concentration of papers in top-tier medical and scientific journals
3. **Source Diversity**: Papers from multiple sources including preprint servers and peer-reviewed journals
4. **Content Analysis**: Common themes in paper titles and abstract lengths

## 🎨 Visualizations

The project includes various visualization types:
- **Bar Charts**: Publication counts by year and journal
- **Pie Charts**: Source distribution
- **Word Clouds**: Most common terms in paper titles
- **Histograms**: Abstract length distribution
- **Interactive Plots**: Hover details and filtering

## 🛠️ Technical Implementation

### Data Cleaning Process
1. **Column Standardization**: Normalize column names and types
2. **Date Parsing**: Convert publication dates to datetime format
3. **Missing Value Handling**: Fill missing values and remove incomplete records
4. **Deduplication**: Remove duplicate papers
5. **Feature Engineering**: Create new columns like year and word counts

### Streamlit App Architecture
- **Caching**: Efficient data loading with `@st.cache_data`
- **State Management**: Interactive filters and selections
- **Responsive Design**: Wide layout with sidebar controls
- **Modular Structure**: Separate tabs for different analysis types

## 📚 Educational Value

This project is designed to teach:
- **Data Science Workflow**: From raw data to insights
- **Python Libraries**: pandas, matplotlib, seaborn, streamlit
- **Data Visualization**: Static and interactive charts
- **Web Development**: Building data-driven applications
- **Best Practices**: Code organization, documentation, and user experience

## 🎯 Target Audience

Perfect for:
- **Beginners** learning data science fundamentals
- **Students** working on data analysis assignments
- **Researchers** exploring COVID-19 literature
- **Educators** teaching data science concepts

## 🚀 Future Enhancements

Potential improvements:
- **Advanced Analytics**: Topic modeling, sentiment analysis
- **Machine Learning**: Paper recommendation system
- **Database Integration**: Store and query large datasets
- **API Development**: RESTful API for data access
- **Collaborative Features**: User annotations and sharing

## 📄 License

This project is for educational purposes. The CORD-19 dataset is provided by the Allen Institute for AI under the terms specified in the original dataset license.

## 🤝 Contributing

This is an educational project. For learning purposes, you can:
- Fork the repository
- Experiment with different visualizations
- Add new analysis features
- Improve the user interface

## 📞 Support

For questions or issues:
- Check the Jupyter notebook for detailed explanations
- Review the code comments for implementation details
- Consult the Streamlit documentation for app customization

---

**🔬 CORD-19 Research Explorer** - Built with ❤️ for learning data science

*This project demonstrates the power of combining data analysis, visualization, and web development to create meaningful insights from scientific literature.*
