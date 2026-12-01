'''



5. Number Sum: User પાસેથી એક number લો અને 1 થી તે number સુધીના બધા even numbers
નો sum calculate કરો. while loop અને function નો ઉપયોગ કરો.
1. Sum of Digits: User પાસેથી એક number લો અને while loop નો ઉપયોગ કરીને તેના બધા digits
નો sum calculate કરો. Example: 1234 → 10
2. Reverse a Number: User પાસેથી એક number લો અને તેને reverse કરો. Example: 12345 →
54321
3. Multiplication Table: User પાસેથી એક number લો અને તેનો multiplication table 1 થી 10
સુધી print કરો.
4. Prime Number Checker: User પાસેથી એક number લો અને check કરો કે તે prime number છે
કે નહીં.
5. Palindrome Number: User પાસેથી એક number લો અને check કરો કે તે palindrome છે કે નહીં.
Example: 121 → Palindrome, 123 → Not Palindrom'''

'''1. Number Guessing Game: 1 થી 50 વચ્ચેનો random number guess કરવાનો game બનાવો.
Maximum 5 attempts આપો. while અને break નો ઉપયોગ કરો.


number = 40
i = 1
while i <=5:
    guess = int(input("guess the number:"))
    if guess == number:
        print("yaah!,your are correct")
        break
    elif guess > number:
        print("yor provided number is high")
    else:
        print("your provided number is low")
    i = i + 1
if i > 5:
    print("Game over")
    print("Correct number is:",number)'''


'''2. Even-Odd Counter: User પાસેથી 10 numbers લો. કેટલા even અને કેટલા odd છે તે count કરો.
while loop અને function નો ઉપયોગ કરો.

i = 1
even = 0
odd = 0

while i <=10:
    number = int(input("provide 10 number:"))
    if number%2==0:
        even=even+1
    else:
        odd= odd+1
    i = i+1
print(even)
print(odd)'''

'''3. Student Grade Calculator: 5 subjects ના marks લો. Total, percentage અને grade calculate
કરવા અલગ functions બનાવો.'''

def number(hindi,math,phisics,gujarati,chemestery):
    return(hindi+math+phisics+gujarati+chemestery)


4. ATM Menu: Balance check, deposit અને withdraw માટે menu બનાવો. User exit પસંદ કરે ત્યાં
સુધી menu ચાલુ રાખો.

print("Hello Sir, Welcome in Kotak Mahindra Bank")

menu = input("what you want to do: press 1 for balance inqury, press 2 for withdrawal, press 3 for pin change")  

while menu == exit:
    if menu ==1:
        print('your total balance is 1000$, for Exit press 0')
    elif menu==2:
        print("how much money you want to withraw, for Exit press 0")
    elif menu ==3:
        print("Enter your mobile number:")
    else:
        print("Thanks for visit")








