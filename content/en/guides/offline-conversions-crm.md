---
title: How to teach Google Ads which leads became customers
seo_title: Offline conversion import: send closed deals from your CRM back to Google Ads
kicker: Attribution
date: 2026-12-31
description: Offline conversions in plain terms: keep the gclid with the lead in your CRM, and tell Google who closed and for how much, so campaigns go looking for more customers like them.
---
Google Ads knows who filled in a form. It doesn't know which of them bought. Without that information it treats a student checking prices and a lead that closed a $10,000 deal exactly the same.

## The idea

Every ad click gets a unique identifier called the **gclid**, which appears in the landing page URL. If you store it with the lead, you can later tell Google: "this click became a customer, worth this much."

## Step 1: capture the identifier

- Add a hidden field called `gclid` to the form.
- A small script on the site reads the value from the URL, stores it in a cookie, and fills the field even if the visitor browsed several pages first.
- Check that the field reaches the CRM and is saved on the lead.

While you're at it, store `utm_source`, `utm_campaign` and `fbclid` too, so you know where every lead came from.

## Step 2: create an Import conversion

In Google Ads, create a new conversion of type **Import**, then **CRM, files or other data sources**. Give it a clear name such as "Closed customer".

## Step 3: send the data

Three ways, from simplest to most advanced:

1. **A file** uploaded by hand once a week: gclid, conversion name, date and time, and value.
2. **A scheduled Google Sheet** that Google pulls from automatically.
3. **A direct connection**: HubSpot and Salesforce have built-in integrations; other systems work through Make, Zapier or the API.

## Step 4: give it time

Once there are a few dozen "customer" conversions a month, you can make them primary and move to value-based bidding. This is the point where most accounts start bringing fewer leads, but more customers.

## An important note

Leads that come by phone or chat don't carry a gclid automatically. That's where Enhanced Conversions for Leads comes in, matching by hashed email or phone number. It deserves its own conversation.
