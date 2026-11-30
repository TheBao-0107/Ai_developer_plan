# 可选挑战：合计旧票根上的张数，跳过无法转成整数的文本。
# 在下面写你的代码
old_ticket_list = ["2", "模糊", "", "3"]
ticket_count = 0
for ticket in old_ticket_list:
    try:
        ticket = int(ticket)
    except ValueError:
        pass
    else:
        ticket_count += ticket
print(f"合计 {ticket_count} 张")
