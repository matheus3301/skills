# Skills Collection

Curated collection of Agent Skills for Claude Code, Clawdbot, and other skills-compatible agents.

## What are Skills?

Skills are folders of instructions, scripts, and resources that agents load dynamically to improve performance on specialized tasks. They follow the open [Agent Skills](https://agentskills.io) standard.

## Skills

### 🎨 Design & Frontend

| Skill | Description | Source |
|-------|-------------|--------|
| [typography](./typography) | **Must-have!** Curated fonts - never use Arial/Times | Pip + Typewolf |
| [frontend-design](./frontend-design) | Production-grade interfaces with distinctive aesthetics | Anthropic |
| [theme-factory](./theme-factory) | Apply professional themes to artifacts | Anthropic |
| [react-best-practices](./react-best-practices) | React/Next.js best practices | Vercel |
| [beautiful-prose](./beautiful-prose) | Eloquent, vivid writing style | SHADOWPR0 |

### 🛠️ Development

| Skill | Description | Source |
|-------|-------------|--------|
| [context7](./context7) | **Must-have!** Up-to-date docs for any library via API | Context7 |
| [dhh-rails-style](./dhh-rails-style) | 37signals/DHH Rails conventions - REST, Hotwire, fat models | EveryInc/Marc Köhlbrugge |
| [dev-browser](./dev-browser) | Browser automation with Playwright | SawyerHood |
| [postgres-best-practices](./postgres-best-practices) | PostgreSQL/Supabase best practices | Supabase |
| [find-bugs](./find-bugs) | Bug detection with Sentry integration | Sentry |
| [stripe-best-practices](./stripe-best-practices) | Stripe integration patterns | Stripe |
| [terraform](./terraform) | Terraform/OpenTofu modules, testing, CI/CD | Anton Babenko |
| [deploy-with-coolify](./deploy-with-coolify) | Deploy Dockerfile-based GitHub applications to Matheus's VPS through Coolify | Matheus |
| [omp-orchestration](./omp-orchestration) | Launch and supervise persistent Oh My Pi workers from Codex | Matheus |
| [push-notification](./push-notification) | Send concise iPhone updates with Bark, useful images, and a link back to Codex | Matheus |

### 📋 Product & Process (Startup-in-a-Box)

| Skill | Description | Source |
|-------|-------------|--------|
| [startup-orchestrator](./startup-orchestrator) | **Master skill** - Orquestra todo o fluxo de produto | Pip + Matheus |
| [product-discovery](./product-discovery) | Discovery conversation before PRD generation | Pip + Matheus |
| [tech-lead](./tech-lead) | Stack, arquitetura e seleção de skills | Pip + Matheus |
| [internal-comms](./internal-comms) | Internal company communications | Anthropic |

### 📈 Marketing (by Corey Haines)

| Skill | Description |
|-------|-------------|
| [ab-test-setup](./ab-test-setup) | A/B testing setup and analysis |
| [analytics-tracking](./analytics-tracking) | Analytics implementation |
| [competitor-alternatives](./competitor-alternatives) | Competitor analysis |
| [copy-editing](./copy-editing) | Copy editing and refinement |
| [copywriting](./copywriting) | Marketing copywriting |
| [email-sequence](./email-sequence) | Email marketing sequences |
| [form-cro](./form-cro) | Form conversion optimization |
| [free-tool-strategy](./free-tool-strategy) | Free tool marketing strategy |
| [launch-strategy](./launch-strategy) | Product launch planning |
| [marketing-ideas](./marketing-ideas) | Marketing idea generation |
| [marketing-psychology](./marketing-psychology) | Psychology in marketing |
| [onboarding-cro](./onboarding-cro) | Onboarding flow optimization |
| [page-cro](./page-cro) | Landing page optimization |
| [paid-ads](./paid-ads) | Paid advertising strategy |
| [paywall-upgrade-cro](./paywall-upgrade-cro) | Paywall/upgrade optimization |
| [popup-cro](./popup-cro) | Popup conversion optimization |
| [pricing-strategy](./pricing-strategy) | Pricing strategy |
| [programmatic-seo](./programmatic-seo) | Programmatic SEO |
| [referral-program](./referral-program) | Referral program design |
| [schema-markup](./schema-markup) | SEO schema markup |
| [seo-audit](./seo-audit) | SEO auditing |
| [signup-flow-cro](./signup-flow-cro) | Signup flow optimization |
| [social-content](./social-content) | Social media content |

### 🎬 Media

| Skill | Description | Source |
|-------|-------------|--------|
| [youtube-transcript](./youtube-transcript) | Fetch YouTube video transcripts | Community |

## Usage

### With Claude Code
```bash
git clone https://github.com/matheus3301/skills.git ~/.skills
```

Then copy skills to your project:
```bash
cp -r ~/.skills/frontend-design .claude/skills/
cp -r ~/.skills/context7 .claude/skills/
```

### With Clawdbot
Skills are automatically available. Reference in `startup-orchestrator` for project setup.

## Must-Have Skills for Projects

| Project Type | Required Skills |
|--------------|-----------------|
| **Any project** | `context7`, `frontend-design`, `typography` |
| **Rails** | + `dhh-rails-style`, `postgres-best-practices` |
| **React/Next.js** | + `react-best-practices` |
| **With payments** | + `stripe-best-practices` |
| **Landing pages** | + `copywriting`, `page-cro` |

## Contributing

Found a great skill? PRs welcome! Each skill should include:
- `SKILL.md` - Main skill file with frontmatter
- `SOURCE.md` - Attribution and original source link

## License

Individual skills retain their original licenses. See each skill's folder for details.

---

Maintained by [@matheus3301](https://github.com/matheus3301)
