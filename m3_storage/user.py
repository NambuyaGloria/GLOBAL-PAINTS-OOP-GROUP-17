"""
User          OWNER: Member 3          BUILD ROUND: 2

WHAT IT IS:
    A staff member (the person who prepares, approves or receives things). OPTIONAL: not in the database design. Keep it or delete it as a group.

WHAT TO STORE (attributes, make them private):
    user_id   - unique number
    username  - the name
    role      - a Role object

WHAT IT MUST DO (methods):
    get_details()  - return username and role as text

RULES (raise an error if broken):
    - username cannot be empty
    - role must be a Role object

USES: Role
USED BY: nobody yet
WRITE TESTS IN: m3_storage/test_storage.py
"""


class User:

    def __init__(self, user_id, username, role):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_details(self):
        # TODO: return username and role as text
        pass
