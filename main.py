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
            try:
                New_cap = int(parts[1])
                if New_cap <= 0:
                    display.show_message("capacity must be > 0 ")
                clipboard.capacity = New_cap
                while clipboard.size > clipboard.capacity:
                        clipboard.remove_tail() 
                display.show_message(f"capacity set to {New_cap}")
            except ValueError:
                display.show("invalid capacity value")


        elif cmd == "quit":
            print("Exiting Clipboard Manager. Goodbye!")
            break

        else:
            display.show_error("Invalid command.")


if __name__ == "__main__":
    main()