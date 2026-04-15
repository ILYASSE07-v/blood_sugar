def min_max(listt):
	small = listt[0]
	mac = listt[0]
	for item in listt:
		if item >= mac:
			mac = item
		if item <= small :
			small = item
	return mac, small
	
days_onlymorn = int(input("enter how many days with one result: "))
days_3 = int(input("enter how many days with 4 results "))
day1=[]
day2=[]
avg=[]
som = 0
somme = 0
som2 = 0


for i in range(days_onlymorn):
	k = float(input(f"day {i + 1}: enter the result of the one day: "))
	day1.append(k)
for result in day1:
	som += result
	
for j in range(days_3):
	for i in range(4):
		k = float(input(f"day {j + 1}: enter the {i + 1}th result of the four day: "))
		day2.append(k)
	for l in day2:
		somme += l
	average2 = somme / 4
	print("the average of that day is: ", average2)
	somme = 0
	day2 = []
	som2 += average2
	
	
average3 = som2 / days_3
average1 = som / days_onlymorn
print(f"the avrage of one days is: {average1} \n here's a list {day1}")
print(f"the avrage of four days is: {average3} \n here's a list {avg}")
print(f"the average of the last {days_3 + days_onlymorn} is: {(average1 + average3) / 2}")
