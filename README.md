# Password strength checker

Day 4 of my learning log. A small python script that scores a password out of 6 and says why - the same checklist websites use: length, upper and lowercase, numbers, symbols, and whether it's one of the most common passwords around.

Run it:
```
python3 password_check.py          # asks for the password
python3 password_check.py hunter2  # or pass it straight in
```
It doesn't store or send anything, it just reads the string you give it.

What it prints (made-up example passwords):
```
$ python3 password_check.py hunter2
score: 2/6 (weak)
  - make it at least 8 characters
  - 12+ characters is even better
  - add an uppercase letter
  - add a symbol

$ python3 password_check.py correct-horse-battery-99
score: 5/6 (strong)
  - add an uppercase letter

$ python3 password_check.py password
score: 0/6 (weak)
  - this is one of the most common passwords there is
```

What I learned:
- length beats everything. a long plain phrase scores better than a short "clever" one
- the common-password check has to come last and just zero the score, otherwise "password1!" would pass
- `sys.argv` is easier to test with, `input()` is friendlier for people
- the regexes are the simple ones: `\d` has a digit, `[A-Z]` has uppercase, `[^a-zA-Z0-9]` has a symbol

Interview answer I'd give: "I'd check length first, then character variety, then compare against a common-password list. and I wouldn't print the password back or log it anywhere."

Not covered: real entropy estimates like zxcvbn, checking breached passwords through haveibeenpwned's k-anonymity API.
