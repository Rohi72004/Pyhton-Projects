# Project for Temprecture Converter

choice = input( " Convert from (C/F):").upper()
temp = float(input("Enter temperature: "))

if choice =="C":
    f = (temp * 9/5)+32
    print("Temprature in Faherenheit:", f)
elif choice =="F":
    c  = (temp - 32) * 5/9
    print("Temperature in Ceksius: ",c)
else:
    print("Invalid choice")