# Super admin: platform shop, diamonds and payments

Platform super admins manage the platform shop and credit adjustments. Club shop settings and club currency transfers are covered in [Club operations](club-operations.md). Players looking for their own balance should start with [Wallet, Shop and Inventory](shop-wallet-data.md).

## Manage a platform shop product

1. Open **Shop** under Super admin. Expand the product category and subgroup or choose **Add product** if offered.
2. Review the name, description and image in the product preview. For an in-game item, also check the item group and compatible games. A board or sound intended for one game should be offered to the right game.
3. Set the **Audience** to players, clubs or both where editable. Some built-in products fix that choice. Set the category and subcategory when shown.
4. Choose **One-time** or **Monthly** where the product allows it. Monthly products display a different price field. Set the amount in diamonds. A field left blank can keep a product unpriced and unavailable for purchase. Zero can mean a free item when allowed.
5. Set **Stock** to limited or unlimited. With limited stock, enter the number remaining. Zero means sold out.
6. Save and check the product card. Turn on its availability when the card is ready. If the switch is disabled, review any missing price or artwork and the product’s own setup status.
7. Check the item as a buyer with its intended role. Review its name, price, picture and currency before using it in instructions or marketing.

**Package upload:** When offered, use **Download template** and **Download guide** for the selected item type. A package is a ZIP up to 24 MB. The editor opens the resulting product for review after a successful upload. Preview portrait and landscape art where supported. Replacing a package should be followed by a fresh preview and a review of price and availability. If you only intend to stop sales, turn the availability switch off. Read the confirmation before using **Delete**.

### Game Item Studio

1. Open **Game item studio** and choose a supported game and item type. If no game provides item options, wait until a supported game is available.
2. Read the displayed dimensions or sound limits. Write a clear design description in **Describe the design**. For artwork, up to four permitted JPG, PNG or WebP references can be added, each up to 12 MB and 16 megapixels. Crop or remove them before submitting.
3. Choose **Generate shop draft**. The screen explains what is sent to the generation provider. Use descriptions and references you are allowed to submit.
4. If the generation is pending, return to the same screen to check its status. If the status is unclear, check the existing job before starting another.
5. Open **Review in shop** when the draft is ready. Check the artwork or sound, product grouping and eligible audience, set a price, and use the usual sale controls. Creating a shop draft does not list it for purchase on its own.

### General club conversion package

The generic club chip package appears under **Payments** for eligible owners. Set the whole club-currency units per package and a positive diamond price. It adds currency to the owner’s wallet of the buying club, using that club’s currency. Use **Club management → [club] → Finance → Exclusive chip packages** for a package offered only for one club.

## Diamond packages and owner purchase requests

In **Diamond packages**, expand an existing package or choose **Add package**. Enter the package identifier and name where shown, a positive whole diamond amount and **USD price (cents)**. For example, USD 12.50 is **1250 cents** in that field. Save as Draft or Retired to keep it out of the buyer view, or Active when it is ready. Active packages are the ones offered to owners through this flow.

In **Owner diamonds**, review the owner’s wallet and **Purchase requests**. Match the owner, number of diamonds, expected payment and the external payment reference. Use **Confirm and credit** only after confirming the payment through the correct operator process. Check the resulting status and recipient balance. If confirmation is unclear, refresh and look for the existing request in the report before taking another action. Card purchases through an enabled automatic payment gateway have their own payment-status flow.

## Diamond transfer and financial report

1. Open **Diamond transfer**. In the recipient section, enter the exact supported identifier, such as account ID or email.
2. Select the correct result. Check the displayed recipient ID and, if shown, their diamond balance.
3. Choose **Add** or **Deduct**. Enter the amount as a positive whole number and check the direction and target before confirming. These are platform adjustments to the selected account. Club owners’ transfers to members use the separate club screen.
4. Confirm and review the status message. Open the **Diamond financial report** to locate the adjustment.

![Annotated example of the Diamond financial report filters, totals and Excel export](../media/diamond-report-en.png)

1. Apply a date range and filters for **Account**, **Category**, **Transaction type** and **Account direction**. Reapply after changing filter values.
2. Compare added and deducted totals, and game run charges if listed. Game running charges, product purchases, transfers, refunds and admin adjustments have different transaction types.
3. **Export Excel** exports the result matching those filters. Keep the file in an appropriate private channel.

**Missing adjustment?** Clear restrictive filters, verify the account and check both directions. If the screen did not confirm the change, check existing records before making another adjustment.

## Payment gateways

Open **Payment gateways**. When Stripe is offered, **Approve Stripe for the platform and clubs** controls approval separately from **Enable gateway** for the platform. The platform gateway has its own price per diamond, while a club gateway has pricing for that club’s currency. In the platform form, follow the displayed currency unit and use the authorized merchant configuration.

For initial setup or changing payment credentials, follow the setup instructions in the product and have the authorized payment administrator verify the connection. Keep credentials in their dedicated form fields. A player’s displayed credit is applied after payment confirmation. If a user reports a paid charge but the app still shows pending, ask for the payment status and approximate time through support, and reconcile the same payment before creating an adjustment. Do not request their payment card number or security code.

**Why is Top up wallet missing in a club?** Check the club-specific capability and whether the club’s gateway is both approved and enabled. The club gateway and platform Buy diamonds serve different balances.
