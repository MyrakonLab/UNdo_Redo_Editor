# Undo/Redo Text Editor

A simple command-line text editor built to learn and demonstrate the **Stack** data structure through a real, practical use case: undo and redo.

Part of the Myrakon_Lab Build-With-Me series — Stage 3 (Data Structures & Algorithms).

---

## What It Does

- **Type** — add text to the editor
- **Undo** — step back to the previous version of the text
- **Redo** — step forward again to a version you just undid
- **Show** — display the current text

---

## How It Works

The editor keeps two Stacks:

- `undo_stack` — holds every previous version of the text, most recent on top
- `redo_stack` — holds versions that were undone, in case you want them back

A Stack follows **LIFO** (Last In, First Out) — the last item added is the first one removed. In this project, that's implemented with a Python list:

- `.append()` → push
- `.pop()` → pop

**The core rules:**

1. Every time you type, the current text is pushed onto `undo_stack` *before* the edit happens.
2. Every time you type, `redo_stack` is cleared — a new edit invalidates whatever "future" redo would have brought back.
3. `undo()` pops the last state off `undo_stack`, restores it, and pushes where you were onto `redo_stack`.
4. `redo()` does the reverse — pops off `redo_stack`, restores it, and pushes where you were onto `undo_stack`.
5. Both `undo()` and `redo()` check that their stack isn't empty before popping, to avoid crashing with an `IndexError`.

---

## Project Structure

```
undo_redo_editor/
├── starter-code/
│   └── starter.py      # empty skeleton — the starting point
├── main/
│   └── editor.py        # completed, working editor
└── README.md
```

---

## How to Run

```bash
python editor.py
```

**Available commands:**

| Command      | What it does                  |
|--------------|--------------------------------|
| `type <text>` | Adds `<text>` to the editor   |
| `undo`        | Reverts the last change       |
| `redo`        | Re-applies an undone change   |
| `show`        | Displays the current text     |
| `quit`        | Exits the editor              |

**Example session:**

```
> type Hello
> type World
> show
Text:HelloWorld
> undo
> show
Text:Hello
> redo
> show
Text:HelloWorld
> quit
```

---

## DSA Concepts Used

- Stacks (LIFO)
- Push / Pop operations
- Time complexity: O(1) for both push and pop

---

## Future Upgrades

This project is a starting point, not a finished product. Planned improvements as DSA skills grow:

```
V1 — Two-stack snapshot undo/redo (current)
V2 — Store diffs instead of full snapshots (memory-efficient)
V3 — Command pattern — each action becomes an undoable object
V4 — Persist undo history to a file (survive restarts)
V5 — Multi-level grouped undo (word-by-word instead of keystroke-by-keystroke)
```

---

## Common Bugs Hit While Building

1. **Popping an empty stack** — calling `undo()` or `redo()` with nothing on the stack raises `IndexError` unless you check `if not stack:` first.
2. **Stale redo history** — without clearing `redo_stack` on every new edit, `redo()` could restore a version that no longer makes sense once you've branched off with a new change.
3.