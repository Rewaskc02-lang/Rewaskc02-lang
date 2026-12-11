# ![Rewas Khatri | Backend & Applied AI](./assets/profile-hero.svg)

**Kubernetes Headlamp contributor · Open to backend and applied AI internships**

I’m a B.Tech Computer Science (AI & ML) student at Mirai School of Technology. I build Node.js and Python systems with a focus on what happens when data is missing, a dependency fails, or an AI tool touches a real workflow.

[Open source](#open-source--kubernetes-headlamp) · [Selected projects](#selected-projects) · [LinkedIn](https://www.linkedin.com/in/rewas-khatri-5ab924380/) · [Portfolio on Contra](https://contra.com/rewas_khatri_me3gf8lw/work)

## Available for paid AI data and evaluation projects

I coordinate a four-person team available for remote project work. We’re interested in paid pilots for training-data preparation and QA, rubric-based LLM response scoring, and testing AI agent workflows. We can discuss a small batch with written acceptance criteria and one point of contact for progress and delivery.

For project inquiries, [message Rewas on LinkedIn](https://www.linkedin.com/in/rewas-khatri-5ab924380/) with the task, estimated volume, timeline, and budget.

## Available for paid website and web application builds

I coordinate a four-person team for custom builds, from requirements, sitemaps and wireframes through responsive frontend development, REST APIs, databases and integrations. Depending on scope, we can include CMS setup, authentication, admin workflows, checkout and payment webhooks, analytics, and technical SEO.

We agree on written acceptance criteria before development. You can review a staging preview and sign off on agreed browser, accessibility and integration checks before launch. Handover includes the source repository, deployment instructions and an account ownership checklist. Maintenance can be scoped separately.

Examples include [StayNest’s booking flows](https://github.com/Rewaskc02-lang/staynest), [CartOrchestrator’s payment integration](https://github.com/Rewaskc02-lang/CartOrchestrator), and [the live KookHealth demo](https://cookhealth.onrender.com/). For a paid project or agency partnership, [message Rewas on LinkedIn](https://www.linkedin.com/in/rewas-khatri-5ab924380/) with your scope, launch date and budget range.

## Open source · Kubernetes Headlamp

**Four merged upstream fixes** across the Go backend and TypeScript frontend:

- **Helm API:** Returned an empty list instead of `null` when no charts match or no repositories are configured, keeping the response shape consistent. [#8969](https://github.com/kubernetes-sigs/headlamp/pull/8969)
- **Kubernetes resource views:** Handled missing Pod and Namespace status fields in the resource map and namespace list. [#9129](https://github.com/kubernetes-sigs/headlamp/pull/9129) · [#9128](https://github.com/kubernetes-sigs/headlamp/pull/9128)
- **Notifications:** Corrected React hook dependencies. [#7966](https://github.com/kubernetes-sigs/headlamp/pull/7966)

Also merged: [krkn](https://github.com/krkn-chaos/krkn/pull/1616) fixed pod disruption counts with excluded labels; [Job Radar](https://github.com/Yacine-DH/job-radar/pull/43) made worker outages visible in the tailoring queue.

## Selected projects

### CartOrchestrator · AI checkout with server-side controls

Gemini interprets the shopper’s request; the Express backend handles prices, discounts, and order state. The backend verifies Razorpay webhooks and records order events for auditability. Built with Node.js, MongoDB, and WebSockets.

[Source and architecture](https://github.com/Rewaskc02-lang/CartOrchestrator) · [Contra case study](https://contra.com/p/M6vMv6Q6-cart-orchestrator-is-an-autonomous-e-commerce)

### KookHealth · AI recipe finder and photo scanner

An Express app that turns available ingredients into recipe ideas and estimates nutrition from meal photos. Gemini calls stay on the server.

[Live demo on Render](https://cookhealth.onrender.com/) · [Source](https://github.com/Rewaskc02-lang/Kookhealth) · [Contra case study](https://contra.com/p/qcOPrbQb-kook-health-is-an-ai-powered-recipe)

### Signalpost · Auditable company-record lookups

An asynchronous Python pipeline that reconciles records from Norway’s public company registries, returns facts with source links and dates, and tracks changes in SQLite.

[Source and pipeline design](https://github.com/Rewaskc02-lang/Signal_post)
