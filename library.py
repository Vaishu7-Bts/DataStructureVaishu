n = int(input("Enter the number of members : "))
books = []

for i in range(n):
    x = int(input(f"Number of Books borrowed {i+1} : "))
    books.append(x) 

print("\nAll borrowed books list:", books)

avg = sum(books) / n
print("Average number of books borrowed : ", avg)

highest = max(books)
print("Highest number of books borrowed : ", highest)

lowest = min(books)
print("Lowest number of books borrowed : ", lowest)

zero_count = books.count(0)
print("Number of members who borrowed 0 books : ", zero_count)

freq = {}
for i in books:
    freq[i] = freq.get(i, 0) + 1
most_freq = max(freq, key=freq.get)

print("Most frequently borrowed number of books : ", most_freq)
