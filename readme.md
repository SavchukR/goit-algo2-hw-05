# Task 1

Пароль 'password123' - Used.  
Пароль 'newpassword' - Unique.  
Пароль 'admin123' - Used.  
Пароль 'guest' - Unique.  

# Task 2

Sample: 
```
Loaded 29553 Ips

Exact
Unique 28.0
Time 0.00555             
Memory 2824 bytes


HyperLogLog
Unique 28.023953075428718
Time 1.27289             
Memory 17007 bytes 
```
> Note я навіть змешнив частоту процесоря щоб якось добитись порівняння але set( )швидше

якщо закоментувати і викликати  generate_test_data
то можна отримати результат де буде кращий HyperLogLog по пам'яті

``` python
#ips = load_ip_addresses(log_file)
ips = generate_test_data(total_items=10_000_000, unique_limit=3_000_000)
```

```sample
Generating 10,000,000 items...
Data generated in 10.22 seconds.

Loaded 10000000 Ips

Exact
Unique 2893069.0
Time 2.52583             
Memory 201326856 bytes


HyperLogLog
Unique 2881815.9158330876
Time 75.51302            
Memory 17007 bytes
```