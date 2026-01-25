---
name: typography
description: "Escolher fontes de qualidade para projetos web. Usar quando: iniciar um projeto, definir design system, ou quando perceber fonte padrão/feia. NUNCA usar fontes do sistema (Arial, Times, etc). Sempre escolher fonte adequada ao contexto do projeto."
---

# Typography

Skill para escolher e aplicar fontes de qualidade em projetos web.

## Regra de Ouro

**NUNCA** usar fontes padrão do sistema:
- ❌ Arial, Helvetica
- ❌ Times New Roman
- ❌ Georgia (exceto se intencional)
- ❌ Sans-serif genérico

**SEMPRE** escolher uma fonte com personalidade adequada ao projeto.

## Top 15 Fontes Recomendadas

### Sans-Serif (Moderna, Clean)

| Fonte | Uso Ideal | Google Fonts |
|-------|-----------|--------------|
| **Inter** | UI, Apps, SaaS, Tech | [Link](https://fonts.google.com/specimen/Inter) |
| **Plus Jakarta Sans** | Startups, Modern, Friendly | [Link](https://fonts.google.com/specimen/Plus+Jakarta+Sans) |
| **DM Sans** | Clean, Geometric, Minimal | [Link](https://fonts.google.com/specimen/DM+Sans) |
| **Outfit** | Contemporary, Versatile | [Link](https://fonts.google.com/specimen/Outfit) |
| **Space Grotesk** | Tech, Futuristic, Bold | [Link](https://fonts.google.com/specimen/Space+Grotesk) |
| **Bricolage Grotesque** | Quirky, Character, Unique | [Link](https://fonts.google.com/specimen/Bricolage+Grotesque) |

### Serif (Elegante, Editorial)

| Fonte | Uso Ideal | Google Fonts |
|-------|-----------|--------------|
| **Playfair Display** | Luxury, Romance, Editorial | [Link](https://fonts.google.com/specimen/Playfair+Display) |
| **Instrument Serif** | Modern Editorial, Sophisticated | [Link](https://fonts.google.com/specimen/Instrument+Serif) |
| **Fraunces** | Quirky, Warm, Friendly Luxury | [Link](https://fonts.google.com/specimen/Fraunces) |
| **Libre Baskerville** | Classic, Books, Long Text | [Link](https://fonts.google.com/specimen/Libre+Baskerville) |
| **Source Serif Pro** | Professional, Reading | [Link](https://fonts.google.com/specimen/Source+Serif+Pro) |

### Display (Headlines, Impact)

| Fonte | Uso Ideal | Google Fonts |
|-------|-----------|--------------|
| **Syne** | Bold, Creative, Artistic | [Link](https://fonts.google.com/specimen/Syne) |
| **Unbounded** | Modern, Rounded, Fun | [Link](https://fonts.google.com/specimen/Unbounded) |
| **Cabinet Grotesk** | Contemporary, Impactful | (Premium - usar Outfit) |

### Monospace (Code, Tech)

| Fonte | Uso Ideal | Google Fonts |
|-------|-----------|--------------|
| **JetBrains Mono** | Code, Dev, Terminal | [Link](https://fonts.google.com/specimen/JetBrains+Mono) |
| **Fira Code** | Code com Ligatures | [Link](https://fonts.google.com/specimen/Fira+Code) |

## Contexto → Fonte

| Contexto do Projeto | Fonte Principal | Fonte Secundária |
|---------------------|-----------------|------------------|
| **SaaS / App** | Inter | - |
| **Startup Moderna** | Plus Jakarta Sans | - |
| **E-commerce Luxo** | Playfair Display | Inter |
| **Blog / Editorial** | Instrument Serif | DM Sans |
| **Romântico / Casamento** | Playfair Display | Inter |
| **Tech / Dev Tools** | Space Grotesk | JetBrains Mono |
| **Fintech** | DM Sans | - |
| **Saúde / Wellness** | Outfit | - |
| **Criativo / Agência** | Syne | DM Sans |
| **Minimalista** | Inter | - |
| **Friendly / Fun** | Bricolage Grotesque | - |

## Como Implementar

### Rails (com Google Fonts)

```erb
<%# app/views/layouts/application.html.erb %>
<head>
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap" rel="stylesheet">
</head>
```

### Tailwind CSS v4

```css
/* app/assets/tailwind/application.css */
@import "tailwindcss";

@theme {
  --font-sans: "Inter", ui-sans-serif, system-ui, sans-serif;
  --font-display: "Playfair Display", serif;
}
```

### Tailwind CSS v3

```js
// tailwind.config.js
module.exports = {
  theme: {
    fontFamily: {
      sans: ['Inter', 'ui-sans-serif', 'system-ui'],
      display: ['Playfair Display', 'serif'],
    },
  },
}
```

### CSS Puro

```css
:root {
  --font-sans: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  --font-display: 'Playfair Display', Georgia, serif;
}

body {
  font-family: var(--font-sans);
}

h1, h2, h3 {
  font-family: var(--font-display);
}
```

## Pairings Clássicos

| Display | Body | Vibe |
|---------|------|------|
| Playfair Display | Inter | Elegante + Moderno |
| Syne | DM Sans | Bold + Clean |
| Instrument Serif | Plus Jakarta Sans | Editorial + Friendly |
| Space Grotesk | Inter | Tech + Readable |
| Fraunces | Outfit | Warm + Contemporary |

## Checklist de Projeto

Ao iniciar um projeto:

- [ ] Definir contexto/vibe do projeto
- [ ] Escolher fonte principal (body)
- [ ] Escolher fonte display (headlines) - opcional
- [ ] Adicionar ao `<head>` com preconnect
- [ ] Configurar no Tailwind ou CSS
- [ ] Definir pesos necessários (400, 500, 600, 700)
- [ ] Testar em mobile

## Performance Tips

1. **Preconnect** sempre:
```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
```

2. **Limitar pesos** - só o necessário (não carregar 9 pesos)

3. **display=swap** - texto visível enquanto carrega

4. **Subset** se possível - só caracteres latinos

## Fontes Premium (Pagas) - Alternativas Free

| Premium | Alternativa Gratuita |
|---------|---------------------|
| Graphik | Inter |
| GT Walsheim | Plus Jakarta Sans |
| Tiempos | Instrument Serif |
| Söhne | DM Sans |
| Apercu | Space Grotesk |

---

*Fonte: Curadoria baseada em Typewolf, Google Fonts e tendências 2024-2026*
