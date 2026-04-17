from clipboard import linkedlist
import display


def main():
    clipboard = linkedlist(capacity=10)
    display.print_header()

    while True:
        command = display.prompt()
        parts = command.split()

        if not parts:
            continue

        cmd = parts[0].lower()

        if cmd == "add":
            text = display.get_clip_input()
            clipboard.insert_in_head(text)
            display.show_message("clip added to top")

        elif cmd == "view":
            display.display_clipboard(clipboard)

        elif cmd == "paste" and len(parts) == 2:
            display.paste_clip(clipboard, int(parts[1]))

        elif cmd == "delete" and len(parts) == 2:
            display.delete_clip(clipboard, int(parts[1]))

        elif cmd == "cap" and len(parts) == 2:
            clipboard.capacity = int(parts[1])
            display.show_message(f"capacity set to {parts[1]}")

        elif cmd == "quit":
            print("Exiting Clipboard Manager. Goodbye!")
            break

        else:
            display.show_error("Invalid command.")


if __name__ == "__main__":
    main()