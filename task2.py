# 1
a = 10
b = 6
print("1.", a & b)

# 2
x = 12
y = 5
print("2.", x | y)

# 3
num = 8
print("3.", ~num)

# 4
a = 15
b = 9
print("4.", a ^ b)

# 5
num = 7
print("5.", num << 2)

# 6
num = 20
print("6.", num >> 1)

# 7
a = 6
b = 3
print("7.", a & b)

# 8
a = 6
b = 3
print("8.", a ^ b)

# 9
s = "hi"
print("9.", s * 4)

# 10
s = "python"
print("10.", s * 3)

# 11
a = "super"
b = "man"
print("11.", a + b)

# 12
a = "hello"
b = " "
c = "world"
print("12.", a + b + c)

# 13
name = "Rahul"
print("13.", name * 5)

# 14
s1 = "hello"
s2 = "python"
print("14.", s1 + s2)

# 15
name = "Rahul"
print("15.", type(name))

# 16
age = int("22")
print("16.", age)

# 17
a = 10
b = 20
print("17.", a + b)

# 18
m1 = 80
m2 = 90
avg = (m1 + m2) / 2
print("18.", avg)

# 19
a = 2
b = 5
print("19.", 3*a*2 + b - 2)

# 20
num = "10"
print("20 before:", type(num))
num = int(num)
print("20 after:", type(num))

# 21
num = "1234"
print("21.", num[-1])

# 22
num = 456
print("22.", num % 10)

# 23
num = 456
print("23.", num // 10)

# 24
num = 456
print("24.", (num // 10) % 10)

# 25
num = 54321
print("25.", num % 10)

# 26
if 10 >= 5:
    print("26. 10 is greater than or equal to 5")

# 27
num = 60
if num > 50:
    print("27. Number greater than 50")

# 28
age = 20
if age >= 18:
    print("28. Eligible")

# 29
num = 150
if num > 100:
    print("29. Number greater than 100")

# 30
num = 5
if num >= 0:
    print("30. Number is positive")

# 31
num = 8
if num % 2 == 0:
    print("31. Even")
else:
    print("31. Odd")

# 32
marks = 40
if marks >= 35:
    print("32. Pass")
else:
    print("32. Fail")

# 33
num = -5
if num >= 0:
    print("33. Positive")
else:
    print("33. Negative")

# 34
num = 15
if num > 10:
    print("34. Greater than 10")
else:
    print("34. Not greater than 10")

# 35
age = 20
height = 170
weight = 65

if age >= 18:
    if height >= 160:
        if weight >= 60:
            print("35. Selected")
        else:
            print("35. Rejected")
    else:
        print("35. Rejected")
else:
    print("35. Rejected")

# 36
marks = 70
age = 18

if marks >= 60:
    if age >= 17:
        print("36. Admission Granted")
    else:
        print("36. Admission Rejected")
else:
    print("36. Admission Rejected")

# 37
age = 17
height = 160
weight = 55

if age >= 16:
    if height >= 150:
        if weight >= 50:
            print("37. Selected")
        else:
            print("37. Rejected")
    else:
        print("37. Rejected")
else:
    print("37. Rejected")

# 38
day = 1
match day:
    case 1:
        print("38. Sunday")

# 39
color = 2
match color:
    case 2:
        print("39. Blue")

# 40
fruit = 4
match fruit:
    case 4:
        print("40. Banana")