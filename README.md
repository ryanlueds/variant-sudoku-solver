# Variant Sudoku Solving with Z3
- forcing.py solves [forcing](https://sudokupad.app/jcdh680q0f) ([LMG](https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000RBZ))
- fourteen.py solves [fourteen](https://f-puzzles.com/?id=yz8o8s39) ([LMG](https://logic-masters.de/Raetselportal/Raetsel/zeigen.php?id=000785))

I chose these puzzles for two separate reason:
 1. Forcing: This one is actually a surprisingly approachable Sudoku which took me around 10 minutes (way faster than my times for typical variant Sudoku; also rated 2/5 stars on Logic Masters Germany). However, for a machine, there are no clues penned into the initial grid. I figured if any Sudoku would stump solvers, it would be this one (assumption disproven).
 2. Fourteen: This one is incredibly difficult. It took me around two or three hours (rated 5/5 stars on Logic Masters Germany). However, it has a lot of penned in clues (each constraining search space).

Also, both of these puzzles are absolutely brilliant. I would recommend anyone to solve these on their own first :)
# Results
```
forcing.py: solved in 126.99 seconds
fourteen.py: solved in 100.18 seconds
```
Interestingly enough, it spent more time on the significantly easier (for humans) puzzle!

# Usage
Be sure to install z3 in your python env
```
$ python [forcing.py|fourteen.py]
```
