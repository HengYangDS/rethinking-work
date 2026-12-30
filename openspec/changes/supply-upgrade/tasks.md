# Tasks: supply-upgrade

## 1. Move the Vale pin and relock

- [x] 1.1 Run `mise lock` after the pin change and confirm `.config/mise/config.toml` and `.config/mise/mise.lock` are the only tracked files changed; done when `git diff --stat` shows both files and the lock names 3.33.2.
- [ ] 1.2 Run the repository's check command and proof as its governance declares; done when the checks pass on the lane head.
