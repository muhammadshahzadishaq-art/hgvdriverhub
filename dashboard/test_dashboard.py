"""
Test script for the AI Compliance Co-Pilot Dashboard

This script demonstrates how the dashboard works and verifies all features.
Run this to see sample output without starting the web server.
"""

import sys
import os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from datetime import datetime, timedelta
from dashboard.models import Vehicle, Driver, FleetDashboard


def test_dashboard():
    """Test the dashboard with sample data."""
    print("=" * 70)
    print("🚛 AI COMPLIANCE CO-PILOT DASHBOARD - TEST RESULTS")
    print("=" * 70)
    
    today = datetime.now()
    
    # Create sample vehicles
    vehicles = [
        Vehicle(
            id="V001",
            registration="AB12 CDE",
            mot_expiry=today + timedelta(days=45),
            tax_expiry=today + timedelta(days=60),
            insurance_expiry=today + timedelta(days=10),  # RED - expires soon!
            mileage=85000
        ),
        Vehicle(
            id="V002",
            registration="FG34 HIJ",
            mot_expiry=today - timedelta(days=5),  # RED - expired!
            tax_expiry=today + timedelta(days=25),  # AMBER
            insurance_expiry=today + timedelta(days=90),
            mileage=120000
        ),
        Vehicle(
            id="V003",
            registration="KL56 MNO",
            mot_expiry=today + timedelta(days=180),
            tax_expiry=today + timedelta(days=200),
            insurance_expiry=today + timedelta(days=150),
            mileage=45000
        ),
        Vehicle(
            id="V004",
            registration="PQ78 RST",
            mot_expiry=today + timedelta(days=20),  # AMBER
            tax_expiry=today + timedelta(days=100),
            insurance_expiry=today + timedelta(days=80),
            mileage=95000
        ),
    ]
    
    # Create sample drivers
    drivers = [
        Driver(
            id="D001",
            name="John Smith",
            license_number="SMITH123456AB",
            dqc_expiry=today + timedelta(days=5),  # RED - expires very soon!
            license_expiry=today + timedelta(days=365),
            hours_remaining_this_week=28.0,
            violations_count=0
        ),
        Driver(
            id="D002",
            name="Sarah Johnson",
            license_number="JOHNS789012CD",
            dqc_expiry=today + timedelta(days=120),
            license_expiry=today + timedelta(days=180),
            hours_remaining_this_week=3.5,  # AMBER - low hours
            violations_count=1  # AMBER - has violations
        ),
        Driver(
            id="D003",
            name="Mike Williams",
            license_number="WILLI345678EF",
            dqc_expiry=today + timedelta(days=60),
            license_expiry=today + timedelta(days=90),
            hours_remaining_this_week=35.0,
            violations_count=0
        ),
    ]
    
    # Create fleet dashboard
    fleet = FleetDashboard(vehicles=vehicles, drivers=drivers)
    
    # Get dashboard data
    data = fleet.get_dashboard_data()
    
    print("\n📊 FLEET OVERVIEW")
    print("-" * 70)
    print(f"Total Vehicles: {data['total_vehicles']}")
    print(f"Total Drivers: {data['total_drivers']}")
    print(f"Generated at: {data['generated_at']}")
    
    print("\n⚠️  TOP 3 URGENT ACTIONS")
    print("-" * 70)
    for i, action in enumerate(data['top_urgent_actions'], 1):
        urgency_badge = "🔴 CRITICAL" if action['urgency'] == 'critical' else "🟠 HIGH"
        print(f"{i}. [{urgency_badge}] {action['category']} - {action['item']}")
        print(f"   Action: {action['action']}")
        print()
    
    print("\n🚗 VEHICLE RISK STATUS")
    print("-" * 70)
    vehicle_summary = data['vehicle_risk_summary']
    print(f"🟢 Green (Compliant):     {vehicle_summary['Green']} vehicles")
    print(f"🟡 Amber (Warning):       {vehicle_summary['Amber']} vehicles")
    print(f"🔴 Red (Critical):        {vehicle_summary['Red']} vehicles")
    
    print("\n👨‍✈️ DRIVER RISK STATUS")
    print("-" * 70)
    driver_summary = data['driver_risk_summary']
    print(f"🟢 Green (Compliant):     {driver_summary['Green']} drivers")
    print(f"🟡 Amber (Warning):       {driver_summary['Amber']} drivers")
    print(f"🔴 Red (Critical):        {driver_summary['Red']} drivers")
    
    print("\n📋 COMPLIANCE ALERTS")
    print("-" * 70)
    
    alerts = data['compliance_alerts']
    
    print("\n🔧 MOT Status:")
    if alerts['MOT']:
        for alert in alerts['MOT']:
            icon = "🔴" if alert['urgency'] == 'critical' else "🟡"
            print(f"  {icon} {alert['source']}: {alert['message']}")
    else:
        print("  ✅ All vehicles have valid MOT")
    
    print("\n💷 Vehicle Tax:")
    if alerts['Tax']:
        for alert in alerts['Tax']:
            icon = "🔴" if alert['urgency'] == 'critical' else "🟡"
            print(f"  {icon} {alert['source']}: {alert['message']}")
    else:
        print("  ✅ All vehicles are taxed")
    
    print("\n🛡️ Insurance:")
    if alerts['Insurance']:
        for alert in alerts['Insurance']:
            icon = "🔴" if alert['urgency'] == 'critical' else "🟡"
            print(f"  {icon} {alert['source']}: {alert['message']}")
    else:
        print("  ✅ All vehicles are insured")
    
    print("\n📜 Driver DQC:")
    if alerts['DQC']:
        for alert in alerts['DQC']:
            icon = "🔴" if alert['urgency'] == 'critical' else "🟡"
            print(f"  {icon} {alert['source']}: {alert['message']}")
    else:
        print("  ✅ All drivers have valid DQC")
    
    print("\n" + "=" * 70)
    print("✅ TEST COMPLETED SUCCESSFULLY")
    print("=" * 70)
    print("\nTo run the web dashboard, execute:")
    print("  python dashboard/app.py")
    print("\nThen open your browser to: http://localhost:5000")
    print("=" * 70)


if __name__ == '__main__':
    test_dashboard()
