import random

def generate_password(length:int=10, upper:bool=True,lower:bool=True, 
                              numbers:bool = True,symbols:bool = True) -> str:
            """returns a random generated password (psuedo random)."""
            up_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
            low_case = "ABCDEFGHIJKLMNOPQRSTUVWXYZ".lower()
            nums = "0123456789"
            syms = "{}[]()$#@!%&*?~/"

            final = ((up_case if upper else "") + 
                     (low_case if lower else "") + 
                     (nums if numbers else "") + 
                     (syms if symbols else "")
                    )
        
            return "".join(random.choices(final, k=length))
