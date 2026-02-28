# 📊 SPC Dashboard - Statistical Process Control Monitoring

Real-time dashboard for monitoring machine parameters and detecting out-of-control conditions.

## 🚀 Features

### Core Features
- ✅ **Auto-Refresh** (1-60 minutes) - Automatic data reload
- ✅ **Multi-Parameter Analysis** - View up to 10 parameters simultaneously
- ✅ **Real-time Alerts** - Instant notifications for out-of-spec conditions
- ✅ **Control Charts** - I-MR charts with control limits
- ✅ **Process Capability** - Cp/Cpk calculations
- ✅ **Severity Classification** - 4-level severity (Critical/High/Medium/Low)
- ✅ **Interactive Visualizations** - Plotly charts with hover details
- ✅ **Dark/Light Theme** - Professional UI design
- ✅ **Export Reports** - Download violations as CSV

### Display Modes
1. **Single Parameter View**
   - Detailed control chart
   - All machines compared
   - Full statistics (Mean, Std, UCL, LCL, Cp, Cpk)

2. **Multiple Parameters View**
   - Up to 10 parameters stacked vertically
   - Shared legend and x-axis
   - Quick comparison across parameters

### Alert System
- 🔴 **CRITICAL** - > 4 sigma deviation
- 🟠 **HIGH** - > 3 sigma deviation
- 🟡 **MEDIUM** - > 2.5 sigma deviation
- 🟢 **LOW** - < 2.5 sigma deviation

## 📦 Installation

### Option 1: Local Installation

```bash
# Clone repository
git clone https://github.com/YOUR_USERNAME/spc-dashboard.git
cd spc-dashboard

# Install dependencies
pip install -r requirements.txt

# Run application
streamlit run app.py