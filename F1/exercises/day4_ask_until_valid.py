# Day 4: while loops
#
# Part A: keep asking "How many users? " until the answer is a whole number
#         (use while True, .isdecimal() and break). Then print "OK: N users".
#
# Part B: a free trial lasts 14 days. Use a while loop to count down the days
#         left, printing only on days 14, 7, 3 and 1 (hint: use continue to skip the others).
#         After the loop, print "Trial ended".
#
# Expected output (typing "five", then "", then "5"):
# How many users? five
# Please type a whole number.
# How many users?
# Please type a whole number.
# How many users? 5
# OK: 5 users
# 14 days left
# 7 days left
# 3 days left
# 1 days left
# Trial ended
#
# Extra (optional): print "1 day left" instead of "1 days left".

# Your code below this line

while True:
    user = input("How many users? ")
    if user.isdecimal():
        break
    else:
        print("Please type a whole number.")
print(f'OK: {user} users')

days = 14
while days > 0:
    if days not in (14, 7, 3, 1):
        days = days - 1
        continue
    print(f'{days} days left')
    days = days - 1
print('Trial ended')