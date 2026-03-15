# access_control.py

# Decorator for logging
def audit_log(func):
    def wrapper(*args, **kwargs):
        print("Authorization Started")
        result = func(*args, **kwargs)
        print("Authorization Completed")
        return result
    return wrapper


# Compute access level
def compute_access_level(control, favorite_artist):
    return control * 3 + len(favorite_artist)


# Validate access
@audit_log
def validate_access(level, control):
    threshold = control * 5
    if level >= threshold:
        return "ACCESS GRANTED"
    else:
        return "ACCESS DENIED"