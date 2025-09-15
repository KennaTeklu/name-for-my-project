from product_data import products
# TODO: Step 1 - Print out the products to see the data that you are working with.
print("Available products:")
for i, product in enumerate(products[:5]):  # To show first 5 products
    print(f"{i+1}. {product['name']}: {product['tags']}")
print("...\n")


# TODO: Step 2 - Create a list called customer_preferences and store the user preference in this list.
customer_preferences = []

response = ""
while response != "N":
    print("Input a preference:")
    preference = input().strip().lower() # put our input in lowercase (conversion)
    # Add the customer preference to the list

    response = input("Do you want to add another preference? (Y/N): ").upper() # Response needs to be either Y/N but wouldn't work in lowercase hadn't we converted to uppercase here
  

# TODO: Step 3 - Convert customer_preferences list to set to eliminate duplicates.
customer_preferences_set = set(customer_preferences)
print(f"\nYour preferences (without duplicates): {customer_preferences_set}")


# TODO: Step 4 - Convert the product tags to sets in order to allow for faster comparisons.
converted_products = []

for product in products:
    converted_product = {
        "name": product["name"],
        "tags": set(tag.lower() for tag in product["tags"])  #case sensitive here as well
    }
    converted_products.append(converted_product)


# TODO: Step 5 - Write a function to calculate the number of matching tags
def count_matches(product_tags, customer_tags):
    '''
    Args:
        product_tags (set): A set of tags associated with a product.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        int: The number of matching tags between the product and customer.
    '''
    #pass
 return len(product_tags.intersection(customer_tags))



# TODO: Step 6 - Write a function that loops over all products and returns a sorted list of matches
def recommend_products(products, customer_tags):
    '''
    Args:
        products (list): A list of product dictionaries.
        customer_tags (set): A set of tags associated with the customer.
    Returns:
        list: A list of products containing product names and their match counts.
    '''
    #pass
    recommendations = []
    
    for product in products:
        match_count = count_matches(product["tags"], customer_tags)
        if match_count > 0:  # Only include products with at least one match
            recommendations.append({
                "name": product["name"],
                "match_count": match_count
            })
    
    # Sort by match count in descending order (It's already reversed, descending)
    recommendations.sort(key=lambda x: x["match_count"], reverse=True)
    return recommendations


# TODO: Step 7 - Call your function and print the results
recommendations = recommend_products(converted_products, customer_preferences_set)

print("\nRecommended Products:")
if recommendations:
    for product in recommendations:
        print(f"- {product['name']} ({product['match_count']} match(es))")
else:
    print("No products match your preferences.")



# DESIGN MEMO (write below in a comment):
# 1. What core operations did you use (e.g., intersections, loops)? Why?
# to find common tags I used sets and set intersection. loops were used too (iteration reason)
# 2. How might this code change if you had 1000+ products?
# if I had 1k+ products instead of just writting all of them here which would be nightmare would have some csv database thingy and connected them. I used googlesheet somewhere else when I was working on some personal project but might be ineffective. I once learned that data could have more dimensions than sheets could handle and to maybe put it in some matrix blah blah. I didn't understand it completely but as many say maybe using sql database might solve the problem.
# and also instead of having the user get everything on one page which could overload the computer, I would limit the number of products per page and have multiple pages per search results...
# I would have also added more and more tags to make it better for sorting. 
# sorting by name, price or whatnot. I would want to make sure that the user would have best experience.
