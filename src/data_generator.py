
import pandas as pd
import random


class SyntheticDataGenerator:

    def __init__(self, config):
        self.config = config
        random.seed(config["random_seed"])

    def generate_customers(self):
        customers = []

        for i in range(self.config["num_customers"]):
            customers.append({
                "customer_id": i + 1,
                "customer_name": f"Customer_{i + 1}",
                "city": random.choice(
                    ["Hyderabad", "Chennai", "Bangalore", "Delhi", "Mumbai"]
                ),
                "age": random.randint(18, 60)
            })

        return pd.DataFrame(customers)

    def generate_products(self):
        products = []

        for i in range(self.config["num_products"]):
            products.append({
                "product_id": i + 1,
                "product_name": f"Product_{i + 1}",
                "price": round(random.uniform(100, 5000), 2),
                "category": random.choice(
                    ["Electronics", "Clothing", "Books", "Furniture"]
                )
            })

        return pd.DataFrame(products)

    def generate_orders(self):
        orders = []

        for i in range(self.config["num_orders"]):
            orders.append({
                "order_id": i + 1,
                "customer_id": random.randint(
                    1, self.config["num_customers"]
                ),
                "product_id": random.randint(
                    1, self.config["num_products"]
                ),
                "quantity": random.randint(1, 5)
            })

        return pd.DataFrame(orders)
