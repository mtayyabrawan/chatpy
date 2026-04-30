from datetime import datetime
from utils import random_id


class User:
    """Represents a user account in the Chatpy application.

    Attributes:
        username (str): The username of the user.
        created_at (datetime): The timestamp when the user was created.
        user_id (int): A unique identifier for the user.
    """

    def __init__(self, username):
        """Initialize a new User with the given username.

        Args:
            username (str): The desired username for the new user.
        """
        self.username = username
        self.created_at = datetime.now()
        self.user_id = random_id()

    def __str__(self):
        """Return a formatted string representation of the user.

        Returns:
            str: User information including ID, username, and creation timestamp.
        """
        return f"User Id: {self.user_id}\n\nUsername: {self.username}\n\nCreated At: {self.created_at}"


class Message:
    """Represents a message sent in a chatroom.

    Attributes:
        message_id (int): A unique identifier for the message.
        message (str): The content of the message.
        user_id (int): The ID of the user who sent the message.
        timestamp (datetime): The time when the message was sent.
    """

    def __init__(self, msg, user_id):
        """Initialize a new Message with the given content and sender ID.

        Args:
            msg (str): The message content.
            user_id (int): The ID of the user sending the message.
        """
        self.message_id = random_id()
        self.message = msg
        self.user_id = user_id
        self.timestamp = datetime.now()

    def __str__(self):
        """Return a formatted string representation of the message.

        Returns:
            str: Message including sender ID, content, and timestamp.
        """
        return f"{self.user_id}: {self.message} ({self.timestamp})"


class ChatRoom:
    """Represents a chatroom where users can send messages.

    Attributes:
        name (str): The name of the chatroom.
        chatroom_id (int): A unique identifier for the chatroom.
        __users (set): Private set of user IDs in the chatroom.
        messages (list): List of Message objects in the chatroom.
    """

    __users = set()
    messages = []

    def __init__(self, name):
        """Initialize a new ChatRoom with the given name.

        Args:
            name (str): The name of the new chatroom.
        """
        self.name = name
        self.chatroom_id = random_id()

    def join(self, user_id):
        """Add a user to the chatroom.

        Args:
            user_id (int): The ID of the user joining the chatroom.
        """
        self.__users.add(user_id)

    def leave(self, user_id):
        """Remove a user from the chatroom.

        Args:
            user_id (int): The ID of the user leaving the chatroom.
        """
        self.__users.discard(user_id)

    def send_message(self, message: Message):
        """Send a message to the chatroom if the sender is a member.

        Args:
            message (Message): The Message object to send.

        Note:
            If the sender is not a chatroom member, a warning message is printed.
        """
        if self.__users.issuperset({message.user_id}):
            self.messages.append(message)
        else:
            print("You can't send message as you are not the chatroom member")

    def chat_history(self):
        """Display the complete chat history of the chatroom.

        Prints all messages in the chatroom in chronological order.
        """
        for message in self.messages:
            print(message)

    def __str__(self):
        """Return a formatted string representation of the chatroom.

        Returns:
            str: Chatroom information including ID and name.
        """
        return f"Chatroom Id: {self.chatroom_id}\n\nChatroom Name: {self.name}"
