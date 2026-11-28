# The pattern to copy (every class uses it)

    from shared.errors import ValidationError, IllegalStateError

    class Example:
        def __init__(self, name, price):
            if not name or not name.strip():
                raise ValidationError("name cannot be empty")      # check first
            if price < 0:
                raise ValidationError("price cannot be negative")
            self.__name = name.strip()          # two underscores = private
            self.__price = price
            self.__status = "Draft"

        @property
        def name(self):                         # outside code can READ it
            return self.__name

        def submit(self):                       # change status only in allowed steps
            if self.__status != "Draft":
                raise IllegalStateError("only a Draft can be submitted")
            self.__status = "Submitted"

Remember:
- Check the value BEFORE you store it.
- Do not give outside code a way to set a private value to something bad.
- Things we can calculate (shortage, line total, total cost) are methods. Do not store them.
- Never print inside a class or a service.
