# ImaAppweb — Design Direction
## Master Creative Spec for Coding Agent Implementation

**Purpose of this document:** Lock the visual identity and art direction *before* code is written, ensuring all builds represent authentic implementation rather than improvisation. Coding agents must strictly follow these choices and not introduce generic defaults.

---

## 0. The Concept: "The Operator's Register"

ImaAppweb's real differentiator is that they did not start as an AI vendor pitching AI — they originated as a multi-department operating firm: advertising, design, website development, and digital marketing. They operated a travel company, a hospitality company, a real-estate firm, and clinic partnerships, engineering systems from the inside out. That is a working-operator's history, not a startup pitch deck.

The design must feel like **an authentic operations register / case file made presentable** — the kind of structured internal ledger a serious, operations-led firm keeps — not a generic SaaS marketing page. This gives every subsequent decision (typography, color, layout, rhythm) an intentional, functional origin.

### Anti-Cliché Prohibitions (Rejected Directions):
1. **No Cream-Serif Startup Tropes:** A warm cream background paired with a high-contrast display serif headline is the most common AI-generated website tell. It is strictly rejected. Source Serif 4 must be set at structured editorial ratios, never decorative flourishes.
2. **No Soft Dropshadow Cards:** Rounded cards floating with soft, blurry grey shadows across endless 8-section grids are rejected.
3. **No Decorative Docket Rails:** Numbered docket devices are permitted only where they reflect real, sequential operational progression (e.g., Team $\to$ Diagnosis $\to$ Architecture $\to$ Execution).
4. **No Per-Section Fade/Slide-Up Animations:** Gratuitous entrance animations on every viewport scroll are strictly forbidden.

---

## 1. Color Palette: The Ledger System

> **Official Palette Rule:** The previous brand dual-theme palette (`#086d77` Teal / `#5ecbd6` Cyan / `#0a0f1d` Obsidian) is **officially retired**. All components, surfaces, text, borders, and interactive states across the website must strictly use the **Ledger Palette** below.

| Token | Hex Value | Semantic Role in The Operator's Register |
| :--- | :--- | :--- |
| `--paper` | `#EFEBE0` | **Base working-paper background** in light mode; secondary text/rules in dark mode. Non-sterile, functional, tactile paper tone. |
| `--ink` | `#141A2E` | **Primary text & dark surfaces**. Deep, archival document ink. Serves as the primary background in dark mode / dark sections. |
| `--brass` | `#A9812C` | **Primary accent**. Ledger-stamp brass used for active tabs, docket numerals, hairline rule highlights, and focus indicators. |
| `--oxide` | `#8C3A2C` | **Secondary accent (Action & Seal)**. Used strictly for the primary CTA action button and certification seal — spent with extreme discipline, nowhere else. |
| `--slate` | `#5B6472` | **Secondary / muted text**, captions, metadata, table subtext. |
| `--line` | `#C7BFAC` | **Hairline rules**, dividers, card outlines, table borders (`#2A324B` on dark ink surfaces). |

### Surface Inversion (Dual-Theme Standard):
- **Light Mode (Default):**
  - Page Background: `--paper` (`#EFEBE0`)
  - Primary Text: `--ink` (`#141A2E`)
  - Secondary Text: `--slate` (`#5B6472`)
  - Borders & Rules: `--line` (`#C7BFAC`)
  - Primary CTA: `--oxide` (`#8C3A2C`)
  - Active Accents: `--brass` (`#A9812C`)
- **Dark Mode / Deep Document Surfaces:**
  - Page Background: `--ink` (`#141A2E`)
  - Primary Text: `--paper` (`#EFEBE0`)
  - Secondary Text: `--slate` (`#8B95A5`)
  - Borders & Rules: Deep Rule (`#2A324B` / `#364163`)
  - Primary CTA: `--oxide` (`#8C3A2C` / hover: `#9E4535`, text: `--paper`)
  - Active Accents: `--brass` (`#A9812C`)

*Never introduce a third, unrelated palette (such as pure cyan, purple, or generic grey).*

### Logo Color Exception (`--logo-color`)

The ImaAppweb brand logo retains its designated turquoise color (`#58C4C3`).

This color is reserved exclusively for the official ImaAppweb logo and its approved brand-mark variations. It is not part of the website's functional Ledger Palette.

| Token | Hex Value | Scope & Restrictions |
| :--- | :--- | :--- |
| `--logo-color` | `#58C4C3` | **Official ImaAppweb logo only.** Brand-identity exception; never a general UI accent. |

**Mandatory Restrictions on `--logo-color` (`#58C4C3`):**
- It must never be reused for CTA buttons, navigation highlights, headings, decorative accents, cards, borders, status indicators, interactive states, or background surfaces.
- It must not replace `--brass` (`#A9812C`) or `--oxide` (`#8C3A2C`).
- It must not be included in generic UI color utilities.
- Do not recolor the existing logo, and do not introduce additional variations of this color.
- All non-logo interface elements must strictly follow the official six-color Ledger Palette.
- The retired Teal (`#086D77`) / Cyan (`#5ECBD6`) / Obsidian (`#0A0F1D`) palette remains discontinued for website UI usage; the logo exception does not reinstate the previous brand color system.

---

## 2. Typography Hierarchy

- **Display & Headings:** **Source Serif 4** — structured, editorial, authoritative. Headlines are set at a disciplined type scale (1.25–1.33 ratio), tight leading (`leading-tight` to `leading-snug`), with generous tracking applied only at display sizes.
- **Body & Functional UI:** **IBM Plex Sans** — functional, enterprise consultancy register (positioning alongside IBM Consulting / Deloitte Digital).
- **Two Type Families Only:** Numerals use the same Source Serif 4 as headlines, ensuring dockets and metrics read as part of the primary document rather than external UI chrome.
- **Line Length:** Body line length is constrained under 80 characters. Copy sits in a single, legible column.
- **Fluid Clamps:** Typography scales smoothly using the fluid clamp utility classes defined in `05_design_system.md` (`text-editorial-hero`, `text-editorial-h1`, `text-editorial-h2`, `text-editorial-lead`, `text-editorial-body`).

### Strict Prohibitions & Clarifications (§2 & §7 Reconciled):
1. **Sentence Case Throughout:** ALL-CAPS eyebrow labels and all-caps section badges are **strictly forbidden**. Use natural sentence case for labels (e.g., *"Ai growth platform"*, *"Impact metrics"*, *"Operational register"*).
2. **No Middle-Dot Chains:** Ban middle-dot meta strings (e.g. *"Advertising · Marketing · Technology"*).
3. **No Monospace Eyebrows:** Ban monospace fonts for section tags or dates.
4. **No Single-Word Color Highlights:** Do not isolate a single word inside a headline with italic, gold, or gradient accents.

---

## 3. CTA & Action Buttons (Standard Across Site)

All interactive buttons across the site must follow a single, unified styling hierarchy. Never use multi-color gradients or trailing arrow icons on CTAs.

### Primary CTA (Solid Oxide Standard)
- **Light Mode:**
  - Background: Solid oxide `bg-[#8C3A2C]` (hover: `hover:bg-[#732F23]`)
  - Text: High-contrast paper `text-[#EFEBE0] font-bold`
  - Shadow: Subtle warm depth `shadow-md shadow-[#8C3A2C]/20`
- **Dark Mode:**
  - Background: Solid oxide `dark:bg-[#8C3A2C]` (hover: `dark:hover:bg-[#9E4535]`)
  - Text: High-contrast paper `dark:text-[#EFEBE0] font-bold`
  - Shadow: `dark:shadow-[0_0_20px_rgba(140,58,44,0.3)]`
- **Shape & Ergonomics:** `rounded-xl`, minimum touch target height **44px–48px** (`px-6 py-3.5`), active pressed state `active:scale-[0.98]`, `transition-all duration-200`.

### Secondary CTA (Outline / Archival Standard)
- **Border:** Hairline rule `border border-[#C7BFAC] dark:border-[#2A324B]`
- **Background:** Transparent (hover: `hover:bg-[#141A2E]/[0.05] dark:hover:bg-[#EFEBE0]/[0.05]`)
- **Text:** `text-[#141A2E] dark:text-[#EFEBE0] font-semibold rounded-xl`

### Strict Rules on Trailing Arrows & Icons (§2, §3 & §7 Reconciled):
1. **NO Arrows on Action Buttons:** Trailing arrow icons (`<ArrowRight />`, `<ChevronRight />`, `->`, `→`) are **strictly prohibited** on primary and secondary action buttons. The button itself is the action.
2. **Arrows Restricted Strictly to Micro-Links:** Trailing directional arrows (`→`) are permitted **only on inline textual micro-links** (e.g., *"Read case study →"*, *"Explore archive →"*).
3. **Button Copy:** Concise, sentence case action phrases (e.g., *"Request a systems diagnostic"*, *"Start transformation"*, *"Book demo"*, *"Talk to us"*). Never use generic phrases like *"Click here"* or *"Learn more"*.

---

## 4. Hero Right-Side Showcase Architecture Card (Landing & Service Standard)

When designing two-column Hero sections across service, agency, and regional landing pages, the right column must never be left empty, nor filled with generic text bullet lists or stock illustration clips. It must feature a concrete, operator-grade **Architecture Showcase Card** (as established in `/pricing`).

### Engineering & Visual Requirements:
1. **Adaptive Dual-Theme Container:**
   - **Light Mode:** Archival card surface `bg-[#EFEBE0]/95 border border-[#C7BFAC] text-[#141A2E] shadow-sm`
   - **Dark Mode:** Deep ink surface `dark:bg-[#141A2E]/95 dark:border-[#2A324B] dark:text-[#EFEBE0] dark:shadow-xl`
   - **Container:** `backdrop-blur-md rounded-2xl p-5 sm:p-6 text-left max-w-[440px] w-full transition-colors`
   - **Subtle Ambient Halo:**
     ```html
     <div className="relative w-full max-w-[440px]">
       <div className="absolute -inset-1 bg-[#A9812C]/10 rounded-3xl blur-lg opacity-50 pointer-events-none" />
       <div className="relative rounded-2xl border ...">...</div>
     </div>
     ```
   - **Official Token Mapping (Landing & Hero Surfaces):**
     - **Page background:** `--paper` (`#EFEBE0`)
     - **Primary CTA:** `--oxide` (`#8C3A2C`)
     - **Official logo:** `--logo-color` (`#58C4C3`) *(brand-identity exception reserved exclusively for the official ImaAppweb logo, never a general UI accent)*
2. **Mobile Visibility Rule:**
   - **`hidden lg:block` is strictly prohibited.**
   - The card must remain visible on mobile viewports, stacking naturally beneath the hero copy (`w-full flex justify-center lg:justify-end mt-6 lg:mt-0`).

3. **Parent Hero Section Background:**
   - Light Mode: `bg-[#EFEBE0]` with subtle hairline bottom divider `border-b border-[#C7BFAC]`.
   - Dark Mode: `dark:bg-[#141A2E]` with dark divider `dark:border-b dark:border-[#2A324B]`.

### Anatomical Breakdown of the Showcase Card:
1. **Status Header Bar:**
   - **Left:** Live pulsing brass telemetry dot (`w-2.5 h-2.5 rounded-full bg-[#A9812C] animate-pulse`) + Hub identifier (`text-xs font-bold text-[#141A2E] dark:text-[#EFEBE0]`).
   - **Right:** Sentence case domain pill (`bg-[#A9812C]/10 text-[#A9812C] border border-[#A9812C]/25 px-2.5 py-0.5 rounded-full font-semibold text-[11px]`).
2. **Visual Asset Window:**
   - Aspect-constrained architecture blueprint (`h-[180px] w-full rounded-xl overflow-hidden border border-[#C7BFAC] dark:border-[#2A324B] bg-[#141A2E]/5 dark:bg-[#141A2E]/60 object-cover`).
   - Bottom fade overlay: `<div className="absolute inset-0 bg-gradient-to-t from-[#141A2E]/50 via-transparent to-transparent pointer-events-none" />`.
3. **Telemetry & Operational Specifications Box:**
   - Adaptive inner container: `p-3.5 rounded-xl bg-white/60 dark:bg-[#1B223C] border border-[#C7BFAC] dark:border-[#2A324B] text-xs space-y-2`.
   - Labels: `text-[#5B6472] dark:text-[#8B95A5] font-normal`.
   - Values: High contrast, non-generic metrics:
     - **Inbound Lead SLA:** `text-[#A9812C] font-bold` (e.g. *"Sub-60s Inbound CRM Sync"*)
     - **Disciplines / Tech:** `text-[#141A2E] dark:text-[#EFEBE0] font-bold` (e.g. *"Telephony, WhatsApp, ERP"*)
     - **Attribution Engine:** `text-[#8C3A2C] font-bold` (e.g. *"Multi-Touch ROAS Tracking"*)
     - **Delivery Hub:** `text-[#5B6472] dark:text-[#8B95A5] font-semibold` (e.g. *"South Delhi & Global Operations"*)
4. **Live Capacity & Diagnostic Footer:**
   - Border top: `pt-2 border-t border-[#C7BFAC] dark:border-[#2A324B] flex items-center justify-between`.
   - **Left:** Live capacity indicator (`text-[11px] text-[#5B6472] dark:text-[#8B95A5] flex items-center gap-1.5`) with a pulsing brass dot (`w-1.5 h-1.5 rounded-full bg-[#A9812C] inline-block`).
   - **Right:** Micro-link with allowed directional arrow: `text-xs font-semibold text-[#8C3A2C] dark:text-[#A9812C] hover:underline` (*"Diagnostic preview →"*).

---

## 5. Motion: Spend Boldness in One Place

- **The One Signature Moment:** On initial page load, the ImaAppweb wordmark in the header settles with a brief ink-stamp weight/opacity snap (~200ms) — a singular nod to the register/stamp concept.
- **Everywhere Else, Motion Answers an Action:**
  - Docket underline or active indicator tracks smooth scroll position.
  - Buttons respond with an active pressed scale (`active:scale-[0.98]`).
  - No continuous floating or generic fade-ins on scroll.

---

## 6. Copy Voice & Tone

- **Sentence Case Throughout:** Headings, subheads, buttons, and badges are in natural sentence case. No screaming ALL-CAPS.
- **Active Voice, Plain Language:** State what ImaAppweb does and has engineered, avoiding buzzwords like *"empower"*, *"revolutionize"*, or *"unleash"*.
- **Directional Restraint:** CTA buttons contain no arrows. Inline micro-links use directional arrows (`→`) only when taking the user to a detailed sub-document.

---

## 7. Pre-Implementation Self-Check for Agents

Before shipping any page or component, verify against these non-negotiable checks:
- [ ] Has the old `#086d77` Teal / `#5ecbd6` Cyan palette been replaced with `--paper` (`#EFEBE0`), `--ink` (`#141A2E`), `--brass` (`#A9812C`), and `--oxide` (`#8C3A2C`)?
- [ ] Are primary CTA buttons solid oxide `bg-[#8C3A2C]` with **zero trailing arrows**?
- [ ] Are trailing arrows strictly limited to inline micro-links?
- [ ] Are eyebrow labels and badges written in sentence case without all-caps styling?
- [ ] Are card corner radiuses strictly 16px (`rounded-2xl`)?
- [ ] Is line-length constrained and readable on mobile without horizontal overflow?
- [ ] Is `#58C4C3` restricted exclusively to the official ImaAppweb logo?
- [ ] Are all non-logo UI accents using the approved Ledger Palette?
- [ ] Are the retired brand colors excluded from website UI components?
- [ ] Does the logo retain its existing approved appearance without unnecessary recoloring?
