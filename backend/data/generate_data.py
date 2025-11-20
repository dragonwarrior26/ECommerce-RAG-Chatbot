import json
import random

def generate_products(num_products=10005):
    categories = ["Laptops", "Smartphones", "Audio", "Wearables", "Cameras", "Gaming", "Accessories", "Home Automation"]
    adjectives = ["Pro", "Ultra", "Max", "Lite", "Slim", "Gaming", "Elite", "Studio", "Air", "Mini"]
    nouns = ["Book", "Phone", "Buds", "Watch", "Cam", "Station", "Hub", "Pod", "Vision", "Tab"]
    
    products = []
    
    # Reliable Unsplash Image IDs (Direct URLs to avoid redirects/expiration issues if possible, 
    # but source.unsplash.com is deprecated. Using images.unsplash.com with specific photo IDs is better)
    # Format: (Photo ID, Width)
    image_ids = {
        "Laptops": "photo-1517336714731-489689fd1ca4",
        "Smartphones": "photo-1511707171634-5f897ff02aa9",
        "Audio": "photo-1505740420928-5e560c06d30e",
        "Wearables": "photo-1523275335684-37898b6baf30",
        "Cameras": "photo-1516035069371-29a1b244cc32",
        "Gaming": "photo-1603302576837-6378864aacd5",
        "Accessories": "photo-1625772452859-1c03d5bf1137",
        "Home Automation": "photo-1558002038-1091a166111c"
    }

    for i in range(1, num_products + 1):
        category = random.choice(categories)
        name = f"{random.choice(adjectives)} {random.choice(nouns)} {random.randint(1, 9000)}"
        
        # Pricing logic
        base_price = round(random.uniform(19.99, 2999.99), 2)
        discount_pct = random.choice([0, 5, 10, 15, 20, 25, 30])
        mrp = round(base_price * (1 + discount_pct / 100), 2)
        price = base_price # The selling price
        
        rating = round(random.uniform(3.5, 5.0), 1)
        reviews = random.randint(10, 5000)
        
        description = f"Experience the future with the {name}. Featuring top-tier specs in the {category} category. " \
                      f"Designed for those who demand excellence. Includes {random.randint(1, 3)}-year warranty."

        # Construct image URL
        img_id = image_ids.get(category, image_ids["Accessories"])
        image_url = f"https://images.unsplash.com/{img_id}?auto=format&fit=crop&w=500&q=60"

        product = {
            "id": str(i),
            "name": name,
            "category": category,
            "price": price,
            "mrp": mrp,
            "discount": discount_pct,
            "rating": rating,
            "reviews": reviews,
            "description": description,
            "image": image_url
        }
        products.append(product)

    return products

if __name__ == "__main__":
    data = generate_products()
    with open("products.json", "w") as f:
        json.dump(data, f, indent=4)
    print(f"Generated {len(data)} products in products.json")
