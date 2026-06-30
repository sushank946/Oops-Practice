class NotificationService:
    def send_notification(self,notification_sender,message):
        notification_sender.send(message)