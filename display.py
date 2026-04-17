# display.py

FILE_NAME = "clipboard_data.txt"


def print_header():
    """Display the application header."""
    print("\n" + "┌" + "─" * 42 + "┐")
    print("│{:^42}│".format("📋 CLIPBOARD MANAGER"))
    print("└" + "─" * 42 + "┘")
    print("\ncommands: add | view | paste <n> | delete <n> | cap <n> | quit\n")


def prompt():
    """Display command prompt."""
    return input("➤ ").strip()


def show_message(message):
    """Display a formatted success message."""
    print(f"✔ {message}")


def show_error(message):
    """Display a formatted error message."""
    print(f"✖ {message}")


def get_clip_input():
    """Get text input from the user."""
    return input("enter text: ")


def display_clipboard(linked_list):
    """Display clipboard history in a table format."""
    if linked_list.head is None:
        print("Clipboard is empty.")
        return

    print("\n┌" + "─" * 4 + "┬" + "─" * 60 + "┐")
    print("│ {:^2} │ {:^58} │".format("#", "clip"))
    print("├" + "─" * 4 + "┼" + "─" * 60 + "┤")

    current = linked_list.head
    index = 1

    while current:
        clip_text = str(current.data)

        # Truncate long text for neat display
        if len(clip_text) > 58:
            clip_text = clip_text[:55] + "..."

        print("│ {:>2} │ {:<58} │".format(index, clip_text))
        current = current.next
        index += 1

    print("└" + "─" * 4 + "┴" + "─" * 60 + "┘\n")


def paste_clip(linked_list, index):
    """Display the selected clip."""
    data = linked_list.get_node_by_index(index - 1)
    if data is not None:
        print(f"📋 {data}")
    else:
        show_error("Invalid clip index.")


def delete_clip(linked_list, index):
    """Delete a clip by index."""
    value = linked_list.get_node_by_index(index - 1)
    if value is not None:
        linked_list.delete_by_value(value)
        show_message(f"clip {index} deleted")
    else:
        show_error("Invalid clip index.")


def save_to_file(linked_list):
    """Save clipboard contents to a text file."""
    try:
        with open(FILE_NAME, "w", encoding="utf-8") as file:
            current = linked_list.head
            while current:
                file.write(str(current.data) + "\n")
                current = current.next
        show_message("Clipboard saved successfully.")
    except Exception as e:
        show_error(f"Error saving file: {e}")


def load_from_file(linked_list):
    """Load clipboard contents from a text file."""
    try:
        with open(FILE_NAME, "r", encoding="utf-8") as file:
            lines = file.readlines()

        # Reset the linked list
        linked_list.head = None
        linked_list.tail = None
        linked_list.size = 0

        for line in reversed(lines):
            text = line.strip()
            if text:
                linked_list.insert_in_head(text)

        show_message("Clipboard loaded successfully.")
    except FileNotFoundError:
        show_error("No saved clipboard data found.")
    except Exception as e:
        show_error(f"Error loading file: {e}")