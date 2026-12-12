# Architecture

```text
User -> main menu
          |-> play_game -> random target -> read_int -> feedback
          |                |-> result -> save_result -> CSV history
          |-> show_statistics <- loaded history
          |-> exit
```

`main()` loads previous history and coordinates the menu. `read_int()` validates integer ranges without consuming a guess for invalid input. `play_game()` selects difficulty, generates a target and returns a dictionary with difficulty, attempts and win status. `save_result()` appends each completed game to CSV. `load_history()` reads saved records. `show_statistics()` computes statistics for all completed games. A round interrupted before completion is not saved.
