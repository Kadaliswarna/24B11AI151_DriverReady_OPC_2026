# Day 2 - VendorChef AI (Supplier Intelligence Agent)

This folder contains the Day 2 Google Colab prototype: [vendorchef_ai_day2.py](./vendorchef_ai_day2.py).

## Overview

`vendorchef_ai_day2.py` implements **VendorChef AI**, a restaurant procurement assistant built with Groq's OpenAI-compatible API (`openai/gpt-oss-120b`) and `ipywidgets`:

- **Intent Classification (`classify_intent`)**: Routes user messages across `supplier_search`, `price_compare`, `supplier_recommendation`, `purchase_order`, `supplier_complaint`, and `general`.
- **Supplier Discovery & Price Analysis (`find_suppliers`, `compare_prices`)**: Filters and ranks demo supplier quotations by ingredient and price.
- **Weighted Supplier Recommendation (`recommend_supplier`)**: Scores eligible suppliers (meeting minimum order quantities) by price, quality, delivery time, and reliability.
- **Purchase Order Drafts (`create_purchase_order_draft`)**: Generates draft purchase orders for human approval without placing orders.
- **Complaint Extraction (`extract_supplier_complaint`)**: Extracts structured JSON complaint details from natural-language reports.
- **Coordinator & Chat UI (`VendorChefAgent`)**: Maintains bounded conversation history and provides an interactive `ipywidgets` interface in Google Colab.

## Requirements

- Google Colab (or Python with `openai` and `ipywidgets` installed)
- `GROQ_API_KEY` configured in Google Colab Secrets

> **Note**: Supplier and ingredient records in the script are fictional demo data for learning purposes.
