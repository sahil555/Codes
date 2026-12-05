import time

start = time.perf_counter()

# --- Code to measure goes here ---
for _ in range(100000000):
    pass

end = time.perf_counter()

# Calculate elapsed time in milliseconds
elapsed_ms = (end - start) * 1000
print(f"Elapsed time: {elapsed_ms:.4f} ms")

