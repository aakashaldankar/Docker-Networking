import requests
import os
import logging

logging.basicConfig(level=logging.INFO)

ADDER_URL=os.getenv("ADDER_URL", "http://adder:8000")

def main():
    print("-"*50)
    print("Distributed Added Demo")
    print("-"*50)

    a=input("Enter first number: ")
    b=input("Enter second number: ")

    logging.info(f"Sending {a} and {b} to adder service at {ADDER_URL}. ")

    try: 
        response=requests.post(f"{ADDER_URL}/add",json={'a': float(a), 'b': float(b)}, timeout=5)
        response.raise_for_status()
        result=response.json()['result']
        logging.info(f"Response from added container: {a} + {b} = {result}")
    
    except requests.exceptions.ConnectionError:
        print(f"Could not connect to added service: {ADDER_URL}")
    except Exception as e:
        print(f"Error: {e}")

if __name__=='__main__':
    main()
