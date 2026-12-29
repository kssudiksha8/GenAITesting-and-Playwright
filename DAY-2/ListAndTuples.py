#List operations

results = ["PASS", "FAIL", "PASS", "PASS"]
results.append("FAIL")
print(len(results))
print(results.count("FAIL"))

#String split operation

parts = "TC_LOGIN_007".split("_")
print(parts, parts[1])

#Tuple operations
env = ("staging", "chrome", 120)
print(env)
env[0] = "prod"
print(env)