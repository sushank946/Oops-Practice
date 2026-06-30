from notification.notification_sender import NotificationSender

class EmailNotification(NotificationSender):
    def send(self, message):
        print(f"EMAIL: {message}")