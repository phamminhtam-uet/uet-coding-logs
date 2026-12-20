s = input().strip()
while "()" in s or "[]" in s or "{}" in s:
  s = s.replace("()", "").replace("[]", "").replace("{}", "")
print("YES" if s == "" else "NO")  