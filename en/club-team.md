# Club roles, permissions and members

Your role belongs to one club. To check your access, open the intended club with the account you use there. A role name such as “Manager” or “Agent” does not tell you which switches the owner enabled.

## Find the right role

| Role | Typical use | Check before assigning |
|---|---|---|
| **Owner** | Controls the club and its ownership. | The owner has full club permissions. Certain menus still depend on club eligibility or features. Changing the owner uses the [ownership transfer](club-owner.md) form. |
| **Custom role** | A hierarchy position chosen by the club, such as an agent or event organizer. | The role’s position affects who is above and below its members. The role permissions determine what those people can do. |
| **Manager** under **Independent roles** | Helps manage the club outside its member hierarchy. | This role is available only for eligible clubs. A Manager has no upline or downline and cannot play games as Manager. If **Create automatic tables (APAC)** is offered, it may be granted for club duties. The Manager cannot be given the other game creation formats through that editor. |
| **Player** | The standard entry role for a new member. | Club play depends on active membership, enabled games and any restrictions. Older versions do not offer **Invite to Club** for this role. |
| **Pending applicant / invited account** | Has requested membership or needs to accept an invitation. | The account must complete the applicable membership step before it has active member access. |

An upline is a member above someone in the club hierarchy. A **direct upline** is the immediate person above them. A downline is the branch below a member. **Direct reports** are the people immediately below them. The independent Manager sits outside these relationships.

## Create, rename, reorder or delete a custom role

1. Open **Club management → Roles**. Custom role editing requires the Roles feature. A club with the Manager feature may see the independent role without being able to edit its regular hierarchy.
2. Enter a name under **New role name** and use the add action. The new role starts directly above Player. Open an existing editable role to change its name and save it.
3. To rearrange roles, drag the six-dot handle. With a keyboard, focus the handle, press Space to pick it up, press Up or Down, and press Space again to place and save it. Press Escape to cancel. Some versions also provide move buttons.
4. Keep Owner first and Player last. The independent Manager belongs in a separate section. If the new order would make a branch invalid, review the assignments in **Organization**.
5. Before retiring a custom role, move its assigned members to valid positions and remove the role from any game creator lists. An assigned role or a role still allowed to create club games cannot be deleted. Use the delete action on the editable role and review the result.

## Assign menu and game creation access

1. Open **Club management → Permissions**. Some screens use the singular heading **Permission**.
2. In **Access by role**, choose the role. Expand the relevant group when the page organizes menus into groups. Read the short explanation next to each switch.
3. Turn on only the menus needed for that role. For example, **Club Exchange** gives access to member wallet controls while **Exchange settings** configures club-wide transfer rules. **Club organization** can show your branch while **Manage full organization**, where available, allows wider access to members and join requests.
4. If you see **Game creation**, open the purchased game and select each format separately. For example, a role can have **Create a table** without **Create a Sit & Go**. Depending on version, club-level creation by role may be under the game’s settings instead. **Games** management access and permission to create a table are separate.
5. Select **Save** and check the confirmation. The owner’s access is fixed. In versions with delegated permission editing, an authorized editor can grant only the access they are allowed to assign. Only the owner can grant the permission to manage permissions.

When a game format is disabled, the feature is unlicensed, or the platform hides a menu, an enabled switch alone does not make it usable. Ask a member to check the intended account and club after the change.

### Give one member different access

1. In **Access by person**, search active members by name, email, ID or role. Verify the selected member and current role.
2. Turn on **Custom access**. Review the entire list of menu switches and, where offered, game creation switches. An individual list replaces all applicable role permissions. A saved empty list therefore removes that person’s inherited permissions.
3. Select **Save**. **People with custom access** lists members with an override.
4. To restore inherited permissions, turn **Custom access** off and save again. Future changes to that role’s permissions then apply to the person.

**Why can’t a member see a menu after I gave it to their role?** Check whether the account uses custom access. Turn on the required switch in their custom list, or remove the override and save. Check the license and current club if it is still missing.

## Review and change the member hierarchy

1. Open **Organization → Member List**. Use **Search Member** and the role tabs. If sorting is offered, choose hierarchy, highest balance or lowest balance, then move between pages.
2. Select a member card to see its details and visible upline chain. Scope determines whose cards, balances and controls you can see. Members with branch access may only see people below them.
3. With organization management access, open an eligible member’s editor. Choose **Member role** and a valid **Direct upline**. Use **Search uplines** if many people are available. The role must be below its upline and above the members who report to it.
4. Check the change before **Save**. An upline change can affect who can see the branch, transfer currency or receive part of the club fee. If you assign the independent Manager role, the hierarchy fields do not apply.
5. If a valid role or parent does not appear, review the current branch and role order. Ask the owner to check your permissions if the editor is missing. Moving the owner to another role uses [Owner Transfer](club-owner.md).

## Invite someone by referral link or email

**Referral link**

1. Open **Invite to Club → Your club invitation**.
2. Copy the **Membership link**, or choose **Share invitation**. The page also shows **Club ID**, **Club name** and **Your referral code**. If native sharing is unavailable, the app can copy the invitation details instead.
3. The recipient opens the link and signs in or creates an account. A valid personal referral adds the new member as **Player** directly under its inviter. Verify the club name before accepting an invitation.

**Email invitation**

1. If the page shows **Add member by email**, enter the intended email address exactly. The Owner can choose a permitted **Member role**. A non-owner with this ability adds a Player directly below them.
2. Choose **Add member**. If the email is already registered, the form can add the account immediately. Otherwise, the app sends an invitation.
3. The recipient uses the same email address that received the invitation and accepts it. The role assigned in the invitation is applied automatically. Check **Member List** and the outcome shown in the form.

A join request from **Search club** without a referral is a different flow. It goes to the review queue when automatic approval is off. A protected platform club may have no invitation menu.

## Approve or reject join requests

1. With full organization management access, open **Organization → Join Requests**. Use the search and pagination if the queue is long.
2. Verify the applicant. Choose **Approve** or **Reject** in the applicant’s row. Bulk actions may appear as **Approve All** and **Denied All**. Review the pending queue before applying a bulk action.
3. Accepted applicants are added beneath the owner. Check the success message and the refreshed queue. If another manager already acted, the page can say the request is no longer pending.
4. Use **auto Approve** if you want eligible incoming requests accepted without manual review. Check the saved message. Leave automatic approval off if each applicant needs review.

## Restrict a member’s access to a game

1. With permission, open **Ban Player**. An eligible editor may also appear inside an expanded member card in **Organization**.
2. Search active members, choose the intended player and choose the exact game. Confirm the person and club before acting.
3. Choose **Until a date and time** with the intended end date, or **Forever**. If **Ban entire downline** is available and needed, review the displayed branch count before enabling it.
4. Select **Ban player** and review **Active player bans**. The restriction blocks new play in that game. Games already in progress continue.
5. To lift the restriction, use **Unban** on the correct record. For a restriction inherited from an entire-downline ban, manage the original branch ban.

**Why can a player finish an existing game after being banned?** A game ban applies to starting and joining new play for the selected game. If the person can still start a new game, verify the game, club, expiry and active ban record.

**Can a member read the club inbox because they can view Organization?** Inbox and Organization have separate permissions. Use the relevant menu access setting. Wallet recipient rules, Club fee report visibility and Officer access also have their own checks.
