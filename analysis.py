data = [10,20,30,40,50,60]
average = sum(data)/len(data)
#filter values greater than the average
above_average = [x for x in data if x > average]
print("Original data: ",data)
print("Average: ",average)
print("Values above average: ",above_average)
