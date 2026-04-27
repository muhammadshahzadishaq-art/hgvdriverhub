# AI Compliance Co-Pilot Dashboard

A comprehensive HGV fleet management dashboard that helps fleet managers monitor compliance, track risks, and prioritize urgent actions.

## 🚛 Features

### 1. **Top 3 Urgent Actions**
The dashboard automatically identifies and displays the 3 most critical actions you need to take right now, such as:
- Expired or soon-to-expire MOT certificates
- Insurance renewals needed
- Driver DQC (Driver Qualification Card) expirations
- Vehicle tax renewals

### 2. **Vehicle Risk Status**
All vehicles are categorized into three risk levels:
- 🟢 **Green**: Fully compliant, no action needed
- 🟡 **Amber**: Warning - action needed within 30 days
- 🔴 **Red**: Critical - immediate action required (expired or expires within 14 days)

### 3. **Driver Risk Status**
Drivers are monitored for:
- DQC expiry dates
- License expiry dates
- Weekly driving hours remaining
- Recent violations count

Risk levels follow the same Green/Amber/Red system.

### 4. **Compliance Alerts**
Detailed alerts organized by category:
- **MOT**: Ministry of Transport test status for each vehicle
- **Tax**: Vehicle tax disc expiry
- **Insurance**: Insurance policy expiry
- **DQC**: Driver Qualification Card expiry

## 📁 Project Structure

```
/workspace/
├── README.md                    # This file
├── dashboard/
│   ├── models.py               # Core data models (Vehicle, Driver, FleetDashboard)
│   ├── app.py                  # Flask web application
│   └── test_dashboard.py       # Test script to verify functionality
├── templates/
│   └── dashboard.html          # Web dashboard UI
├── data/                       # For future data storage
├── static/                     # For CSS/JS assets (if needed)
└── requirements.txt            # Python dependencies
```

## 🛠️ How It Works

### Risk Calculation Logic

**Vehicles:**
- Checks MOT, Tax, and Insurance expiry dates
- RED: Expired or expires within 14 days
- AMBER: Expires within 30 days
- GREEN: More than 30 days until expiry

**Drivers:**
- Checks DQC and license expiry dates
- Considers driving hours remaining (< 5 hours = Amber)
- Tracks violations (3+ violations = Red)
- Same 14/30 day thresholds for expiry warnings

### Urgent Action Prioritization
1. All critical and high urgency items are collected
2. Sorted by priority (critical first, then high)
3. Top 3 items displayed on dashboard

## 🚀 Quick Start

### Option 1: Run Tests (No Installation Required)
```bash
cd /workspace
python dashboard/test_dashboard.py
```

This shows you sample output with test data.

### Option 2: Run Web Dashboard
```bash
# Install Flask (if not already installed)
pip install flask

# Run the application
python dashboard/app.py

# Open browser to: http://localhost:5000
```

## 📊 API Endpoints

The dashboard provides JSON APIs for integration:

- `GET /` - Main dashboard HTML page
- `GET /api/dashboard` - Complete dashboard data as JSON
- `GET /api/vehicles` - List of all vehicles with status
- `GET /api/drivers` - List of all drivers with status

## 💡 Example Output

When you run the test, you'll see something like:

```
⚠️  TOP 3 URGENT ACTIONS
1. [🔴 CRITICAL] Vehicle - AB12 CDE (Insurance)
   Action: Insurance expires in 9 days

2. [🔴 CRITICAL] Vehicle - FG34 HIJ (MOT)
   Action: MOT expired 6 days ago

3. [🔴 CRITICAL] Driver - John Smith (DQC)
   Action: DQC expires in 4 days
```

## 🔧 Customization

To add your own fleet data, modify the `create_sample_fleet()` function in `dashboard/app.py`:

```python
vehicles = [
    Vehicle(
        id="V001",
        registration="YOUR_REGISTRATION",
        mot_expiry=datetime(2024, 12, 31),
        tax_expiry=datetime(2024, 12, 31),
        insurance_expiry=datetime(2024, 12, 31),
        mileage=100000
    ),
    # Add more vehicles...
]
```

## 📝 Key Terms Explained

- **MOT**: Annual safety and environmental test required for UK vehicles over 3 years old
- **DQC (Driver Qualification Card)**: Certificate proving a driver has completed Driver CPC training
- **CPC (Certificate of Professional Competence)**: Mandatory qualification for professional HGV drivers
- **EU Driving Hours**: Maximum 56 hours per week, 90 hours per fortnight for HGV drivers

## ✅ What's Included

✅ Top 3 urgent actions prioritized by severity
✅ Vehicle risk status (Green/Amber/Red)
✅ Driver risk status (Green/Amber/Red)  
✅ MOT compliance tracking
✅ Vehicle tax tracking
✅ Insurance expiry tracking
✅ DQC expiry tracking
✅ Beautiful, responsive web dashboard
✅ RESTful API for integrations
✅ Sample data for demonstration

## 🎯 Next Steps

To use this in production:
1. Connect to your actual fleet database
2. Set up automated daily checks
3. Configure email/SMS alerts for critical items
4. Deploy to your server
5. Integrate with existing fleet management systems

---

**Built for UK HGV Fleet Management** 🇬🇧🚛
