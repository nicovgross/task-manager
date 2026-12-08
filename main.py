import pandas as pd

def add_task(df, task):
    df.loc[len(df)] = [len(df) + 1, task]
    df.to_json("task.json", orient="records", indent=4)

def remove_task(df, task_id):
    df = df[(df['id'] != task_id)]
    df.loc[df['id'] > task_id, 'id'] -= 1
    df.to_json("task.json", orient="records", indent=4)

def list_tasks(df):
    tasks = df["name"].tolist()
    ids = df["id"].tolist()
    for i in range(len(df)):
        print(f"{ids[i]}. {tasks[i]}")

def main():
    while True:
        df = pd.read_json("task.json")
        df.reset_index(drop=True)
        
        action = input(">>> ")

        if action == 'q':
            break

        if action == 'a':
            task = input("Task name: ")
            add_task(df, task)

        if action == 'r':
            task_id = int(input("Task id to be removed; "))
            remove_task(df, task_id)

        if action == 'l':
            list_tasks(df)

if __name__ == "__main__":
    main()