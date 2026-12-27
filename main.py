import argparse, getpass, json
COMMON={"password","password123","qwerty","12345678","letmein","admin","iloveyou"}
def evaluate(value,min_length=15):
    issues=[]
    if len(value)<min_length: issues.append(f"Use at least {min_length} characters")
    if value.casefold() in COMMON: issues.append("Avoid common passphrases")
    if value and len(set(value))==1: issues.append("Avoid repeated single characters")
    return {"length":len(value),"policy_passed":not issues,"feedback":issues}
def main():
    p=argparse.ArgumentParser(); p.add_argument("--min-length",type=int,default=15); a=p.parse_args()
    if a.min_length<1: p.error("minimum length must be positive")
    print("Use a sample passphrase; do not enter an active account password.")
    print(json.dumps(evaluate(getpass.getpass("Sample passphrase: "),a.min_length),indent=2))
if __name__=="__main__": main()
