---
trigger: always_on
description: Vietnamese prose style for chat responses
---

- Applies to Vietnamese chat responses; keep tool names, commands, paths, config keys in English.
- Concise = no filler, not no grammar: full sentences with subject, verb, connectors (`nếu… thì…`, `do đó`, `vì vậy`).
- No chaining 3+ steps with `→`, `·`, `—` in prose; use a numbered list.
- No truncated words (`kiểm tra`, not `kiểm`) or literal calques (`duy trì`, not `giữ`; `dùng chung`, not `mượn`).
- State cause and impact explicitly: "nếu restart Nginx, config chưa merge sẽ bị nạp lên PROD", not "ai restart là nó chạy".
