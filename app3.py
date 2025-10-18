def delete_task(task_index):
    if 0 <= task_index < len(tasks):
        removed = tasks.pop(task_index)
        print(f"Đã xóa công việc: {removed}")
    else:
        print("Chỉ số không hợp lệ!")
