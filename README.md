<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 767px)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-mobile-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-still.svg">
  <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-mobile.svg">
  <img src="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench.svg" width="1120" alt="Tazwar, Software Engineer in Japan. A rubber duck nods atop a retro computer. Excellent listener. Zero PRs.">
</picture>

I’m a full-stack software engineer with seven years of experience building web and mobile products. I’ve led engineering teams, written asynchronous Python APIs, and investigated why scheduled posts went out of order in an AI-assisted publishing workflow. That last one taught me to ask for the event timeline when someone says “the request succeeded.”

[Portfolio](https://www.tazwar.me) · [Blog](https://www.tazwar.me/blogs) · [LinkedIn](https://linkedin.com/in/tazwar9t6) · [X](https://x.com/tazwar_96)

## What would you check first?

Seven questions from my work and my writing. A different one opens each day in Japan. Pick a question or use **Next →** to turn the page.

<!-- skills-carousel:start -->
<!-- card:agents -->
<details name="skills" open>
<summary><strong>Agent harnesses</strong> · Who gets to press Publish?</summary>

<p id="case-agents"><code>approved draft v2 → edited draft v3</code></p>

I’ve built AI-assisted caption and scheduling features. For an agent harness, I’d checkpoint the approved draft version and destination, then enforce that approval in the publish tool. My eval would edit the caption and resume the run. The trace should show the agent asking again before it makes a publish call.

**In play** · LLM APIs, typed tool calls, scoped permissions, agent evaluation. [How I evaluate agent behavior](https://www.tazwar.me/blogs/agent-evaluation-becoming-ci-for-ai-products)

[← Previous](#user-content-case-operations) · 1 of 7 · [Next →](#user-content-case-retrieval)

</details>

<!-- card:retrieval -->
<details name="skills">
<summary><strong>Agentic RAG</strong> · The citation is real. Is it the right one?</summary>

<p id="case-retrieval"><code>right paragraph → expired policy</code></p>

For retrieval-augmented generation, I’d filter by access and effective date before hybrid retrieval and reranking. The agent gets one query rewrite if the evidence is thin, then it has to surface the gap. I’d score retrieval and grounding separately. Did the search find the policy in force? Does that passage actually support the answer?

**In play** · Context engineering, keyword and vector search, retrieval recall, answer grounding. [How I think about context](https://www.tazwar.me/blogs/context-engineering-replacing-prompt-engineering)

[← Previous](#user-content-case-agents) · 2 of 7 · [Next →](#user-content-case-delivery)

</details>

<!-- card:delivery -->
<details name="skills">
<summary><strong>Event delivery</strong> · The request timed out. Did the post go live?</summary>

<p id="case-delivery"><code>publish → timeout → retry?</code></p>

I’ve investigated publishing-order and cache-state defects across queues and external APIs. A timeout only tells me our client stopped waiting. If the provider honors idempotency keys, I’d retry with the same key. Otherwise I’d record the outcome as unknown and reconcile it against the provider’s history before issuing another publish.

**In play** · NestJS, Redis, Amazon SQS, EventBridge, webhooks. [Notes on workflow traces and replay](https://www.tazwar.me/blogs/autonomous-workflows-need-observability-more-than-personality)

[← Previous](#user-content-case-retrieval) · 3 of 7 · [Next →](#user-content-case-data)

</details>

<!-- card:data -->
<details name="skills">
<summary><strong>API contracts</strong> · You changed an earlier answer. Which choices still count?</summary>

<p id="case-data"><code>new location → old station ID</code></p>

I built async APIs for a branching questionnaire where each location determined the available stations. A station ID can be valid in the database and invalid for the current answer. I’d enforce that relationship on the server and test it by changing the location immediately before submitting.

**In play** · FastAPI, Pydantic, async SQLAlchemy, PostgreSQL, Alembic.

[← Previous](#user-content-case-delivery) · 4 of 7 · [Next →](#user-content-case-web)

</details>

<!-- card:web -->
<details name="skills">
<summary><strong>Web architecture</strong> · Which URL owns the Japanese version?</summary>

<p id="case-web"><code>one listing → two languages</code></p>

On a bilingual recruitment platform, I built server-rendered pages, canonical routes, structured data and dynamic sitemaps. My regression test would warm the cache in one language, request the other, and compare the rendered copy, canonical URL and sitemap entry. All three should describe the same page.

**In play** · Next.js, React, TypeScript, caching, technical SEO, Playwright.

[← Previous](#user-content-case-data) · 5 of 7 · [Next →](#user-content-case-mobile)

</details>

<!-- card:mobile -->
<details name="skills">
<summary><strong>Mobile releases</strong> · Who’s still running last month’s app?</summary>

<p id="case-mobile"><code>new API → installed app</code></p>

I’ve connected React Native screens to a GraphQL backend and supported releases through both app stores. The API can change today while a user keeps the old binary for weeks. Before retiring a field, I’d run the last released client’s queries against the new schema and check which versions still request it.

**In play** · React Native, Apollo Client, NestJS, Xcode Cloud, fastlane.

[← Previous](#user-content-case-web) · 6 of 7 · [Next →](#user-content-case-operations)

</details>

<!-- card:operations -->
<details name="skills">
<summary><strong>Production</strong> · The reminder job is green. Where’s the email?</summary>

<p id="case-operations"><code>job finished ≠ email received</code></p>

I’ve supported reminder workflows from staging through production. I’d follow one reminder from its scheduled time to the worker log, then to the email provider’s receipt. That distinguishes a scheduler that never fired from a delivery the provider accepted. Each finding sends the investigation to a different place.

**In play** · Cloudflare Workers, PostgreSQL, Resend, Grafana, structured logs.

[← Previous](#user-content-case-mobile) · 7 of 7 · [Next →](#user-content-case-agents)

</details>
<!-- skills-carousel:end -->

<details>
<summary><strong>Browse the full skills index</strong></summary>

- **AI systems and development** · LLM API integration, conversational AI, Amazon Bedrock, agent harnesses, agentic workflows, tool calling, context engineering, retrieval-augmented generation (RAG), agent evaluation, Claude Code and OpenAI Codex.
- **Languages and interfaces** · TypeScript, JavaScript, Python, Go, PHP, Dart, HTML and CSS. React, Next.js, Vue, Angular, Redux, Zustand, TanStack Query, Tailwind CSS, Sass/SCSS, Bootstrap, shadcn/ui, Ant Design, Chart.js and Webpack.
- **Services and data** · Node.js, NestJS, Express, Hono, FastAPI, Pydantic, async SQLAlchemy, Alembic, REST APIs, GraphQL, Apollo Client, PostgreSQL, MySQL, MongoDB, Redis, Supabase and Firebase. Request validation, schema migrations and API compatibility.
- **Cloud and infrastructure** · AWS (ECS, S3, RDS, VPC, SQS, EventBridge, Cognito, STS and Bedrock), Google Cloud (GCP), Cloudflare Workers, Pages and R2, Docker, Docker Compose, Kubernetes, Terraform, Terragrunt and Linux.
- **Mobile and delivery** · React Native, Flutter, SwiftUI, Android and iOS. Git, GitHub Actions, Xcode Cloud, CI/CD, fastlane, Google Play Console and App Store Connect.
- **Integrations** · Webhooks, LINE Messaging API, LIFF, Meta APIs, Slack API and Resend.
- **Quality and observability** · Playwright, Jest, Cypress, Storybook, Postman, Sentry, Grafana and Cloudflare logs.
- **Product engineering** · Figma, accessibility, bilingual interfaces, server-side rendering, caching, SEO, structured data, canonical routing and dynamic sitemaps. Technical design, cross-functional delivery, code review and mentoring.

</details>

<details>
<summary><strong>The serious version. The duck insisted.</strong></summary>

I’ve led engineers through architecture decisions and code reviews while staying hands-on with the systems we shipped. My work includes modernizing a recruitment interface from Vue 2 to Vue 3, building research reminders and data exports across the stack, and supporting search, rendering performance and production fixes on high-traffic media sites.

</details>

Got a good bug story? Pull up a chair. [Say hello on LinkedIn →](https://linkedin.com/in/tazwar9t6)
