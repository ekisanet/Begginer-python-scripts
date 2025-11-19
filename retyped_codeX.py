#ICT PROJECT END YEAR
#STEP 1:
import os
import base64
import requests

#STEP 2:
CLIENT_ID=os.getenv("PAYPAL_CLIENT_ID")
CLIENT_SECRET_KEY=os.getenv("PAYPAL_SECRET_KEY")
if not CLIENT_ID or not CLIENT_SECRET_KEY:
    raise ValueError("PayPal credentials (CLIENT_ID, CLIENT_SECRET_KEY) are missing.")
#STEP 3:
try:
    auth=base64.b64encode(f"{CLIENT_ID}:{CLIENT_SECRET_KEY}".encode()).decode()
except Exception as e:
    raise ValueError(f"Error encoding credentials: {e}")
#STEP 4:GET A PAYPAL TOKEN

token_expiry_time = None

def get_paypal_token():
    global token_expiry_time
    if token_expiry_time and datetime.utcnow() < token_expiry_time:
        return cached_token  # Return cached token if valid
    
    url = "https://api.paypal.com/v1/oauth2/token"
    ...
    response_data = response.json()
    token_expiry_time = datetime.utcnow() + timedelta(seconds=response_data['expires_in'])
    return response_data["access_token"]


#STEP 5
def get_cc_info():
    """Prompts the user to enter credit card information."""
    print("Please enter the following credit card information: ")
    card_number = input("Enter Card Number (16 digits): ")
    while len(card_number) != 16 or not card_number.isdigit():
        card_number = input("Invalid input. Enter Card Number (16 digits): ")
    
    expire_month = input("Enter expiration month (MM): ")
    while not (expire_month.isdigit() and 1 <= int(expire_month) <= 12):
        expire_month = input("Invalid input. Enter expiration month (MM): ")
    
    expire_year = input("Enter expiration year (YYYY): ")
    while not (expire_year.isdigit() and len(expire_year) == 4):
        expire_year = input("Invalid input. Enter expiration year (YYYY): ")
    
    card_type = input("Enter the Card Type (e.g., Visa, Mastercard): ")
    cvv2 = input("CVV2 (3 digits): ")
    first_name = input("First Name: ")
    last_name = input("Last Name: ")
    
    return {
        "credit_card": {
            "number": card_number,
            "type": card_type,
            "expire_month": expire_month,
            "expire_year": expire_year,
            "cvv2": cvv2,
            "first_name": first_name,
            "last_name": last_name,
        }
    }

#STEP 6
def process_cc_info(token, amount):
    """
    Processes a credit card transaction using PayPal API.
    
    Args:
        token (str): PayPal API access token.
        amount (float): The amount to charge in KES.
    
    Returns:
        tuple: (status_code, response_json) from the PayPal API or (None, None) on failure.
    """
    if not token or not isinstance(amount, (int, float)):
        raise ValueError("Invalid token or amount.")

    url = "https://api.paypal.com/v1/payments/payment"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json",
    }
    
    # Get credit card info
    cc_info = get_cc_info()
    if not cc_info:
        print("[ERROR] Credit card information is invalid.")
        return None, None
    
    payload = {
        "intent": "sale",
        "payer": {
            "payment_method": "credit_card",
            "funding_instruments": [cc_info],
        },
        "transactions": [
            {
                "amount": {"total": f"{amount:.2f}", "currency": "KES"},
                "description": "payment for goods or services",
            }
        ],
    }
    
    try:
        response = requests.post(url, headers=headers, json=payload)
        response.raise_for_status()
        return response.status_code, response.json()
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] Failed to process transaction: {e}")
        return None, None


    #STEP 7:
def extract_cash(token):
    """
    Repeatedly attempts to perform transactions until funds are insufficient or an error occurs.
    
    Args:
        token (str): PayPal API access token.
    """
    if not token:
        raise ValueError("Token is required for extracting cash.")

    amount = 100.00
    while True:
        print(f"[*] Attempting transaction of Ksh.{amount}...")
        status_code, response = process_cc_info(token, amount)

        if status_code == 201:
            print(f"[SUCCESS] Transaction successful for Ksh.{amount}.")
        elif (
            status_code == 400 
            and response 
            and "name" in response 
            and "INSUFFICIENT_FUNDS" in response["name"]
        ):
            print("[INFO] Insufficient funds, stopping transactions.")
            break
        else:
            print(f"[ERROR] Transaction failed. Response: {response}")
            break

#STEP 8 EXECUTE CODE
if __name__ == "__main__":
    token = get_paypal_token()
    if token:
        extract_cash(token)
    else:
        print("[ERROR] Unable to retrieve PayPal token. Exiting.")
