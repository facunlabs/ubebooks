import secrets
import string


def generate_public_id(prefix="inv_", length=22):
    """
    Generates a secure, lowercase Stripe-style public ID.
    Example: inv_gql9naz3w8p0xy7urd1bfk
    """
    alphabet = string.ascii_lowercase + string.digits  # a-z, 0-9
    token = "".join(secrets.choice(alphabet) for _ in range(length))
    return f"{prefix}{token}"
