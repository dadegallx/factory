# A finished spec

What a spec looks like when the user has made every choice. Each example under What is a moment someone would recognise, with its numbers, because the builder tests against those. Each choice names what was turned down. Each line under How carries its why.

```markdown
---
title: Reschedule page
---
## What

From the confirmation email, a customer opens a page that shows their booking and the free slots, and picks a new one.

- At 23 hours before the booking, the page says it is too late to move and shows the shop's phone number.
- Picking a slot that someone else took a second ago shows "that slot just went" and the fresh list.

## Your choices

- **Who can open the page:** anyone with the link from the email, no login. *Instead of: a login (safer, but most customers have no account).*
- **How far ahead:** slots for the next 30 days. *Instead of: 14 days (shorter list) or 90 (more freedom, more empty weeks to scroll).*

## Assumptions made for you

Decided without asking because they are easy to change later. Say so if one is wrong.

- Slots are shown in the shop's time zone, with the zone named.
- The link stops working once the booking has started.

## How

- The link carries a random token stored with the booking, because customers have no accounts to log in with.
- Moving a booking frees the old slot and takes the new one in one database step, so two people cannot end up in the same slot.

## Out

- Cancelling a booking. Customers still write to the shop for that.
```
