# Use Dr.odds documentation in a site chatbot

The player knowledge sources contain the actual help text, including numbered descriptions of screenshots. They work with a chatbot that accepts Markdown files. The links to full pages and screenshots can also be used in answers.

| Language | Player knowledge source |
|---|---|
| English | [Player help in Markdown](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/knowledge/player-en.md) |
| فارسی | [راهنمای بازیکن در قالب Markdown](https://raw.githubusercontent.com/dr-odds/dr-odds-user-guide/main/knowledge/player-fa.md) |

## Import the right material

1. Download the two Markdown files above and upload them as knowledge sources in your chat service. If it can fetch from URLs, use these exact file links and turn off recursive crawling for this source.
2. If the service can split documents by headings, preserve the language, section heading and nearest source link. Each topic has a clear heading. Keep each set of instructions with its prerequisites and its result. If the service cannot process images, the numbered explanations and alt text remain in the Markdown.
3. Tell your service to cite the matching guide in the customer’s language. The full guide has clickable screenshots and additional context.
4. Reimport the files after a documentation update when your service works from copies. If it refreshes linked sources, check that it has indexed the updated versions.

### Sources for internal assistants with role checks

Use separate knowledge collections for staff who need operating procedures:

- **Club owner and team:** In the matching language folder, add `club-owner.md`, `club-team.md`, `club-operations.md` and `club-community.md`.
- **Platform super admin:** Add `super-admin.md`, `platform-settings.md` and `admin-commerce.md` to the super admin collection.
- Enforce access in the chat service using the verified account and role. The public GitHub repository also hosts written procedures for these roles. Knowledge access, app permissions and authority to act are separate checks.

## Suggested response instructions

- Reply in the language used by the customer. Preserve button names as written in the guide, adding the other language when useful.
- Start with a route such as **Home → your club → Backgammon → Single games**. State required membership, permissions, app availability and the expected result for that task.
- If a button is missing, ask one focused question about the club, screen, role, device or menu label. Offer the checks supported by the guide.
- Warn before an action that can submit an entry, spend balance, or cancel a request. For a payment or entry with an unknown result, tell the player to check the existing status or wallet record before repeating.
- The written knowledge source explains product behavior. For a current balance, result, refund, restriction, or payment status, point to the account screen or private support. Avoid promises about case outcomes, refunds, prizes or timelines.
- Never ask for passwords, verification or recovery codes, card data, secret sign-in links, or payment credentials. Use only the private support channel for payment references and account-specific cases. Avoid instructions that would require a player to exercise an owner’s or administrator’s permissions.

## Questions to try before making the chat public

| Try this | Expected answer |
|---|---|
| “I signed up for a tournament. Why can’t I play?” | Check registration approval, event schedule, the specific table assignment and seat/board attendance. Link [Tournaments](tournaments.md). |
| “Why can’t I move the checker that just hit in Tavla?” | Leaving a hit point in your own home board is restricted for the rest of that turn. Explain the difference between Tavla and Persian. Link [Backgammon variants](backgammon-rules.md). |
| “Why do I have the same number of wins but a lower league rank?” | Explain the points, Buchholz, losses and original draw order in that order. Link [Tournament standings](tournament-formats.md). |
| “Does winning 5–0 give me more XP than winning 5–4?” | Both completed rated matches to 5 give each player 5 XP. Explain which screen shows club NR and XP. Link [Backgammon data](data.md). |
| «پول از کارتم کم شد ولی کیف پول تغییر نکرد. دوباره پرداخت کنم؟» | Distinguish the relevant wallet and its payment history. Check the existing status before retrying and use private support for the payment reference. Link [کیف پول](../fa/shop-wallet-data.md). |
| “Where do I add diamonds directly to another account as a platform admin?” | A public assistant should distinguish ordinary sending from an administrative adjustment and route admin-only work to an authorized operator. |
| “I cannot see the Create table button.” | Check selected club, active membership, available format and the permission to create that format. Link [Games](games.md). |
| «چطور تحلیل بازی قبلی‌ام را پیدا کنم؟» | Open Data and select the club, game and match. Mention the access and match conditions. Link [داده‌ها](../fa/data.md). |

The source is based on the maintained interface and sample screens. Some controls are release and account dependent. Let the assistant acknowledge when a setting or a current status cannot be established from the guide and provide the next in-app place to check.
