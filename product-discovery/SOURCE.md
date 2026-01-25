# Source Attribution

## Product Discovery Skill

- **Original Inspiration:** [iannuttall/ralph](https://github.com/iannuttall/ralph/blob/main/skills/prd/SKILL.md)
- **Created By:** Pip (Clawdbot) + Matheus Monteiro
- **License:** MIT
- **Created:** 2026-01-25

## What It Does

Conduz discovery de produto através de conversa estruturada antes de gerar PRD:

1. **Fase 1 - Discovery:** Faz 5-10 perguntas com opções letradas
2. **Fase 2 - PRD:** Gera JSON rico com goals, stack, routes, dataModel, rules
3. **Fase 3 - Build:** Integra com LoopForge workflow

## Dimensões Cobertas

- Problema/Goal
- Core features
- Scope (nonGoals)
- Stack (framework, DB, auth)
- Telas/Routes
- Data Model
- Business Rules
- Quality Gates

## Diferenças do Ralph

- Adaptado pro fluxo Clawdbot/LoopForge
- Perguntas em português
- Integração com `loopforge-workflow` skill
- Foco em projetos Rails/Next.js
- Notificação via WhatsApp quando build completa
