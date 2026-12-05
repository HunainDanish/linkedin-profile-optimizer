# LinkedIn profile optimizer & post writer

![cover](assets/cover.png)

Rewrite a LinkedIn profile so recruiters and clients find it and reply - headline, About, experience bullets, skills order and featured section - then write a week of posts in the user's own voice. Checks every LinkedIn character limit. Use when the user shares a LinkedIn profile, CV or bio and wants more profile views, recruiter messages, clients or followers, or asks for LinkedIn posts.

An agent skill in the open **SKILL.md** format. It works with Claude Code, Codex CLI, Cursor, Gemini CLI, VS Code Copilot and other agents that load skills.

## Install

**Claude Code** (personal skills folder):

```bash
git clone https://github.com/HunainDanish/linkedin-profile-optimizer.git ~/.claude/skills/linkedin-profile-optimizer
```

Windows (PowerShell):

```powershell
git clone https://github.com/HunainDanish/linkedin-profile-optimizer.git "$env:USERPROFILE\.claude\skills\linkedin-profile-optimizer"
```

Other agents: copy this folder into the agent's skills directory. Then just ask your agent for the task; it loads the skill when it fits.

Also on the Agensi marketplace: https://www.agensi.io/creators/hunain-danish

## What's inside

- `SKILL.md` - the instructions your agent follows
- `scripts/check_limits.py` - helper script the skill runs

## Author

Hunain Danish - Full-stack & AI engineer. [LinkedIn](https://www.linkedin.com/in/hunaindanish) · [Portfolio](https://hunain-danish.vercel.app)

## License

MIT
