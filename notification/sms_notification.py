from notification.notification_sender import NotificationSender

class SMSNotification(NotificationSender):
    def send(self, message):
        print(f"SMS: {message}")