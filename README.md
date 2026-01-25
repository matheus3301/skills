# Skills Collection

Curated collection of Agent Skills for Claude Code, Clawdbot, and other skills-compatible agents.

## What are Skills?

Skills are folders of instructions, scripts, and resources that agents load dynamically to improve performance on specialized tasks. They follow the open [Agent Skills](https://agentskills.io) standard.

## Skills

| Skill | Description | Source |
|-------|-------------|--------|
| [frontend-design](./frontend-design) | Production-grade frontend interfaces with distinctive aesthetics | Anthropic |
| [dev-browser](./dev-browser) | Browser automation with persistent page state (Playwright) | SawyerHood |
| [terraform](./terraform) | Terraform/OpenTofu modules, testing, CI/CD, security | Anton Babenko |
| [product-discovery](./product-discovery) | Discovery de produto com perguntas estruturadas antes de gerar PRD | Pip + Matheus |

## Usage

### With Claude Code
```bash
# Clone to your projects
git clone https://github.com/matheus3301/skills.git ~/.skills

# Reference in your project's .claude/settings.json
```

### With Clawdbot
```bash
# Clone to clawd workspace
git clone https://github.com/matheus3301/skills.git ~/clawd/skills-collection
```

## Contributing

Found a great skill? PRs welcome! Each skill should include:
- `SKILL.md` - Main skill file with frontmatter
- `SOURCE.md` - Attribution and original source link
- Any supporting scripts/resources

## License

Individual skills retain their original licenses. See each skill's folder for details.

---

Maintained by [@matheus3301](https://github.com/matheus3301)
