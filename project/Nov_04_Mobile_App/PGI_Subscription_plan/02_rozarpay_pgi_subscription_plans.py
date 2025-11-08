import razorpay
import os
from pprint import pprint

# Set your API keys. Get them from environment variables for security.
RAZORPAY_KEY_ID = os.environ.get("RAZORPAY_KEY_ID", "your_test_key_id_here")
RAZORPAY_SECRET = os.environ.get("RAZORPAY_SECRET", "your_test_secret_here")

# Initialize the Razorpay client
client = razorpay.Client(auth=(RAZORPAY_KEY_ID, RAZORPAY_SECRET))

def create_razorpay_subscription(plan_id, total_count=12):
    """
    Creates a Razorpay subscription for a specific plan.
    Note: Customer details and payment flow are typically handled on the frontend
    and linked via a callback URL.
    """
    try:
        # Create the subscription object
        subscription_data = {
            'plan_id': plan_id,
            'total_count': total_count, # Number of billing cycles
            'customer_notify': 1, # Notify customer via email/SMS
            # 'addons': [...], # Optional addons
            # 'notes': {...}  # Optional notes
        }
        
        subscription = client.subscription.create(subscription_data)
        
        print(f"Subscription created successfully for plan {plan_id}:")
        pprint(subscription)
        return subscription

    except Exception as e:
        print(f"An error occurred: {e}")
        return None

# Example usage (replace with your actual plan ID)
# plan_id_example = "plan_XXXXXXXXXXXXXX"
# create_razorpay_subscription(plan_id_example)
