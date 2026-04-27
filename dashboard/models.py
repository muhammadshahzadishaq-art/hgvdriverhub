"""
AI Compliance Co-Pilot Dashboard for HGV Fleet Management

This module provides the core data models and logic for tracking:
- Vehicle compliance (MOT, Tax, Insurance)
- Driver compliance (DQC - Driver Qualification Card)
- Risk status calculations (Green, Amber, Red)
- Urgent action recommendations
"""

from datetime import datetime, timedelta
from enum import Enum
from typing import List, Dict, Optional
from dataclasses import dataclass, field


class RiskStatus(Enum):
    """Risk status levels for vehicles and drivers."""
    GREEN = "Green"      # Compliant, no action needed
    AMBER = "Amber"      # Warning, action needed soon
    RED = "Red"          # Critical, immediate action required


class AlertType(Enum):
    """Types of compliance alerts."""
    MOT = "MOT"
    TAX = "Tax"
    INSURANCE = "Insurance"
    DQC = "DQC"  # Driver Qualification Card


@dataclass
class Vehicle:
    """Represents an HGV vehicle in the fleet."""
    id: str
    registration: str
    mot_expiry: datetime
    tax_expiry: datetime
    insurance_expiry: datetime
    mileage: int = 0
    last_inspection: Optional[datetime] = None
    
    def get_risk_status(self) -> RiskStatus:
        """Calculate overall vehicle risk status based on all compliance dates."""
        statuses = [
            self._check_expiry_status(self.mot_expiry, "MOT"),
            self._check_expiry_status(self.tax_expiry, "Tax"),
            self._check_expiry_status(self.insurance_expiry, "Insurance"),
        ]
        
        # If any is RED, overall is RED
        if RiskStatus.RED in statuses:
            return RiskStatus.RED
        # If any is AMBER, overall is AMBER
        if RiskStatus.AMBER in statuses:
            return RiskStatus.AMBER
        return RiskStatus.GREEN
    
    def _check_expiry_status(self, expiry_date: datetime, item_name: str) -> RiskStatus:
        """Check status of a single expiry date."""
        today = datetime.now()
        days_until_expiry = (expiry_date - today).days
        
        if days_until_expiry < 0:
            return RiskStatus.RED  # Already expired
        elif days_until_expiry <= 14:
            return RiskStatus.RED  # Expires within 2 weeks
        elif days_until_expiry <= 30:
            return RiskStatus.AMBER  # Expires within 30 days
        else:
            return RiskStatus.GREEN
    
    def get_alerts(self) -> List[Dict]:
        """Get all compliance alerts for this vehicle."""
        alerts = []
        today = datetime.now()
        
        for item_name, expiry_date in [
            ("MOT", self.mot_expiry),
            ("Tax", self.tax_expiry),
            ("Insurance", self.insurance_expiry),
        ]:
            days_until_expiry = (expiry_date - today).days
            
            if days_until_expiry < 0:
                alerts.append({
                    "type": item_name,
                    "status": "EXPIRED",
                    "message": f"{item_name} expired {abs(days_until_expiry)} days ago",
                    "urgency": "critical"
                })
            elif days_until_expiry <= 14:
                alerts.append({
                    "type": item_name,
                    "status": "EXPIRING_SOON",
                    "message": f"{item_name} expires in {days_until_expiry} days",
                    "urgency": "critical"
                })
            elif days_until_expiry <= 30:
                alerts.append({
                    "type": item_name,
                    "status": "WARNING",
                    "message": f"{item_name} expires in {days_until_expiry} days",
                    "urgency": "high"
                })
        
        return alerts


@dataclass
class Driver:
    """Represents an HGV driver."""
    id: str
    name: str
    license_number: str
    dqc_expiry: datetime
    license_expiry: datetime
    hours_remaining_this_week: float = 35.0  # EU driving hours limit
    violations_count: int = 0
    
    def get_risk_status(self) -> RiskStatus:
        """Calculate driver risk status."""
        today = datetime.now()
        dqc_days = (self.dqc_expiry - today).days
        license_days = (self.license_expiry - today).days
        
        # Check for critical issues
        if dqc_days < 0 or license_days < 0:
            return RiskStatus.RED
        if dqc_days <= 14 or license_days <= 14:
            return RiskStatus.RED
        if self.violations_count >= 3:
            return RiskStatus.RED
        if self.hours_remaining_this_week < 5:
            return RiskStatus.AMBER
        
        # Check for warnings
        if dqc_days <= 30 or license_days <= 30:
            return RiskStatus.AMBER
        if self.violations_count >= 1:
            return RiskStatus.AMBER
        
        return RiskStatus.GREEN
    
    def get_alerts(self) -> List[Dict]:
        """Get all compliance alerts for this driver."""
        alerts = []
        today = datetime.now()
        
        # DQC expiry check
        dqc_days = (self.dqc_expiry - today).days
        if dqc_days < 0:
            alerts.append({
                "type": "DQC",
                "status": "EXPIRED",
                "message": f"DQC expired {abs(dqc_days)} days ago",
                "urgency": "critical"
            })
        elif dqc_days <= 30:
            alerts.append({
                "type": "DQC",
                "status": "EXPIRING_SOON" if dqc_days <= 14 else "WARNING",
                "message": f"DQC expires in {dqc_days} days",
                "urgency": "critical" if dqc_days <= 14 else "high"
            })
        
        # License expiry check
        license_days = (self.license_expiry - today).days
        if license_days < 0:
            alerts.append({
                "type": "LICENSE",
                "status": "EXPIRED",
                "message": f"License expired {abs(license_days)} days ago",
                "urgency": "critical"
            })
        elif license_days <= 30:
            alerts.append({
                "type": "LICENSE",
                "status": "EXPIRING_SOON" if license_days <= 14 else "WARNING",
                "message": f"License expires in {license_days} days",
                "urgency": "critical" if license_days <= 14 else "high"
            })
        
        # Driving hours warning
        if self.hours_remaining_this_week < 5:
            alerts.append({
                "type": "HOURS",
                "status": "WARNING",
                "message": f"Only {self.hours_remaining_this_week} hours remaining this week",
                "urgency": "high"
            })
        
        # Violations warning
        if self.violations_count > 0:
            alerts.append({
                "type": "VIOLATIONS",
                "status": "WARNING",
                "message": f"{self.violations_count} recent violation(s) recorded",
                "urgency": "medium" if self.violations_count < 3 else "critical"
            })
        
        return alerts


@dataclass
class FleetDashboard:
    """Main dashboard for fleet compliance monitoring."""
    vehicles: List[Vehicle] = field(default_factory=list)
    drivers: List[Driver] = field(default_factory=list)
    
    def get_top_urgent_actions(self, limit: int = 3) -> List[Dict]:
        """Get the top 3 most urgent actions required."""
        all_actions = []
        today = datetime.now()
        
        # Collect vehicle actions
        for vehicle in self.vehicles:
            for alert in vehicle.get_alerts():
                if alert["urgency"] in ["critical", "high"]:
                    all_actions.append({
                        "priority": 1 if alert["urgency"] == "critical" else 2,
                        "category": "Vehicle",
                        "item": f"{vehicle.registration} ({alert['type']})",
                        "action": alert["message"],
                        "urgency": alert["urgency"]
                    })
        
        # Collect driver actions
        for driver in self.drivers:
            for alert in driver.get_alerts():
                if alert["urgency"] in ["critical", "high"]:
                    all_actions.append({
                        "priority": 1 if alert["urgency"] == "critical" else 2,
                        "category": "Driver",
                        "item": f"{driver.name} ({alert['type']})",
                        "action": alert["message"],
                        "urgency": alert["urgency"]
                    })
        
        # Sort by priority and return top items
        all_actions.sort(key=lambda x: (x["priority"], x["item"]))
        return all_actions[:limit]
    
    def get_vehicle_risk_summary(self) -> Dict[str, int]:
        """Get count of vehicles by risk status."""
        summary = {"Green": 0, "Amber": 0, "Red": 0}
        for vehicle in self.vehicles:
            status = vehicle.get_risk_status().value
            summary[status] += 1
        return summary
    
    def get_driver_risk_summary(self) -> Dict[str, int]:
        """Get count of drivers by risk status."""
        summary = {"Green": 0, "Amber": 0, "Red": 0}
        for driver in self.drivers:
            status = driver.get_risk_status().value
            summary[status] += 1
        return summary
    
    def get_compliance_alerts(self) -> Dict[str, List[Dict]]:
        """Get all compliance alerts grouped by type."""
        alerts = {
            "MOT": [],
            "Tax": [],
            "Insurance": [],
            "DQC": []
        }
        
        # Vehicle alerts
        for vehicle in self.vehicles:
            for alert in vehicle.get_alerts():
                if alert["type"] in alerts:
                    alerts[alert["type"]].append({
                        "source": vehicle.registration,
                        "message": alert["message"],
                        "urgency": alert["urgency"]
                    })
        
        # Driver DQC alerts
        for driver in self.drivers:
            for alert in driver.get_alerts():
                if alert["type"] == "DQC":
                    alerts["DQC"].append({
                        "source": driver.name,
                        "message": alert["message"],
                        "urgency": alert["urgency"]
                    })
        
        return alerts
    
    def get_dashboard_data(self) -> Dict:
        """Get complete dashboard data for display."""
        return {
            "top_urgent_actions": self.get_top_urgent_actions(3),
            "vehicle_risk_summary": self.get_vehicle_risk_summary(),
            "driver_risk_summary": self.get_driver_risk_summary(),
            "compliance_alerts": self.get_compliance_alerts(),
            "total_vehicles": len(self.vehicles),
            "total_drivers": len(self.drivers),
            "generated_at": datetime.now().isoformat()
        }
