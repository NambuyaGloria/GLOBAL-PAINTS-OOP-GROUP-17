"""
Role          OWNER: Member 3          BUILD ROUND: 1

WHAT IT IS:
    A job title for staff, e.g. Store Keeper.

WHAT TO STORE (attributes, make them private):
    role_id    - unique number
    role_name  - e.g. Store Keeper

WHAT IT MUST DO (methods):
    get_role_name()  - return the role name

RULES (raise an error if broken):
    - role name cannot be empty

USES: nothing
USED BY: User
WRITE TESTS IN: m3_storage/test_storage.py
"""


class Role:

    def __init__(self, role_id, role_name):
        # TODO: store each attribute as private and check the rules.
        pass

    def get_role_name(self):
        # TODO: return the role name
        pass
