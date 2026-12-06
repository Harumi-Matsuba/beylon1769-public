#!/bin/sh
# French reference text for the letter 4-gram score (src/control.py, src/est_control.py):
# three Project Gutenberg books (Candide #4650, Le comte de Monte-Cristo I #17989, George Sand,
# Correspondance 3 #13838). They are not part of this repository.
mkdir -p corpus
for n in 4650 17989 13838; do
  curl -sL -o corpus/pg$n.txt "https://www.gutenberg.org/cache/epub/$n/pg$n.txt"; sleep 2
done
ls -l corpus
