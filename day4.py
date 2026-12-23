#A weather  dept tracks temperature throughout the day.6am-22c,9-26,12-32,3-35,6-30,9-25 you have to draw the graph and marker should be there colour is red.


# import matplotlib.pyplot as plt

# time=['6am','9am','12pm','3pm','6pm','9pm']
# temperature=[22,26,32,35,30,25]
# plt.plot(time,temperature,marker='o',color='red')
# plt.title("temperature throughout the day",fontsize=20,color="blue")
# plt.xlabel("Time")
# plt.ylabel("Temperature (°C)")
# plt.show()


#bar graph
# import matplotlib.pyplot as plt
# students=["Aditi","swati","Anu","Anvi","sara"]
# marks=[90,80,70,60,50]
# colors=["red","blue","green","yellow","pink"]
# plt.bar(students,marks,color=colors)
# plt.title("Student Marks",fontsize=20,color="pink")
# plt.xlabel("Students")
# plt.ylabel("Marks")
# plt.show()

# #you are working as data analyst in ecommerce company,your manager wants to analyze the sales performance of five products in dec phone-85000,laptop-1,00,5000,tab-40000,headphone-15000,watch-25000 you have to draw the graph and color is green.

# import matplotlib.pyplot as plt
# products=["phone","laptop","tab","headphone","watch"]
# sales=[85000,100500,40000,15000,25000]
# plt.bar(products,sales,color="pink")
# plt.title("Sales v/s products")
# plt.xlabel("Products")
# plt.ylabel("Sales")
# plt.show()

#A trainer wants to analyze the marks od 20 students 
import matplotlib.pyplot as plt
marks=[40,80,90,58,45,71,46,89,23,78,96,45,72,63,52,88,90,67,45,78]
plt.hist(marks,bins=5,color="pink")
plt.show()

# change the color of diff bins in histogram