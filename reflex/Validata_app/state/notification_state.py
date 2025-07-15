"""Notification state management for the Validata application."""

import reflex as rx
from typing import List, Dict, Any
import logging
from datetime import datetime, timezone
from .app_state import AppState

logger = logging.getLogger(__name__)


class NotificationState(AppState):
    """State management for notifications."""
    
    # Notification data
    notifications: List[Dict[str, Any]] = [
        {
            "id": "notif_1",
            "type": "survey_response",
            "title": "Survey Response Alert",
            "message": "New response received for Demo Project",
            "color": "#FF6900",
            "background": "#FFF6ED",
            "border": "#FFEDD5",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "read": False,
        },
        {
            "id": "notif_2", 
            "type": "analysis_complete",
            "title": "Analysis Complete",
            "message": "Your report is ready for review",
            "color": "#2B7FFF",
            "background": "#F0F8FF",
            "border": "#DAE7FF",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "read": False,
        },
        {
            "id": "notif_3",
            "type": "survey_published", 
            "title": "Survey Published",
            "message": "Remote survey is now live",
            "color": "#008235",
            "background": "#F0FDF4",
            "border": "#D1FAE5",
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "read": False,
        },
    ]
    
    # UI state
    show_notifications: bool = False
    unread_count: int = 3
    
    def add_notification(self, notification_type: str, title: str, message: str):
        """Add a new notification."""
        color_map = {
            "survey_response": {"color": "#FF6900", "background": "#FFF6ED", "border": "#FFEDD5"},
            "analysis_complete": {"color": "#2B7FFF", "background": "#F0F8FF", "border": "#DAE7FF"},
            "survey_published": {"color": "#008235", "background": "#F0FDF4", "border": "#D1FAE5"},
            "error": {"color": "#DC2626", "background": "#FEF2F2", "border": "#FECACA"},
            "info": {"color": "#6366F1", "background": "#F5F3FF", "border": "#DDD6FE"},
        }
        
        colors = color_map.get(notification_type, color_map["info"])
        
        new_notification = {
            "id": f"notif_{len(self.notifications) + 1}",
            "type": notification_type,
            "title": title,
            "message": message,
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "read": False,
            **colors,
        }
        
        self.notifications = [new_notification] + self.notifications
        self.unread_count = sum(1 for n in self.notifications if not n["read"])
        logger.info(f"Added notification: {title}")
        
    def mark_notification_as_read(self, notification_id: str):
        """Mark a specific notification as read."""
        for notification in self.notifications:
            if notification["id"] == notification_id:
                notification["read"] = True
                break
        
        self.unread_count = sum(1 for n in self.notifications if not n["read"])
        logger.info(f"Marked notification {notification_id} as read")
        
    def mark_all_as_read(self):
        """Mark all notifications as read."""
        for notification in self.notifications:
            notification["read"] = True
        
        self.unread_count = 0
        logger.info("Marked all notifications as read")
        
    def clear_notification(self, notification_id: str):
        """Remove a specific notification."""
        self.notifications = [n for n in self.notifications if n["id"] != notification_id]
        self.unread_count = sum(1 for n in self.notifications if not n["read"])
        logger.info(f"Cleared notification {notification_id}")
        
    def clear_all_notifications(self):
        """Clear all notifications."""
        self.notifications = []
        self.unread_count = 0
        logger.info("Cleared all notifications")
        
    def toggle_notifications_panel(self):
        """Toggle the notifications panel visibility."""
        self.show_notifications = not self.show_notifications
        logger.info(f"Notifications panel {'opened' if self.show_notifications else 'closed'}")
        
    def close_notifications_panel(self):
        """Close the notifications panel."""
        self.show_notifications = False
        
    def get_unread_notifications(self) -> List[Dict[str, Any]]:
        """Get all unread notifications."""
        return [n for n in self.notifications if not n["read"]]
        
    def get_recent_notifications(self, limit: int = 10) -> List[Dict[str, Any]]:
        """Get recent notifications up to the specified limit."""
        return self.notifications[:limit] 