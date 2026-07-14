#3 *args()
def calculate_tax(*salaries):
    try:
        taxes = list(map(lambda x:x*0.1, salaries))
        return sum(taxes)
    except TypeError:
        print("Invalid salary type")
    except Exception as e:
        print(e)
print(calculate_tax(5000,7000,9000))