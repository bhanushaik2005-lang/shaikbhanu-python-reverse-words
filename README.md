# Python Reverse Words in a Sentence

A simple Python program to reverse the order of words in a sentence.

## Author

**Shaik Bhanu**

## Repository Name

`shaikbhanu-python-reverse-words`

## File Name

`reverse_words.py`

## Description

This program accepts a sentence from the user and reverses the order of its words.

For example:

`Python is easy`

becomes:

`easy is Python`

## Features

* Accepts a sentence from the user
* Splits the sentence into words
* Reverses the order of the words
* Displays the original and reversed sentences

## Requirements

* Python 3.x

## How to Run

Run the program using:

```bash
python reverse_words.py
```

## Example

```text
Enter a sentence: Python is easy to learn
Original sentence: Python is easy to learn
Reversed words: learn to easy is Python
```

## Algorithm

1. Read a sentence from the user.
2. Use `split()` to separate the sentence into words.
3. Use `[::-1]` to reverse the list of words.
4. Use `" ".join()` to combine the reversed words.
5. Display the result.

## Time Complexity

**O(n)**

## Space Complexity

**O(n)**

## Repository Structure

```text
shaikbhanu-python-reverse-words/
│
├── reverse_words.py
└── README.md
```

## License

This project is created for educational purposes.

## Author

Shaik Bhanu
