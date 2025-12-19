# Retail Media Budget & Bidding Optimization Platform

## Problem Statement
Retail platforms monetize their ad inventory by allowing advertisers to bid for limited ad placements under strict budget and ROI constraints. Poor bidding or budget allocation strategies can maximize short-term revenue while harming advertiser trust and long-term platform sustainability.

This project builds an AI-driven retail media decision system that selects ads, enforces advertiser budgets, evaluates multiple bidding strategies, and recommends an optimal business policy.

## System Overview
This is an end-to-end decision platform, not a standalone ML model.

The system estimates ad performance using machine learning, runs budget-aware auctions, applies multiple decision policies, measures business KPIs, and recommends a sustainable strategy. Machine learning is used as a signal, while final decisions are driven by product and business logic.

## Architecture
User Impression  
→ CTR Estimation (ML)  
→ Auction & Ranking Engine  
→ Budget Constraint Enforcement  
→ Policy Engine (Revenue / Balanced / ROI)  
→ KPI & Impact Analysis  
→ Final Business Recommendation  

## Data Model
The system simulates industry-realistic entities:
- Users: interest categories and session context  
- Advertisers: daily budgets and ROI targets  
- Ads: bid amount, historical CTR, conversion value  
- Impressions: individual ad opportunities  

Synthetic data is generated to mimic real retail media behavior.

## ML Performance Estimation
A lightweight machine learning model predicts click-through probability (CTR) using bid amount, historical CTR, and user–ad category relevance. The model is intentionally simple and interpretable, reflecting how ML is often used in production as a supporting signal rather than the final decision maker.

## Auction & Budget Engine
For each impression, eligible ads are filtered based on remaining advertiser budget. Ads are ranked using an auction score derived from bid amount and predicted CTR. The winning ad is selected and the advertiser’s budget is deducted. This enforces real monetary constraints that are critical in production retail media systems.

## Decision Policies
The same ML and auction system is evaluated under three business strategies:
- Revenue Max Policy: aggressively prioritizes high bids to maximize platform revenue  
- Balanced Policy: balances bid value and predicted performance for sustainable growth  
- ROI-Focused Policy: prioritizes advertiser efficiency and long-term trust  

These policies represent real-world product trade-offs.

## Business KPIs
Each policy is evaluated using industry-relevant metrics:
- Total platform revenue  
- Expected conversions  
- Total conversion value  
- Advertiser ROI  

Evaluation focuses on business impact rather than model accuracy.

## Results & Insights
The revenue-maximizing policy produced the highest short-term revenue but the lowest advertiser ROI. The ROI-focused policy delivered the best advertiser efficiency but reduced platform revenue. The balanced policy achieved a sustainable trade-off between revenue growth and advertiser performance.

## Final Recommendation
Adopt the balanced policy as the default strategy, with the ability to dynamically switch policies based on business goals such as growth, advertiser retention, or market conditions.

## Limitations
The system uses synthetic data, offline evaluation, and simplified auction mechanics. These limitations are acceptable for demonstrating industry-grade system design and decision logic.

## Key Takeaway
This project demonstrates product-oriented ML system design, where machine learning, business constraints, and decision policies work together to drive real-world outcomes.
