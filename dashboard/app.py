"""
AI Compliance Co-Pilot Dashboard - Main Application

This Flask web application provides a dashboard for HGV fleet management,
showing compliance status, risk levels, and urgent actions.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from flask import Flask, render_template, jsonify
from datetime import datetime, timedelta
from dashboard.models import Vehicle, Driver, FleetDashboard

app = Flask(__name__, 
            template_folder=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'templates'),
            static_folder=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'static'))


def create_sample_fleet() -> FleetDashboard:
    """Create sample fleet data for demonstration."""
    today = datetime.now()
    
    # Sample vehicles with different compliance statuses
    vehicles = [
        Vehicle(
            id="V001",
            registration="AB12 CDE",
            mot_expiry=today + timedelta(days=45),  # Green
            tax_expiry=today + timedelta(days=60),   # Green
            insurance_expiry=today + timedelta(days=10),  # Red - expires soon!
            mileage=85000
        ),
        Vehicle(
            id="V002",
            registration="FG34 HIJ",
            mot_expiry=today - timedelta(days=5),  # Red - expired!
            tax_expiry=today + timedelta(days=25),  # Amber
            insurance_expiry=today + timedelta(days=90),  # Green
            mileage=120000
        ),
        Vehicle(
            id="V003",
            registration="KL56 MNO",
            mot_expiry=today + timedelta(days=180),  # Green
            tax_expiry=today + timedelta(days=200),   # Green
            insurance_expiry=today + timedelta(days=150),  # Green
            mileage=45000
        ),
        Vehicle(
            id="V004",
            registration="PQ78 RST",
            mot_expiry=today + timedelta(days=20),  # Amber
            tax_expiry=today + timedelta(days=100),   # Green
            insurance_expiry=today + timedelta(days=80),  # Green
            mileage=95000
        ),
    ]
    
    # Sample drivers with different compliance statuses
    drivers = [
        Driver(
            id="D001",
            name="John Smith",
            license_number="SMITH123456AB",
            dqc_expiry=today + timedelta(days=5),  # Red - expires very soon!
            license_expiry=today + timedelta(days=365),  # Green
            hours_remaining_this_week=28.0,
            violations_count=0
        ),
        Driver(
            id="D002",
            name="Sarah Johnson",
            license_number="JOHNS789012CD",
            dqc_expiry=today + timedelta(days=120),  # Green
            license_expiry=today + timedelta(days=180),  # Green
            hours_remaining_this_week=3.5,  # Amber - low hours
            violations_count=1  # Amber - has violations
        ),
        Driver(
            id="D003",
            name="Mike Williams",
            license_number="WILLI345678EF",
            dqc_expiry=today + timedelta(days=60),  # Green
            license_expiry=today + timedelta(days=90),  # Green
            hours_remaining_this_week=35.0,
            violations_count=0
        ),
    ]
    
    return FleetDashboard(vehicles=vehicles, drivers=drivers)


@app.route('/')
def dashboard():
    """Main dashboard page."""
    fleet = create_sample_fleet()
    dashboard_data = fleet.get_dashboard_data()
    return render_template('dashboard.html', data=dashboard_data)


@app.route('/api/dashboard')
def api_dashboard():
    """API endpoint returning dashboard data as JSON."""
    fleet = create_sample_fleet()
    return jsonify(fleet.get_dashboard_data())


@app.route('/api/vehicles')
def api_vehicles():
    """API endpoint returning vehicle details."""
    fleet = create_sample_fleet()
    vehicles_data = []
    
    for vehicle in fleet.vehicles:
        vehicles_data.append({
            "id": vehicle.id,
            "registration": vehicle.registration,
            "risk_status": vehicle.get_risk_status().value,
            "alerts": vehicle.get_alerts(),
            "mileage": vehicle.mileage
        })
    
    return jsonify(vehicles_data)


@app.route('/api/drivers')
def api_drivers():
    """API endpoint returning driver details."""
    fleet = create_sample_fleet()
    drivers_data = []
    
    for driver in fleet.drivers:
        drivers_data.append({
            "id": driver.id,
            "name": driver.name,
            "risk_status": driver.get_risk_status().value,
            "alerts": driver.get_alerts(),
            "hours_remaining": driver.hours_remaining_this_week
        })
    
    return jsonify(drivers_data)


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)
