# bigest_prefix.py

This program finds the longest common prefix shared by all given words. 

It reads an integer `n` (the number of words), then reads `n` words from input. Starting with the first word as a candidate prefix, it iteratively shortens the prefix by removing the last character until every subsequent word starts with it. If the prefix is reduced to nothing, it means no common prefix exists. Finally, it prints the resulting longest common prefix (or an empty string if none exists).