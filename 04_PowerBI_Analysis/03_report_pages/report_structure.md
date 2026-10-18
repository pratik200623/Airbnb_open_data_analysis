# 📊 Power BI Report Structure & Visual Layout Specification

This document details the layout, visual components, interaction models, and formatting for all **5 interactive report pages** designed for executive dashboards and exploratory analysis.

---

## 📄 Page 1: Executive Market Overview

### Goal
Provide c-suite stakeholders with an immediate top-level pulse of NYC Airbnb supply, pricing, and guest satisfaction.

### Visual Components
1. **Top KPI Header Cards (5 cards):**
   - Card 1: `[Total Listings]` (101,811)
   - Card 2: `[Avg Nightly Price]` ($625.32)
   - Card 3: `[Avg Review Rating]` (3.02 / 5.0)
   - Card 4: `[Avg Availability 365]` (141.2 Days)
   - Card 5: `[% Instant Bookable]` (49.8%)

2. **Donut Chart (Top Left):**
   - Legend: `dim_room_type[room_type]`
   - Values: `[Total Listings]`
   - Visual: Market share breakdown showing dominance of Entire home/apt and Private rooms.

3. **Clustered Column Chart (Top Right):**
   - X-Axis: `dim_borough[borough]`
   - Y-Axis: `[Total Listings]` and `[Avg Nightly Price]` (Dual Axis)
   - Highlights volume vs rate disparities across boroughs.

4. **Matrix Table (Bottom Half):**
   - Rows: `borough`, `room_type`
   - Values: `[Total Listings]`, `[Avg Nightly Price]`, `[Avg Review Rating]`, `[Avg Availability 365]`, `[% Instant Bookable]`
   - Conditional formatting: Heatmap background on `[Avg Nightly Price]` and Data Bars on `[Total Listings]`.

5. **Slicers (Top Filter Bar):**
   - `borough` (Dropdown)
   - `room_type` (Tiles / Buttons)
   - `price_category` (Dropdown)

---

## 📄 Page 2: Pricing & Revenue Intelligence

### Goal
Deep dive into rate dynamics, fee structures, and estimated market turnover across neighborhoods and construction eras.

### Visual Components
1. **Histogram / Area Chart:**
   - X-Axis: Price brackets ($0 to $1,200)
   - Y-Axis: `[Total Listings]`
   - Reference lines for Mean ($625) and Median ($625).

2. **Treemap:**
   - Category: `borough`
   - Subcategory: `neighbourhood`
   - Values: `[Estimated Annual Revenue Proxy]`
   - Color: `[Avg Nightly Price]`

3. **Line & Clustered Column Chart:**
   - Shared Axis: `construction_year` (2003 – 2022)
   - Column: `[Total Listings]` built per year
   - Line: `[Avg Nightly Price]` over building age

4. **Scatter Plot:**
   - X-Axis: `[Avg Nightly Price]`
   - Y-Axis: `[Avg Service Fee]`
   - Legend: `room_type`
   - Tooltip: Listing Name, Rating, Neighbourhood

---

## 📄 Page 3: Geospatial & Neighbourhood Explorer

### Goal
Interactive map visualization and neighborhood value index benchmarking.

### Visual Components
1. **Map Visual (NYC Center):**
   - Latitude: `lat`
   - Longitude: `long`
   - Size: `[Total Reviews]`
   - Color: `[Avg Nightly Price]`
   - Tooltip: Listing Name, Host Name, Room Type, Price, Rating

2. **Top 15 Bar Chart (Horizontal):**
   - Y-Axis: Top 15 Most Expensive Neighbourhoods
   - X-Axis: `[Avg Nightly Price]`
   - Filter: Minimum 20 listings threshold

3. **Bottom 15 Bar Chart (Horizontal):**
   - Y-Axis: Top 15 Best Value Neighbourhoods (Highest `[Value For Money Index]`)
   - X-Axis: `[Value For Money Index]`

4. **Interactive Slicers:**
   - Borough Slicer
   - Nightly Price Range Slider

---

## 📄 Page 4: Host Demographics & Operational Insights

### Goal
Assess host professionalization, multi-unit operators, and cancellation policies.

### Visual Components
1. **Gauge Charts (2 Gauges):**
   - Gauge 1: `% Verified Hosts` (Target: 75%, Current: 49.8%)
   - Gauge 2: `% Instant Bookable` (Target: 60%, Current: 49.8%)

2. **Bar Chart (Horizontal):**
   - Y-Axis: `host_name`
   - X-Axis: `[Total Listings]` (Top 20 Power Hosts)
   - Data labels showing listing count and average price.

3. **100% Stacked Bar Chart:**
   - X-Axis: `borough`
   - Y-Axis: `[Total Listings]`
   - Legend: `cancellation_policy` (Strict, Moderate, Flexible)

4. **Card KPIs:**
   - `[Total Hosts]`
   - `[Multi-Listing Hosts]`
   - `[% Multi-Listing Hosts]`
   - `[Avg Listings Per Host]`

---

## 📄 Page 5: Reviews, Ratings & Availability

### Goal
Customer feedback trends, seasonal review velocity, and inventory availability patterns.

### Visual Components
1. **Rating Distribution Column Chart:**
   - X-Axis: Rating Score (1 to 5 Stars)
   - Y-Axis: `[Total Listings]`
   - Color coded: Red (1-2), Amber (3), Green (4-5)

2. **Time Series Line Chart:**
   - X-Axis: `dim_date[year_month]`
   - Y-Axis: `[Total Reviews]`
   - Highlights review surges and post-pandemic recovery

3. **Availability Distribution (Donut Chart):**
   - Legend: `availability_category` (Rare, Occasional, Frequent, Always)
   - Values: `[Total Listings]`

4. **Scatter Matrix:**
   - X-Axis: `[Avg Availability 365]`
   - Y-Axis: `[Occupancy Rate Proxy %]`
   - Tooltip: Borough, Room Type
