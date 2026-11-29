<picture>
  <source media="(prefers-reduced-motion: reduce) and (max-width: 767px)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-mobile-still.svg">
  <source media="(prefers-reduced-motion: reduce)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-still.svg">
  <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench-mobile.svg">
  <img src="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/4a3179f19b85563f1642b0319d0a000332f2b5fa/assets/workbench.svg" width="1120" alt="Tazwar, Software Engineer in Japan. A rubber duck nods atop a retro computer. Excellent listener. Zero PRs.">
</picture>

I’m a full-stack software engineer with seven years of experience building web and mobile products. I integrate LLM APIs into conversational features and publishing tools, including AI-assisted captions. I like being able to follow a bug all the way from a button tap to a server log.

[Portfolio](https://www.tazwar.me) · [LinkedIn](https://linkedin.com/in/tazwar9t6) · [Blog](https://www.tazwar.me/blogs) · [X](https://x.com/tazwar_96)

## Inside my workbench

<picture>
  <source media="(max-width: 767px)" srcset="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/main/assets/skills-mobile.svg">
  <img src="https://raw.githubusercontent.com/tazwar9t62/tazwar9t62/main/assets/skills.svg" width="1120" alt="An illustrated circuit board connects agent harnesses, agentic workflows and RAG to my web, API, mobile, delivery and testing tools. The full skills list is just below.">
</picture>

<details>
<summary><strong>Open the parts drawer</strong> · Full skills list</summary>

- **AI engineering** · LLM APIs, conversational AI, workflow automation, agent harnesses, agentic workflows, context engineering, retrieval-augmented generation (RAG), agent evaluation, Claude Code and OpenAI Codex.
- **Languages** · TypeScript, JavaScript, Go, Python and PHP.
- **Web** · React, Next.js, Vue, Angular, Redux, Zustand, TanStack Query, Apollo Client, Tailwind CSS, SCSS and Webpack.
- **APIs and data** · Node.js, NestJS, Express, Hono, REST APIs, GraphQL, PostgreSQL, MySQL, MongoDB, Redis, Supabase, Firebase and email integration with Resend.
- **Mobile** · React Native, Flutter and SwiftUI.
- **Cloud and delivery** · AWS, Cloudflare Workers, Cloudflare Pages, Cloudflare R2, Docker, Kubernetes, Linux, Git and CI/CD with GitHub Actions and Xcode Cloud.
- **Quality and observability** · Playwright, Storybook, Jest, Cypress, Sentry, Grafana and Cloudflare logs.
- **Product engineering** · Figma, accessible and bilingual interfaces, server-side rendering, caching, SEO, structured data, canonical URLs, dynamic sitemaps, team leadership and code review.

</details>

## How I think about AI systems

- **Agent harnesses.** What happens if a publish call succeeds just before the connection drops? With a durable record of tool calls and an API that honors idempotency keys, a retry can recover the result without publishing twice. [Workflow traces and replay](https://www.tazwar.me/blogs/autonomous-workflows-need-observability-more-than-personality)
- **Agentic workflows and evals.** I’d give a drafting agent a tool-call budget and require approval to publish. In one eval, the account token expires mid-task. Does the agent stop, keep the draft and ask for reconnection? Its trace should tell me. [Evaluating agent behavior](https://www.tazwar.me/blogs/agent-evaluation-becoming-ci-for-ai-products)
- **Agentic RAG.** For retrieval-augmented generation (RAG), I’d use hybrid retrieval over permitted sources to handle both exact error codes and paraphrased questions. If the evidence is weak after reranking, the agent gets one query rewrite before it reports the gap. I’d score retrieval recall and answer grounding separately. [Context engineering in practice](https://www.tazwar.me/blogs/context-engineering-replacing-prompt-engineering)

<details>
<summary><strong>The serious version. The duck insisted.</strong></summary>

- **Engineering leadership.** I led the three-person team responsible for the web interface. I worked with product and design on requirements, shaped the component architecture, integrated APIs and reviewed code.
- **Recruitment and research.** I built bilingual recruitment interfaces and improved page speed and SEO. On research applications, I worked across the stack on reminders, data exports, accessibility and production monitoring.
- **Social publishing.** I connected scheduling and caption workflows to third-party APIs and built a way for people to reconnect their accounts when access tokens expired.
- **Digital media and operations.** I tuned React rendering, server-side rendering and caching for high-traffic pages. After release, I used Grafana and Cloudflare logs to investigate production behavior.

</details>

Got a good bug story? Pull up a chair. [Say hello on LinkedIn →](https://linkedin.com/in/tazwar9t6)
