# Writing units

Name a unit by what someone could try once it is built ("A customer can open their booking from the link"), not by the layer it touches ("Token table"). Point at the spec lines a unit comes from instead of repeating them. Give each wait its reason in a few words, so a reader can tell a real one from a habit.

```markdown
## Order

1. U1 and U2, side by side
2. U3, once U1 is done

## Units

### U1 A customer can open their booking from the link
The link's token finds the booking and shows it; a wrong or expired token shows a plain "link not valid" page.
**Covers:** Reschedule page, the "link stops working" assumption
**Waits on:** nothing
**Done when:** a test opens a booking with its token, and gets the not-valid page with a made-up one

### U2 The confirmation email carries the link
**Covers:** Emails
**Waits on:** nothing
**Done when:** a booking made in the test shop sends an email whose link opens U1's page
*Settles during the build: whether the email template allows a button or only a text link.*

### U3 The page lists the free slots
**Covers:** Reschedule page, the "too late to move" example
**Waits on:** U1 (it adds to U1's page)
**Done when:** at 23 hours before a test booking the page shows the phone number and no slots
```
