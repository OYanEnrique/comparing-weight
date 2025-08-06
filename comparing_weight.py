#Comparing Weight
greater_weight=0.0
lower_weight=0.0
for users in range (0,5):
	weight=float(input('How much do you weight in kg?'))
	if users == 0:
		lower_weight=weight
		greater_weight=weight
	else:
		if weight > greater_weight:
			greater_weight = weight
		if weight < lower_weight:
			lower_weight = weight
		
print(f'The greater weight is: {greater_weight} kg')
print(f'The lower weight is {lower_weight} kg')