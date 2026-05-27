import hashlib

class BloomFilter:
    def __init__(self, size: int = 1000000, num_hashes: int = 5):
        self.size = size
        self.num_hashes = num_hashes



        self.bit_array = bytearray((size + 7) // 8)

    def _get_hashes(self, item: str) -> list:
        hashes = []
        encoded_item = item.encode('utf-8')
        
        for i in range(self.num_hashes):
            salt = str(i).encode('utf-8')
            h = int(hashlib.md5(encoded_item + salt).hexdigest(), 16)
            hashes.append(h % self.size)
            
        return hashes

    def add(self, item: str) -> None:  
        if not isinstance(item, str) or not item.strip():
            return    
        
        for h in self._get_hashes(item):
            byte_idx = h // 8
            bit_idx = h % 8
            self.bit_array[byte_idx] |= (1 << bit_idx)

    def check(self, item: str) -> bool:
        if not isinstance(item, str) or not item.strip():
            return True   
        
        for h in self._get_hashes(item):
            byte_idx = h // 8
            bit_idx = h % 8
            if not (self.bit_array[byte_idx] & (1 << bit_idx)):
                # missing in filter
                return False
                
        return True


def check_password_uniqueness(bloom_filter: BloomFilter, passwords: list) -> dict:
    
    
    if not isinstance(passwords, list):
        raise TypeError("Вхідні дані мають бути списком.")

    results = {}
    
    for pwd in passwords:
        if not isinstance(pwd, str) or not pwd.strip():
            results[str(pwd)] = "Wrong or empty pwd"
            continue
            
        is_used = bloom_filter.check(pwd)
        
        if is_used:
            results[pwd] = "Used"
        else:
            results[pwd] = "Unique"
            
    return results


if __name__ == "__main__":
    
    bloom = BloomFilter(size=1000, num_hashes=3)

    existing_passwords = ["password123", "admin123", "qwerty123"]
    for password in existing_passwords:
        bloom.add(password)
    
    new_passwords_to_check = ["password123", "newpassword", "admin123", "guest"]
    results = check_password_uniqueness(bloom, new_passwords_to_check)

    for password, status in results.items():
        print(f"Пароль '{password}' - {status}.")