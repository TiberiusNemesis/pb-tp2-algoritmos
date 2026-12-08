"""A line editor backed by a doubly linked list (exercises 5 and 6).

Line numbers are one-based; position 0 means before the first line. Enter a
single dot to finish insertion mode. The current line becomes the last inserted,
copied, loaded, listed, or changed line; after deletion it is the next line,
or the previous last line if the end was deleted. An empty document uses 0.
Commands: I [n], E [i,f], D i,f,p, L [i,f], C file[,n],
S file[,i,f], A n, F. File names cannot contain commas.
"""

from dataclasses import dataclass
from pathlib import Path


@dataclass
class Node:
    text: str
    previous: "Node | None" = None
    next: "Node | None" = None


class TextBuffer:
    """Maintain both ends and links in both directions for each text line."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.current = 0

    def node_at(self, position):
        if not 1 <= position <= self.size:
            raise ValueError(f"Line must be between 1 and {self.size}.")
        if position <= self.size // 2:
            node = self.head
            for _ in range(1, position):
                node = node.next
        else:
            node = self.tail
            for _ in range(self.size, position, -1):
                node = node.previous
        return node

    def insert_after(self, position, lines):
        if not 0 <= position <= self.size:
            raise ValueError(f"Insertion position must be between 0 and {self.size}.")
        previous = self.node_at(position) if position else None
        following = previous.next if previous else self.head
        inserted = 0
        for text in lines:
            node = Node(text, previous, following)
            if previous:
                previous.next = node
            else:
                self.head = node
            if following:
                following.previous = node
            else:
                self.tail = node
            previous = node
            inserted += 1
        self.size += inserted
        if inserted:
            self.current = position + inserted

    def validate_range(self, first, last):
        if not 1 <= first <= last <= self.size:
            raise ValueError(f"Line range must satisfy 1 <= first <= last <= {self.size}.")

    def lines(self, first, last):
        self.validate_range(first, last)
        node = self.node_at(first)
        result = []
        for _ in range(first, last + 1):
            result.append(node.text)
            node = node.next
        return result

    def delete(self, first, last):
        self.validate_range(first, last)
        before = self.node_at(first).previous
        after = self.node_at(last).next
        if before:
            before.next = after
        else:
            self.head = after
        if after:
            after.previous = before
        else:
            self.tail = before
        self.size -= last - first + 1
        self.current = min(first, self.size)

    def duplicate(self, first, last, position):
        # Snapshot the range first so an insertion inside it is well-defined.
        self.insert_after(position, self.lines(first, last))


def comma_parts(arguments):
    return [part.strip() for part in arguments.split(",")]


def range_arguments(arguments):
    parts = comma_parts(arguments)
    if len(parts) != 2:
        raise ValueError("Expected two comma-separated line numbers.")
    return int(parts[0]), int(parts[1])


def run_editor():
    buffer = TextBuffer()
    print("Line editor. Enter F to finish; end insertion with a single dot.")
    while True:
        try:
            raw = input(f"[{buffer.current}/{buffer.size}] > ").strip()
            if not raw:
                continue
            command, _, arguments = raw.partition(" ")
            command = command.upper()
            arguments = arguments.strip()
            if command == "F":
                if arguments:
                    raise ValueError("F takes no arguments.")
                break
            if command == "I":
                position = int(arguments) if arguments else buffer.current
                if not 0 <= position <= buffer.size:
                    raise ValueError(f"Insertion position must be between 0 and {buffer.size}.")
                print("Enter lines; a single dot finishes insertion.")
                lines = []
                while True:
                    line = input()
                    if line == ".":
                        break
                    lines.append(line)
                buffer.insert_after(position, lines)
            elif command == "E":
                first, last = range_arguments(arguments) if arguments else (buffer.current, buffer.current)
                buffer.delete(first, last)
            elif command == "D":
                parts = comma_parts(arguments)
                if len(parts) != 3:
                    raise ValueError("Expected D first,last,position.")
                buffer.duplicate(*(int(part) for part in parts))
            elif command == "L":
                if not arguments and not buffer.size:
                    print("Document is empty.")
                    continue
                first, last = range_arguments(arguments) if arguments else (1, buffer.size)
                for number, line in enumerate(buffer.lines(first, last), first):
                    print(f"{number}: {line}")
                buffer.current = last
            elif command == "C":
                parts = comma_parts(arguments)
                if len(parts) not in (1, 2) or not parts[0]:
                    raise ValueError("Expected C file[,position].")
                position = int(parts[1]) if len(parts) == 2 else buffer.current
                lines = Path(parts[0]).read_text(encoding="utf-8").splitlines()
                buffer.insert_after(position, lines)
            elif command == "S":
                parts = comma_parts(arguments)
                if len(parts) not in (1, 3) or not parts[0]:
                    raise ValueError("Expected S file[,first,last].")
                if len(parts) == 3:
                    lines = buffer.lines(int(parts[1]), int(parts[2]))
                else:
                    lines = buffer.lines(1, buffer.size) if buffer.size else []
                Path(parts[0]).write_text("".join(line + "\n" for line in lines), encoding="utf-8")
            elif command == "A":
                position = int(arguments)
                node = buffer.node_at(position)
                node.text = input("Replacement text: ")
                buffer.current = position
            else:
                print("Unknown command. Use I, E, D, L, C, S, A or F.")
        except (ValueError, OSError) as error:
            print(f"Error: {error}")
        except EOFError:
            print("\nEnd of input; editor closed.")
            break


if __name__ == "__main__":
    run_editor()
