import pandas as pd

def add_task(df, task):
    df.loc[len(df)] = task

    df.to_json("task.json", orient="records", indent=4)

def list_tasks(df):
    tasks = df["name"].tolist()
    for task in tasks:
        print(task)

def main():
    while True:
        df = pd.read_json("task.json")
        df.reset_index(drop=True)
        
        print(">>> ", end="")
        action = input("")

        if action == 'q':
            break

        if action == 'a':
            task = input("Task name: ")
            add_task(df, task)

        if action == 'l':
            list_tasks(df)

if __name__ == "__main__":
    main()