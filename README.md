# Magicpin Bot Project

## Overview
This project implements a simple message generation bot using a function `compose()`.

The bot generates personalized messages for merchants based on:
- Performance data (CTR)
- Research updates
- Customer recall reminders
- Activity signals

## Files

- bot.py -> Contains main logic (compose function)
- test.py -> Used to test the function
- submission.jsonl -> Contains multiple generated message outputs

## How to Run

1. Open terminal in project folder
2. Run:
   python test.py

## Output

The program prints a dictionary with:
- body (message)
- cta (call to action)
- send_as (sender type)
- suppression_key
- rationale

## Notes

- Messages are personalized using merchant name and offers
- Different triggers generate different types of messages