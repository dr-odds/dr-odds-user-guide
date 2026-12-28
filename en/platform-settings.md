# Super admin: platform settings and announcements

These tools require platform super admin access. Availability and labels can vary between releases. Changes affect the platform scope shown on each page. Review other users’ experience after saving a menu, theme or announcement.

## Platform settings and menu visibility

Open **Platform settings** from the platform Home shortcuts. Check the group you are editing before you change a switch.

![Example Platform settings screen showing maintenance, club creation, owner chat and owner menus](../media/platform-settings-en.png)

1. Site maintenance status and operator controls.
2. The Create club switch.
3. The club owners group chat access switch.
4. Club owner menu visibility controls. Scroll to reach the rest of the settings.

- **Club creation:** Turn **Show Create club button** on or off, then save. Turning it off prevents new creation through the platform. With creation enabled, approval can still be required before the club is searchable or can accept players.
- **Club owners group chat:** Enable access and review the controls actually offered. This is a platform announcements group for owners. A platform administrator publishes posts. Owners can vote or react when the corresponding options are available. Club Inbox conversations and union groups have separate access and controls.
- **Club owner menus:** Review Profile, Roles, Permissions, Organization, Invite to Club, Exchange, Diamond Transfer, Games, Slot Machine, club fees, Unions, Ban Player, club pop-ups, Background Music, Club Story, Appearance and Settings. Turning on a menu does not grant the necessary role, game licence or feature to the club.
- **Hamburger menus:** The editable list can include Sounds, Notifications, Privacy, Profile, Account settings and its Change password/Delete account rows, Support and its help rows, fairness information, Updates and Log out. Use the actual list in your version. Save the menu changes together, then check the affected role in its normal club context.
- **System maintenance:** The status panel indicates whether access and game clocks are being paused, are paused, or are reconnecting. The Start and Finish controls affect the whole platform and belong to the authorized maintenance operator. Coordinate the approved time window before changing the state. Players who see the in-app maintenance message should keep the page open and use **Reconnect** when it appears.

## Feature controls

1. Open **Feature controls** and read the card for the feature you want.
2. **Account registration** has an **Everyone** switch. This applies to new email registrations and new accounts created through social sign-in. Existing accounts can still sign in. A new visitor cannot be matched to a club or account exception.
3. **Game streaming** can use the **Everyone** default plus exceptions. Under **Add or update an exception**, choose **Club** or **Account**. Use the exact club name/ID or the account ID, email or username requested on the form.
4. Select **Enabled** or **Disabled** and choose **Apply exception**. Use the switch beside an existing rule to update it or the remove control to fall back to the next applicable setting.
5. These changes save immediately. Read the rule list after every change. Account exceptions take priority over club exceptions, and club exceptions take priority over Everyone. Enabling access still requires an eligible player and a supported game.

**Example:** If Everyone is off for streaming, a club exception can allow streaming in Club A. A Disabled exception for one account still takes priority for that account. If the user can’t find the control, check the game, club and account as well as the feature switch.

## Platform Themes

Open **Platform Themes**, select a theme and review the preview before using **Apply to site**. Reopen Home to confirm the general appearance. A club can have an eligible theme of its own, and a player can use personal display preferences where offered. Ask which screen and which club the user is viewing before assuming the site theme failed.

## Loading screen image

1. In **Super admin**, open **Loading screen image** and choose an image.
2. Preview the portrait frame. Keep important content centered so it stays visible when edges are cropped. Use a still PNG, WebP or JPEG of up to 3 MB and 4096 × 4096 pixels. A transparent PNG or WebP lets the active theme show through.
3. Choose **Save**. The change takes effect the next time the website or app opens.
4. To return to the theme background, choose **Remove image** and save. The logo and progress indicator still appear.

![Annotated example of choosing, previewing and saving a loading image](../media/loading-screen-editor-en.png)

1. Choose image. 2. Preview area. 3. Save.

## Home page banners

Open **Banner** and check **Home page banners**. These cards appear in the carousel at the bottom of the platform Home page. Set their images, order, visibility and click destinations together.

1. Choose **Add banner**, or open the row you want to edit. Enter an English and a Persian image description.
2. Choose a JPEG, PNG or WebP source of up to 12 MB and crop it to **1472 × 680**. The saved image is compressed below 600 KB. Every banner in the list needs an image before saving.
3. Set **On click** to **Not clickable**, **Open a menu**, **Open a club**, **Join a club**, **Open a tournament**, or **Register for a tournament**. Fill in the destination menu, club ID or Backgammon tournament ID when requested.
4. Use the move arrows and visibility switches to control display order and availability. **Remove banner** removes the selected row from the pending changes. Select **Save** and look for confirmation.
5. Reopen Home and check the intended destination. Join and register banners open the relevant flow. Membership approval, capacity, password rules and any entry fee still apply, and the player completes registration on its own page.

## Platform entry pop-ups

In **Banner**, open **Entry pop-ups** for **Login page** or **Platform lobby** when offered. These announcements have different placements from club entry pop-ups.

1. Pick the location and choose **Add pop-up**. Set **Once** to remember the view in the visitor’s browser, or **Every entry** to show it again when the visitor returns to the selected page.
2. Add an English and Persian image description, each up to 160 characters. Choose JPG, PNG or WebP up to 12 MB. Any proportions are allowed. The editor optimizes the image to at most 600 KB while preserving its proportions.
3. Add a full HTTP or HTTPS link only if clicking the image should open a page. Use a destination suitable for the chosen audience, especially on the login page.
4. Review display switches and ordering, then **Save**. **Remove pop-up** stops display after saving. If there is a conflict with a newer edit, recheck your changes before choosing **Reload latest settings**, which replaces the current unsaved edits for both locations.

## Split Club pricing

In **Split Club** settings, set a whole diamond rate per role and save. Zero means free for that role. Blank means the price is unconfigured. The split calculation uses the roles of the departing member and their downline in the original club. An unconfigured role blocks a split only if represented in the selected group. Owners should review the quote and eligible group in [Club community and structure](club-community.md).
