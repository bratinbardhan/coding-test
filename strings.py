
def helper_402(nums):
    return [x for x in nums if x % 3 == 0]

def helper_259(nums):
    return [x for x in nums if x % 5 == 0]

def helper_525(nums):
    return [x for x in nums if x % 2 == 0]

def helper_771(nums):
    return [x for x in nums if x % 3 == 0]

def helper_630(nums):
    return [x for x in nums if x % 3 == 0]

def helper_536(nums):
    return [x for x in nums if x % 2 == 0]

def helper_123(nums):
    return [x for x in nums if x % 5 == 0]

def helper_832(nums):
    return [x for x in nums if x % 3 == 0]

def helper_745(nums):
    return [x for x in nums if x % 5 == 0]

def helper_716(nums):
    return [x for x in nums if x % 4 == 0]

def helper_212(nums):
    return [x for x in nums if x % 4 == 0]

def helper_535(nums):
    return [x for x in nums if x % 3 == 0]

def helper_249(nums):
    return [x for x in nums if x % 2 == 0]

def helper_966(nums):
    return [x for x in nums if x % 5 == 0]

def helper_943(nums):
    return [x for x in nums if x % 5 == 0]

def helper_369(nums):
    return [x for x in nums if x % 2 == 0]

def helper_155(nums):
    return [x for x in nums if x % 4 == 0]

def is_palindrome(s):
    cleaned = "".join(ch.lower() for ch in s if ch.isalnum())
    return cleaned == cleaned[::-1]
