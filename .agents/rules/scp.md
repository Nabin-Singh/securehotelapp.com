---
trigger: always_on
description: Mandatory SCP upload commands for pm2user@209.182.233.75 after any code or data modification.
---

# SCP Command Preference (Default Activity)

After completing any task that creates or modifies code, data, components, or config files (or whenever the user asks for `scp`), ALWAYS automatically output clean `scp` upload commands for each modified file to `pm2user@209.182.233.75:/var/www/securehotelapp.com/...` at the end of your response, always using `-i "C:/Users/i7-3.2-9th/.ssh/id_ed25519_thesocialstays"`.

Rules:
1. Always include `-i "C:/Users/i7-3.2-9th/.ssh/id_ed25519_thesocialstays"` on every `scp` and `ssh` command.
2. Always wrap file paths containing parentheses (e.g. `(main)`) in double quotes (`"..."`) on both local and remote sides to prevent bash syntax errors.
3. Do not include extra explanations or full build/reload scripts unless explicitly asked.
4. When a new folder is created, always provide the remote `ssh -i "C:/Users/i7-3.2-9th/.ssh/id_ed25519_thesocialstays" ... mkdir -p ...` command first.
5. Do not give any folder upload scp. All files must be moved one by one instead of uploading in a single directory scp command.