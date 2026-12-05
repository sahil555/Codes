import time

def timer_calc(func):
    def mini_process(**kwargs):
        start_time = time.time()
        result = func(**kwargs)
        print(f"EXECUTION TIME : { time.time() - start_time}")
        return result
    return mini_process


@timer_calc
def execution_task(iteration: int=100):
    for i in range(1,iteration):
        time.sleep(i//100)
    print(f"execution task")


if __name__ == "__main__":
    execution_task()