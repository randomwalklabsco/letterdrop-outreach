# API and connector field names

The Letterdrop API (`/accounts`, `/contacts`) and the Letterdrop connector
(`get_competitor_monitoring_table`) return the same data under different
names. Use the API column by default and the connector column only on the
fallback path.

The `vendor` names (`account_vendors`, `account_vendor_cycle_stage`,
`account_vendor_cycle_reason`, `account_confirmed_vendor`, `vendor_name`,
`vendor_rep_title`, `vendors_mentioned`, `/vendors`) need the API version
that renamed them. An earlier API answers 400 `unrecognized parameter(s)` for
a `vendor` parameter and returns only the earlier `competitor` names
(`account_competitors`, `account_competitor_cycle_stage`, `competitor_name`,
and so on, and `/tracked-competitors`). Both versions accept the earlier
names, so on a 400 like that, or a response without the `vendor` fields,
use the earlier names instead.

## Query parameters

| Meaning | API | Connector |
|---|---|---|
| No one on the team has reached out yet | `outreach_status=not_reached_out` | `outreach_status: ["__no_outreach__"]` |
| Exclude current customers | `crm_is_customer=false` | `customer_status: "not_existing_customer"` |
| Priority | `account_priority=High` (repeat for each: `High`, `Medium`, `Low`, `Nurture`) | `priority: ["high","medium"]` (`high`, `medium`, `nurture`) |
| Recent signals only | `latest_signal_within_days=14` | `last_activity_within_days: 14` |
| Historic-only accounts (`true`) or the rest (`false`) | `filter[account_signal_is_historic]=true` | (filter rows on `hasOnlyHistoricInitialConnections`) |
| Cycle stage | `account_vendor_cycle_stage=Early Stage` (values: `Aware of Competitor`, `Historical`, `Prospecting`, `Early Stage`, `Late Stage`) | `stages: ["early_stage"]` |
| Decision-makers too | `include=contacts,buying_committee` | `include: ["contacts","buying_committee"]` |
| Emails Letterdrop already found | add `contact_info` to `include` | always returned |
| Page size / next page | `page_size=100`, then `cursor=<pagination.next_cursor>` (the script's `--all` does this) | `limit: 100`, then `offset: pagination.nextOffset` |

## Account fields

| Meaning | API | Connector |
|---|---|---|
| Id | `account_id` (`domain:acme.com`) | `companyKey` |
| Company | `company_name`, `company_domain`, `company_size`, `company_industry`, `company_hq_country` | `companyName`, `companyDomain`, `companySize`, `companyIndustry`, `companyLocationCountry` |
| Priority | `account_priority` (`High`, `Medium`, `Low`, `Nurture`) | `priority` (`high`, `medium`, `nurture`) |
| Vendors in your category at the account | `account_vendors` (one comma-joined string) | `competitors` (list) |
| Cycle stage (a guess) | `account_vendor_cycle_stage` | `stage` / `stageLabel` |
| ICP fit | `account_icp_fit`, `account_icp_fit_reason` | `isBestFit`, `bestFitReasoning` |
| Every signal is historic | `account_signal_is_historic` | `hasOnlyHistoricInitialConnections` |
| Latest signal | `latest_signal_date` | `lastEngaged` |
| Current customer | `crm_is_customer` | `isExistingCustomer` |
| Latest deal open | `crm_has_open_opp` (`null` = latest closed, an older one may be open) | `latestOpportunityIsClosed: false` |
| Latest deal stage | `crm_latest_opp_stage` | `dealStatus` |
| Latest deal is a renewal | `crm_latest_opp_is_renewal` | `dealIsRenewal` |
| Latest deal close date | `crm_latest_opp_close_date` | `dealCloseDate` |
| A project what you sell would help | `account_confirmed_project` ("summary - Source: url") | `confirmedProject` |
| Outreach status | `outreach_status` | `outreachStatus` |
| People with signals | `contacts` | `contacts` |
| Decision-makers without signals | `buying_committee` | `buyingCommittee` |

## Person fields

| Meaning | API | Connector |
|---|---|---|
| Name, title | `contact_name`, `contact_job_title` | `name`, `jobTitle` |
| LinkedIn profile | `contact_linkedin_url` (the vanity name is the part after `/in/`, lowercased) | `profileUrl`, `vanityName` |
| Signal person or committee | `contact_type`: `Signal Contact` / `Buying Committee` | `contactType`: `Engaged Contact` / `Buying Committee`, `hasOwnSignal` |
| Role | `contact_role` (`champion`, `leadership`, `end_user`, `gatekeeper`) | `contactRole` |
| Fit | `contact_fit` (`Strong fit`, `Potential fit`, `Do not contact`) | `contactBucket` (`strong`, `potential`, `weak`) |
| Seniority class | `contact_buying_committee_role` | `buyingCommitteeRole` |
| Historic | `signal_is_historic` | `isHistoricInitialConnection` |
| Latest signal | `contact_latest_signal_date` | `lastEngaged` |
| Team already reached out (CRM) | `outreach_contacted`, `outreach_contacted_by_email` | `contacted`, `contactedByOwner` |
| Replied (CRM) | `outreach_replied` | `replied` |
| Work email / phone already found | `contact_work_email`, `contact_phone_number` (with `include=contact_info`) | `workEmail`, `phone` |
| Letterdrop's channel suggestion | `recommended_channels`, `recommended_email`, `recommended_linkedin`, `recommended_call` | `recommendedAction`, `recommendedChannels` |

## Only in the connector

These have no API endpoint. Use the connector for them:

- Workspaces: `list_workspaces`, `set_active_workspace`
- Changing buyer filters: `update_knowledge_base_buyer_filters`
- What the user's company does and who it sells to:
  `get_knowledge_base_company_context`
