What broke: min_years returned the last number in a range (so "0-2 yrs" = 2), which hid fresher posts. normalize_city looked up aliases case-sensitively. dedupe compared raw strings, so case differences created duplicates.

What I changed: min_years returns the smallest number; normalize_city lowercases before lookup; dedupe builds a lowercase key using the normalized city.

Added: search() in feed.py and GET /jobs (Flask) with city, q, fresher_only.
