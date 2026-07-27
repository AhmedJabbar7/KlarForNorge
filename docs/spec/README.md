# KlarForNorge — Sitemap & Specification Files

This directory contains machine-readable specification files that serve as the **single source of truth** for building KlarForNorge. These files are designed to be easily parsed by AI, developers, and code generation tools.

## 📁 Files Overview

### 1. `routes.manifest.json`
**Purpose:** Canonical route map defining all pages, paths, authentication requirements, i18n configuration, and SEO metadata.

**Use cases:**
- Generate Next.js routes and middleware
- Configure authentication guards
- Set up i18n routing
- Generate navigation menus
- Configure SEO metadata

**Key sections:**
- `routes[]` — Complete list of all routes with metadata
- `i18n` — Internationalization configuration
- `authLevels` — Authentication level definitions
- `areas` — Application area definitions

---

### 2. `content.models.json`
**Purpose:** Database schema and content models for all entities (users, questions, lessons, mocks, sessions, progress).

**Use cases:**
- Generate Prisma/Drizzle schema
- Create TypeScript types
- Build admin CRUD interfaces
- Design API endpoints
- Set up database migrations

**Key sections:**
- `models[]` — All database tables with fields and types
- `relationships[]` — Foreign key relationships
- Field metadata (types, constraints, defaults)

---

### 3. `paywall.rules.json`
**Purpose:** Freemium gating rules, paywall configuration, and subscription logic.

**Use cases:**
- Implement route protection middleware
- Configure paywall triggers
- Set up upsell prompts
- Define free vs paid features
- Configure Stripe integration

**Key sections:**
- `freemium.free` — Free tier features and limits
- `freemium.paid` — Premium features and subscription tiers
- `paywall.triggerRoutes` — Routes that trigger paywall
- `middleware.rules` — Server-side protection rules
- `upsellTriggers` — In-app upgrade prompts

---

### 4. `analytics.events.json`
**Purpose:** Analytics events, tracking configuration, and KPI definitions.

**Use cases:**
- Implement event tracking
- Configure analytics provider (Plausible/GA4)
- Set up conversion funnels
- Define KPI dashboards
- Track user behavior

**Key sections:**
- `events[]` — All trackable events with properties
- `kpis` — KPI definitions and metrics
- `implementation` — Client/server tracking setup

---

### 5. `navigation.config.json`
**Purpose:** Navigation structure, menus, and UI configuration for all user-facing areas.

**Use cases:**
- Build navigation components
- Generate menus dynamically
- Configure breadcrumbs
- Set up quick actions
- Define empty states

**Key sections:**
- `navigation.marketing` — Public site navigation
- `navigation.app` — Authenticated app navigation
- `navigation.admin` — Admin CMS navigation
- `quickActions` — Floating action buttons
- `contextualMenus` — Context-specific actions

---

### 6. `sitemap.mermaid`
**Purpose:** Visual sitemap diagram in Mermaid format.

**Use cases:**
- View site structure visually
- Share with stakeholders
- Document user flows
- Plan development phases

**View online:** Paste contents into [Mermaid Live Editor](https://mermaid.live)

---

### 7. `sitemap.xml`
**Purpose:** SEO sitemap template for search engines.

**Use cases:**
- Generate production sitemap.xml
- Configure next-sitemap
- Submit to Google Search Console
- Define crawl priorities

**Note:** Replace `{DOMAIN}` with actual domain before deployment.

---

## 🚀 Usage Guidelines

### For Developers
1. **Start here** when implementing new features
2. **Update these files** when adding routes, models, or features
3. **Generate code** from these specs using scripts or AI
4. **Keep in sync** with actual implementation

### For AI Assistants
1. **Read these files first** before generating code
2. **Follow the structure** defined in manifests
3. **Maintain consistency** across all generated code
4. **Update specs** when requirements change

### For Project Planning
1. **Reference routes.manifest.json** for feature scope
2. **Use sitemap.mermaid** for visual planning
3. **Check paywall.rules.json** for monetization logic
4. **Review analytics.events.json** for tracking needs

---

## 🔄 Maintenance

### When to Update

**routes.manifest.json:**
- Adding/removing pages
- Changing authentication requirements
- Modifying i18n configuration
- Updating SEO metadata

**content.models.json:**
- Adding new database tables
- Modifying field types or constraints
- Adding relationships
- Changing data structure

**paywall.rules.json:**
- Adjusting free/paid features
- Adding paywall triggers
- Modifying subscription tiers
- Changing pricing

**analytics.events.json:**
- Adding new tracking events
- Modifying event properties
- Defining new KPIs
- Changing analytics provider

**navigation.config.json:**
- Adding menu items
- Changing navigation structure
- Adding quick actions
- Modifying user flows

**sitemap.mermaid:**
- Major structural changes
- New user flows
- Feature additions/removals

**sitemap.xml:**
- Adding indexable pages
- Changing SEO priorities
- Updating change frequencies

---

## 📋 Version Control

- **Schema Version:** All files include `schemaVersion` field
- **Last Updated:** Track changes with `lastUpdated` field
- **Git History:** Commit changes with descriptive messages
- **Breaking Changes:** Increment schema version for breaking changes

---

## 🛠️ Code Generation Examples

### Generate Next.js Routes
```bash
# Read routes.manifest.json and generate app/ directory structure
node scripts/generate-routes.js
```

### Generate Prisma Schema
```bash
# Read content.models.json and generate schema.prisma
node scripts/generate-schema.js
```

### Generate TypeScript Types
```bash
# Generate types from content.models.json
node scripts/generate-types.js
```

### Generate Sitemap
```bash
# Generate sitemap.xml from routes.manifest.json
node scripts/generate-sitemap.js
```

---

## 📖 Related Documentation

- **Product Brief:** `../PRODUCT_BRIEF.md` — High-level product requirements
- **Tech Stack:** See `routes.manifest.json` for recommended technologies
- **User Flows:** See `sitemap.mermaid` for visual flows
- **API Spec:** (To be added) OpenAPI specification for API endpoints

---

## ✅ Validation

Before deploying, validate that:
- [ ] All routes in `routes.manifest.json` are implemented
- [ ] Database schema matches `content.models.json`
- [ ] Paywall rules in `paywall.rules.json` are enforced
- [ ] Analytics events in `analytics.events.json` are tracked
- [ ] Navigation in `navigation.config.json` is functional
- [ ] SEO sitemap is generated and submitted

---

## 🤝 Contributing

When proposing changes:
1. Update relevant spec files first
2. Discuss structural changes in issues/PRs
3. Keep specs in sync with implementation
4. Document breaking changes
5. Update this README if adding new spec files

---

**Last Updated:** 2025-10-24  
**Schema Version:** 1.0  
**Maintained By:** KlarForNorge Development Team

