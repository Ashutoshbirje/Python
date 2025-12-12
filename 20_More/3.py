engagement_data = [[100, 50, 20],[120, 60, 25],[80, 40, 15],[150, 70, 30],[90, 45, 18]
]

total_l, total_c, total_s = sum(e[0] for e in engagement_data), sum(e[1] for e in engagement_data), sum(e[2] for e in engagement_data)
num_p = len(engagement_data)
avg_l, avg_c, avg_s = total_l / num_p, total_c / num_p, total_s / num_p

print("Total Likes:", total_l)
print("Total Comments:", total_c)
print("Total Shares:", total_s)
print("Average Likes per Post:", avg_l)
print("Average Comments per Post:", avg_c)
print("Average Shares per Post:", avg_s)
