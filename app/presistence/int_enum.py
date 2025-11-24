from sqlalchemy import TypeDecorator, Integer


class IntEnum(TypeDecorator):
    impl = Integer
    cache_ok = True

    def __init__(self, enum_type, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.enum_type = enum_type  # 保存传入的枚举类

    def process_bind_param(self, value, dialect):
        if value is None:
            return None
        if isinstance(value, self.enum_type):
            return value.value
        elif isinstance(value, int):
            return value
        return value

    def process_result_value(self, value, dialect):
        if value is None:
            return None
        return self.enum_type(value)
