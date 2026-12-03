# HubSpot

HubSpot holds CRM records and sends through **Sequences** (Sales Hub
Pro+). It does not find new emails; pair it with Apollo, FullEnrich or
Clay for D3.

## Which path
1. **Connector:** tool-search "hubspot".
2. **Composio:** `COMPOSIO_SEARCH_TOOLS` "hubspot contact sequence enroll".
3. **No connector yet:** suggest the HubSpot connector
   (search the connector directory and suggest it). Continue setup meanwhile; state and
   templates don't depend on it.

## Steps
- **Find-or-create the contact** by email; don't overwrite fields you
  don't own. Search by name + company first: many signal contacts are
  already in the CRM.
- **Suppression:** skip contacts unsubscribed/opted-out, or already
  enrolled in an active sequence. HubSpot silently won't send to
  unsubscribed contacts, so catch it before enrolling.
- **Sequences:** HubSpot's API can enroll into an existing sequence but
  cannot create one. Create the `Letterdrop Signals · [Persona]`
  sequences with **Browser fallback** (Automation → Sequences → Create
  sequence → Start from scratch), paste the steps, save, then enroll
  via the API/connector (`sequenceId`, `contactId`, `senderEmail` = the
  user's connected inbox).
- Merge tokens: contact first name, company name, job title.
- **Review:** use manual-email steps (tasks the rep sends) or leave
  enrollment for the rep to start.
- **Confirm** enrollment status after adding.

The customised first line goes in one single-line text contact property, `opening_line`, which you create yourself (connector, or Settings → Properties in the browser) and merge into the first email as a contact token.
