timeout_report_dict = {"preview": 2, "capture": 0, "encode": 4}
for key,value in timeout_report_dict.items():
    printStr = "正常"
    if value > 0:
        printStr = "需检查"
    print(f"{key}：{value} 次，{printStr}")
print(f"超时总次数：{sum(timeout_report_dict.values())}")

##################################################################
wrongName = "\tPeter\n   "
print(wrongName)
print(f"{wrongName.strip()},lets go")
print(f"{wrongName.rstrip()},lets go")
print(f"{wrongName.lstrip()},lets go")

testJson1 = ["ChatGPT.exe","Claude.exe","Gemini.exe"]
for testJson in testJson1:
    print(f'{testJson.removesuffix(".exe")}',end=" ")
print("")
print(1+7)
print(9-1)
print(2 ** 3)
print(1*8)
print(8/1)

favouriteNum = (17-10)
printMessage = f"my favourite num is '{favouriteNum}'"
print(f"{printMessage}")

