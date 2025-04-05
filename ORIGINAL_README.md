---
title: 'HG2051 Individual assignment (Quiz makeup)'
---

##   Introduction

This is a small project for HG2051 designed to replace Quiz 1. Your code will be assessed based on its functionality and efficiency.

- The goal of this assignment is to demonstrate your programming and reasoning abilities.

- This project involves sorting, searching, and classifying lexical resources. Submission requirements include your data, output, and annotated code along with a short writeup describing your goals, process, and results.

## Multilingual search

There are very few search tools that will allow you to find matches based on multiple tiers. For this assignment you will develop a program that will return matches from multiple levels of an interlinear text. The `project1.py` script in this repository has some basic code to get you started.

1. Two texts from the Bulang language have been placed in the `data` subfolder of this repository. These will be the texts that you will use to develop your tool.

2. Write a Python script that will read in the text, store it, and allow for a user to search the data on multiple levels simultaneously, i.e. *text*, *gloss*, *part of speech (POS)*. The idea here is that the user should be able to query for all `nouns` that have the gloss **dog**, and look at all sentences with those forms in order to observe the context in which they occur. The implementation should enable searching using at least two levels of annotation (i.e. *text*, *gloss*), but will receive a higher score if more than two annotation levels are supported, as well as if forward and backward searches (i.e. "all words with POS `n` preceded by POS `clitic`") are possible.

> The search query can be implemented either through user interaction or via editing the script itself or some other method - whichever way you choose, this should be clearly documented. The script should also return data in some way, either by printing to the terminal or writing to a file.

3. Once your Python script is working for the first text you selected, test it on the second text to make sure that it works, and make any necessary changes so that it works for both texts. Finally, modify your program so that you can search across both texts simultaneously.

4. Replace this README file with a writeup describing your process and thoughts about the code and ways in which it could be improved or extended.
