nums = [float(x) for x in open("/work/number.txt") if x.strip()]

print("Count:", len(nums))
print("Average:", sum(nums) / len(nums))
print("Max:", max(nums))