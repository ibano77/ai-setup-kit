# Security

This kit gives an AI agent access to parts of your computer. **Report privately, not in a public issue**, any step that could expose data, widen access, delete something, or let the content of a file act as instructions.

1. On the kit's GitHub page, open **Security and quality › Report a vulnerability** (GitHub help page read 24 Dec 2026, not seen on this kit's page).
2. If you do not see that button, write to the author through https://www.ibano.com/contact.

**Leave out** passwords, keys, real names and other people's data: describe the step, not your files. Fixes are listed in `CHANGELOG.md`.

The kit never needs passwords, keys or account numbers. If a file here seems to ask for one, treat it as a bug and report it.

## Where your answers are

The setup writes your answers to `POSTOFFICE/_KIT/`, in your own projects folder, beside the kit and not inside it. **The kit's `.gitignore` does not protect that folder.** If you put your projects folder under git, add `_KIT/` to that folder's own `.gitignore` first.
