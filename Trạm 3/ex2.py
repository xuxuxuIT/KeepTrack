def student_report(name, *scores, **info):
    print(f"Học sinh: {name}")
    total_subjects= len(scores)

    if total_subjects > 0:
        averages= sum(scores)/ total_subjects
        print(f"Đã học: {total_subjects} môn")
        print(f"Điểm trung bình: {averages: .2f}")
    else:
        print("Chưa có dữ liệu điểm số")
    if info:
        print("Thông tin bổ sung")
        for key, value in info.items():
            print(f"{key} - {value}")
student_report("Phạm Như Linh",8,9,8,class_name= "12A5", age=22,school="THPT")