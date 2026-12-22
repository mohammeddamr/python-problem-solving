"""Service Config Factory — Day 05 | Independent solution
Videos: 51–60 (cumulative practice from video 1)
See README.md for requirements; no completed solution is provided.
"""
# ## Problem Description

# Three services receive optional configuration overrides. Write a configuration factory that starts from defaults and applies the supplied keyword options, while protecting the original defaults.

# ## Requirements

# 1. Define `build_config(name, **options)` returning a new dictionary containing `service`, `timeout`, `retries`, and `region`.
# 2. Default values are `timeout=30`, `retries=2`, and `region="eu"`.
# 3. Apply supplied options to the result, not the shared `defaults` dictionary.
# 4. Call the factory using `**profile["options"]` for each profile.
# 5. Print service configurations in the original profile order; then print the unchanged `defaults`.
# 6. If an additional option such as `trace=True` is provided, preserve it in the returned dictionary without changing the factory definition.

# ## Expected Output for the Provided Input

# ```text
# payments | timeout=45 | retries=2 | region=me
# search | timeout=30 | retries=0 | region=eu
# auth | timeout=10 | retries=3 | region=us
# Original Defaults: {'timeout': 30, 'retries': 2, 'region': 'eu'}
# ```


defaults = {"timeout": 30, "retries": 2, "region": "eu"}
profiles = [
    {"name": "payments", "options": {"timeout": 45, "region": "me"}},
    {"name": "search", "options": {"retries": 0}},
    {"name": "auth", "options": {"timeout": 10, "retries": 3, "region": "us"}},
]

# TODO: Define build_config(name, **options) with a new result each call.
# TODO: Use dictionary unpacking for each profile call.
# TODO: Print report; do not edit `defaults`.
#sol
defaults = {"timeout": 30, "retries": 2, "region": "eu"}
def build_config(name, **options): #inputs : (payment,timeout=45,region=me) and the options be and dict 
    config={}
    config["name"]=name
    for default in defaults:
        config.setdefault(default,defaults[default])
    config.update(options)
    return config

for service in profiles:
    service_config=build_config(service["name"],**service["options"])
    print(f"{service_config["name"]}",end="")
    for key,value in service_config.items():
        if key =="name": continue
        print(f" | {key}={value}",end="")
    print("")
print(f"default:{defaults}")

# ## Requirements

# 1. Define `build_config(name, **options)` returning a new dictionary containing `service`, `timeout`, `retries`, and `region`.
# 2. Default values are `timeout=30`, `retries=2`, and `region="eu"`.
# 3. Apply supplied options to the result, not the shared `defaults` dictionary.
# 4. Call the factory using `**profile["options"]` for each profile.
# 5. Print service configurations in the original profile order; then print the unchanged `defaults`.
# 6. If an additional option such as `trace=True` is provided, preserve it in the returned dictionary without changing the factory definition.

