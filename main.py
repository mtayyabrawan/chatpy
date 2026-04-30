from typing import List, Union
from classes import ChatRoom, Message, User


def menu():
    """Display the main menu and get user input.

    Returns:
        int: The user's menu choice (1-10), or recursively calls itself if input is invalid.
    """
    print("Welcome to Chatpy Menu\n")
    user_input = None
    try:
        print(
            "(1) Create a User\n\n(2) Create a chatroom\n\n(3) List Chatrooms\n\n(4) List Users\n\n(5) Switch user\n\n(6) Join chatroom\n\n(7) Leave chatroom\n\n(8) Send message\n\n(9) Chat history\n\n(10) Exit\n"
        )
        user_input = int(float(input("Choose from the menu: ")))
        print()
    except ValueError as _:
        print("Only numerical values are accepted", end="\n\n")
    return (
        user_input
        if (type(user_input) == int and (user_input > 0 and user_input < 11))
        else menu()
    )


# global users & chatrooms list
users: List[User] = []
chatrooms: List[ChatRoom] = []

# currently active user & chatroom
current_user: Union[User, None] = None
current_chatroom: Union[ChatRoom, None] = None


def create_user():
    """Create a new user account and set it as the current active user.

    Prompts the user for a username, creates a new User object, adds it to the users list,
    and automatically switches to this new user.
    """
    global current_user
    username = input("Enter New username: ")
    print()
    new_user = User(username)
    current_user = new_user
    users.append(new_user)
    print(f"Welcome to Chatpy! [{new_user.user_id}] : {new_user.username}", end="\n\n")
    print("---", end="\n\n")


def create_chatroom():
    """Create a new chatroom and automatically join the current user if applicable.

    If no chatroom is currently active and a user is logged in, the new chatroom is
    automatically set as the current chatroom and the user automatically joins it.
    """
    global current_chatroom, current_user
    chatroom_name = input("Enter Chatroom name: ")
    print()

    new_chatroom = ChatRoom(chatroom_name)
    chatrooms.append(new_chatroom)
    print(f"{chatroom_name} Chatroom created! successfully", end="\n\n")
    if current_chatroom == None and current_user != None:
        current_chatroom = new_chatroom
        current_chatroom.join(current_user.user_id)
        print("You successfully joined this chatroom", end="\n\n")
    print("---", end="\n\n")


def list_chatrooms():
    """Display all available chatrooms in the system.

    Prints a list of all chatrooms with their details.
    """
    print("Chatrooms available:", end="\n\n")
    for chatroom in chatrooms:
        print(chatroom, end="\n\n")
    print("---", end="\n\n")


def list_users():
    """Display all registered user accounts in the system.

    Prints a list of all users with their details.
    """
    print("User Accounts", end="\n\n")
    for user in users:
        print(user, end="\n\n")
    print("---", end="\n\n")


def switch_user():
    """Switch the active user by entering their user ID.

    Prompts for a user ID and sets that user as the current active user if found.
    """
    user_id = None

    def check_user(user: User):
        return user.user_id == user_id

    try:
        user_id = int(input("Enter your user id to switch :"))
    except ValueError as _:
        print("Only integer values are accepted", end="\n\n")
    if user_id == None:
        return switch_user()
    else:
        filtered_users = list(filter(check_user, users))
        if len(filtered_users) == 0:
            print(f"User with User Id :{user_id} not found", end="\n\n")
            return
        else:
            print("User switched successfully", end="\n\n")
            global current_user
            current_user = filtered_users[0]
    print("---", end="\n\n")


def join_chatroom():
    """Join a chatroom by entering its chatroom ID.

    Prompts for a chatroom ID and adds the current user to that chatroom if found.
    If no user is logged in, a new user account is automatically created.
    """
    chatroom_id = None

    def check_chatroom(chatroom: ChatRoom):
        return chatroom.chatroom_id == chatroom_id

    try:
        chatroom_id = int(input("Enter chatroom id to join :"))
    except ValueError as _:
        print("Only integer values are accepted", end="\n\n")
    if chatroom_id == None:
        return join_chatroom()
    else:
        filtered_chatrooms = list(filter(check_chatroom, chatrooms))
        if len(filtered_chatrooms) == 0:
            print(f"Chatroom with Chatroom Id :{chatroom_id} not found", end="\n\n")
            return
        else:
            global current_chatroom, current_user
            current_chatroom = filtered_chatrooms[0]
            if current_user == None:
                create_user()
            current_chatroom.join(current_user.user_id)  # type: ignore
            print("Chatroom joined successfully")
    print("---", end="\n\n")


def leave_chatroom():
    """Leave the current chatroom.

    Removes the current user from their active chatroom and clears the current_chatroom.
    """
    global current_chatroom, current_user
    if current_user == None:
        print("You don't have any account", end="\n\n")
        return
    if current_chatroom == None:
        print("You are not member of any chatroom", end="\n\n")
    else:
        current_chatroom.leave(current_user.user_id)
        current_chatroom = None
    print("---", end="\n\n")


def send_message():
    """Send a message to the current chatroom.

    Prompts the user for message content and sends it to the active chatroom.
    Requires both an active user and an active chatroom.
    """
    global current_user, current_chatroom
    if current_user == None:
        print("You don't have any account. Go first create user account", end="\n\n")
    elif current_chatroom == None:
        print("You are not member of any chatroom", end="\n\n")
    else:
        message_content = input("Enter your message: ")
        message = Message(message_content, current_user.user_id)
        current_chatroom.send_message(message)
        print("Message sent successfully", end="\n\n")
    print("---", end="\n\n")


def chat_history():
    """Display the complete chat history of the current chatroom.

    Shows all messages sent in the active chatroom in chronological order.
    Requires both an active user and an active chatroom.
    """
    global current_user, current_chatroom
    if current_user == None:
        print("You don't have any account. Go first create user account", end="\n\n")
    elif current_chatroom == None:
        print("You are not member of any chatroom", end="\n\n")
    else:
        print("Chat History")
        current_chatroom.chat_history()
    print("---", end="\n\n")


def main():
    """Main application entry point and control loop.

    Displays current user and chatroom information, shows the menu, processes user input,
    and recursively calls itself to maintain the application loop until the user exits.
    """
    print("Your Info:", current_user, sep="\n\n", end="\n\n")
    print("Chatroom Info:", current_chatroom, sep="\n\n", end="\n\n")

    menu_option = menu()

    match menu_option:
        case 1:
            create_user()
        case 2:
            create_chatroom()
        case 3:
            list_chatrooms()
        case 4:
            list_users()
        case 5:
            switch_user()
        case 6:
            join_chatroom()
        case 7:
            leave_chatroom()
        case 8:
            send_message()
        case 9:
            chat_history()
        case 10:
            return
    return main()


if __name__ == "__main__":
    main()
