---
title: Programmatic SEO from public data: what worked, and the launch mistake that cost a site its traffic
seo_title: Programmatic SEO case study: public data, templates, and why to release pages in waves
kicker: Case study
date: 2026-12-31
description: How a public dataset becomes thousands of pages Google can rank, from two real projects, including what happened when one of them launched tens of thousands of pages at once.
---
Programmatic SEO turns a dataset into pages: one template, one row per page, each page answering a specific search. I've worked on two sites built this way, both on top of US government databases. One is a client's lookup site that I do SEO for. The other I built myself. One grew steadily. The other was hit hard. The difference is the most useful part of this article.

## The idea in one paragraph

Instead of writing pages one at a time, you build a template and connect it to a dataset. Every row becomes a page that matches a precise search: a record number, a company name, a product category. Each page brings a little traffic. Thousands of them together bring a lot, and the visitors arrive with very specific intent.

## Step 1: choose the niche by demand, not by interest

I started with keyword research run through Claude, connected to keyword tools over MCP. That made it possible to check volume, cost per click and difficulty for dozens of dataset ideas in one session: carrier numbers, drug codes, aircraft registrations, regulatory approvals and more.

What I looked for in each niche:

- **A head term with real demand**, the generic "[record type] lookup" or "[record type] database" search.
- **A high cost per click**, a sign of commercial intent and an audience worth something.
- **A weak results page**: slow government sites and small sites, with no strong competitor that had already built the same thing.
- **A free public dataset** that can be downloaded in full.

Often the best opportunity isn't the head term but category pages. A search for "approved [type of product]" can bring more traffic than any single record number.

## Step 2: a domain that names the niche

An exact-match domain helps the home page win the broad search while the inner pages win the long tail. It costs about $12 a year.

## Step 3: pull and clean the data

Most government agencies offer their databases as a bulk download or an open API. The extraction script keeps only the fields that matter and links every record to its company, category and year.

An important decision here is **what not to publish**. Not every row deserves a page. Thin pages with nothing beyond a record number are the ones Google ignores, or worse, counts against the site.

## Step 4: templates and site structure

Each page type gets its own template:

- **Record page**: one record with all its details.
- **Company page**: every record from one company.
- **Category page**: all records of one type, with an explanation of what the category covers.
- **Year and sector pages** that tie everything together.

Internal linking holds the site together: every record links to its company and category, and every category links back to its records. That is how Google reaches every page, and how a visitor does too. Plain-language explainers ("what is this number", "where to find it") answer questions that data pages alone don't, and bring traffic of their own.

## Step 5: build and host without a server

A static site is enough. A script builds every page in advance as HTML, tens of thousands of pages in under a minute, hosted free on GitHub Pages. No server to maintain, no CMS.

## Step 6: indexing, and the mistake

This is where the two projects split.

The client site opened its pages to search gradually, in waves. Google got time to see that the pages were useful before more arrived, and the site grew steadily.

My own site went live with tens of thousands of indexable pages on a brand-new domain, all in the sitemap on day one. For a short while it worked. Then, around Google's December 2026 spam update, it lost almost all its search traffic, and at the time of writing it hasn't recovered. The pages that had never earned a single impression were then set to noindex, to show Google a smaller, stronger site.

The lesson I now apply to every programmatic project:

- **New pages ship out of the index by default** (noindex, not in the sitemap).
- **Open them in small waves**, starting with the pages most likely to earn impressions, and watch Search Console between waves.
- **Stop when impressions fall**, not after.

## Where AI helped, and where it didn't

Claude wrote the scripts, built the templates, ran the research through MCP and helped with every technical step, down to DNS and hosting. The decisions that mattered were human: which niche, which pages deserve to exist, and how fast to release them. The one decision I got wrong was a decision about pace, not code.

## What this means for your business

If you have a product catalog, a list of locations, a project database, price data or any other table, there's a good chance each row could be a page that answers a real search. The first question isn't technical: is anyone searching for this? That can be checked before a single line of code. The second question is how slowly you can afford to go.
