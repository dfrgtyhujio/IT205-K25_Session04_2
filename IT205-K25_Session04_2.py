total_revenue = 0
high_revenue_days = 0

for i in range(0, 7):
    revenue = int(input(f"Nhập doanh thu ngày {i+1}: "))
    
    total_revenue += revenue
    
    if revenue >= 5000000:
        high_revenue_days += 1

avg_revenue = total_revenue / 7

print('--- BÁO CÁO DOANH THU TUẦN RIKKEI STORE ---')
print(f'Tổng doanh thu cả tuần: {total_revenue} VND')
print(f'Doanh thu trung bình mỗi ngày: {avg_revenue} VND')
print(f'Số ngày đạt doanh thu mục tiêu (>= 5000000 VND): {high_revenue_days} ngày')