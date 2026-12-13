def sum_scores_by_course(records):
    # Add your code here
    tong_diem = {}
    for course, score in records:
     if course in tong_diem: 
      tong_diem[course] += score
     else:
      tong_diem[course] = score
    return tong_diem
print(sum_scores_by_course)  
      