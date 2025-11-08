import stripe
import os
from pprint import pprint

# Set your secret key. Remember to switch to your live secret key in production.
# You should get this from an environment variable for security.
stripe.api_key = os.environ.get("STRIPE_SECRET_KEY", "your_test_secret_key_here")

def create_stripe_subscription(customer_id, price_id):
    """
    Creates a Stripe subscription for a given customer and price (plan).
    """
    try:
        # Create the subscription
        subscription = stripe.Subscription.create(
            customer=customer_id,
            items=[{"price": price_id}],
            # collection_method='charge_automatically' is default
        )
        
        print(f"Subscription created successfully for customer {customer_id}:")
        pprint(subscription)
        return subscription
        
    except stripe.error.StripeError as e:
        # Handle errors from the Stripe API
        print(f"Stripe Error: {e}")
        return None
    except Exception as e:
        # Handle other exceptions
        print(f"An error occurred: {e}")
        return None

# Example usage (replace with your actual IDs)
# customer_id_example = "cus_XXXXXXXXXXXXXX"
# price_id_example = "price_XXXXXXXXXXXXXX" 
# create_stripe_subscription(customer_id_example, price_id_example)
