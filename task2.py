import json
import time
import random
import tracemalloc
from datasketch import HyperLogLog

def load_ip_addresses(file_path):
    ip_addresses = []
    with open(file_path, 'r', encoding='utf-8') as file:
        for line in file:
            try:
                log_entry = json.loads(line.strip())
                if 'remote_addr' in log_entry:
                    ip_addresses.append(log_entry['remote_addr'])
            except json.JSONDecodeError:
                continue
    return ip_addresses

def exact_count(ip_addresses):
    tracemalloc.start()
    start_time = time.time()
    unique_ips = set(ip_addresses)
    execution_time = time.time() - start_time
    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return len(unique_ips), execution_time, peak_memory

def approximate_count_hll(ip_addresses, p=14):
    tracemalloc.start()
    start_time = time.time()
    hll = HyperLogLog(p=p)
    for ip in ip_addresses:
        # HyperLogLog encoding
        hll.update(ip)
    
    execution_time = time.time() - start_time
    _, peak_memory = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return hll.count(), execution_time, peak_memory


def generate_test_data(total_items=10_000_000, unique_limit=3_000_000):
    print(f"Generating {total_items:,} items...")
    start = time.time()
    data = [str(random.randint(1, unique_limit)) for _ in range(total_items)]
    print(f"Data generated in {time.time() - start:.2f} seconds.\n")
    return data

if __name__ == "__main__":
    log_file = "lms-stage-access.log"
    
    ips = load_ip_addresses(log_file)
    #ips = generate_test_data(total_items=10_000_000, unique_limit=3_000_000)

    print(f"Loaded {len(ips)} Ips\n")

    exact_result, exact_time, exact_mem = exact_count(ips)

    ips_encoded = [ip.encode('utf-8') for ip in ips]
    
    hll_result, hll_time, hll_mem = approximate_count_hll(ips_encoded)

    print(f"Exact")
    print(f"Unique {float(exact_result)}")
    print(f"Time {exact_time:<20.5f}")
    print(f"Memory {exact_mem} bytes")
    print(f"\n")
    print(f"HyperLogLog")
    print(f"Unique {float(hll_result)}")
    print(f"Time {hll_time:<20.5f}")
    print(f"Memory {hll_mem} bytes")