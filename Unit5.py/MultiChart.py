import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
sales = [1000, 2000, 1500, 3000]
profit = [200, 500, 300, 800]

plt.figure(figsize=(10, 6))

plt.subplot(2, 2, 1)
plt.plot(months, sales)
plt.title("Monthly Sales")

plt.subplot(2, 2, 2)
plt.scatter(sales, profit)
plt.title("Sales vs Profit")

plt.subplot(2, 2, 3)
plt.bar(months, profit)
plt.title("Monthly Profit")

plt.subplot(2, 2, 4)
plt.hist(sales)
plt.title("Sales Distribution")

plt.tight_layout()
plt.savefig("dashboard.png")
plt.show()