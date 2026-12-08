---
name: offer-ladder-router
description: Decision tree that picks the right offer for a lead or client from your ruled offer ladder (free lead magnet, entry offer, core offer, retainer), at ruled prices only, with capacity limits. Use when replying to a lead, writing a CTA, or proposing a next step to a client.
---

# Offer ladder router

## Setup: the ladder file (`offers/ladder.md`)
One row per **ruled** offer — set by the owner, in writing: name, who it's for, price, what's included, capacity per week, credit rules (e.g. entry fee credited toward the core offer within 30 days), link. An offer not in this file does not exist — never invent one, a discount, or a price.

## Tree (start at `is_lead`)
- **is_lead**: hasn't bought anything yet? yes → `did_magnet` · no → `is_client`
- **did_magnet**: completed the free lead magnet (audit, quiz, guide)? yes → `fit` · no → **offer the lead magnet**
- **fit**: matches the entry offer's "who it's for"? yes → `capacity` · no → **point to free content or the right referral**, politely
- **capacity**: under this week's capacity for the entry offer? yes → **offer the entry offer** · no → **offer the waitlist with a date**
- **is_client**: bought the entry offer within the credit window? yes → **offer the core offer with the credit applied** · no → `retained`
- **retained**: on a retainer or done-for-you plan? yes → **propose an expansion only if their numbers justify it** · no → **offer the core offer at the ruled price**

## Rules
Quote prices exactly as written in the ladder. If a lead asks for something off-ladder, say you'll check and ask the owner — don't promise. Every outcome is a draft reply or CTA; sending follows the publish gate.
