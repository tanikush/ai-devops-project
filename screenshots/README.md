# Screenshots Guide

## Required Screenshots for Professional README:

### 1. Main Dashboard (`main-dashboard.png`)
- **What to capture**: Home page with log input textarea and "Analyze Logs with AI" button
- **URL**: http://localhost:5000
- **Tips**: Clean interface, show placeholder text

### 2. Analysis Results (`analysis-results.png`)
- **What to capture**: Results after analyzing sample logs
- **Sample logs to use**:
```
2024-01-15 10:30:15 INFO Starting application
2024-01-15 10:30:16 ERROR Database connection failed
2024-01-15 10:30:17 WARN Retrying connection...
```
- **Tips**: Show complete AI analysis with sentiment, log levels, and classification

### 3. Monitoring Dashboard (`monitoring-dashboard.png`)
- **What to capture**: Grafana dashboard (if Docker setup complete)
- **URL**: http://localhost:3000 (admin/admin)
- **Alternative**: Prometheus metrics at http://localhost:9090
- **Tips**: Show system metrics and monitoring graphs

## How to Take Screenshots:

1. **Windows**: Use Snipping Tool or Win + Shift + S
2. **Save as PNG** format in `screenshots/` folder
3. **Crop properly** to show relevant content
4. **Good resolution** for GitHub display

## Screenshot Naming:
- `main-dashboard.png`
- `analysis-results.png` 
- `monitoring-dashboard.png`

After taking screenshots, they will automatically appear in the README!