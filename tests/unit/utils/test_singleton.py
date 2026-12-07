from league_of_quests.utils.singleton import SingletonMeta


def test_singleton():
    class SingletonClass(metaclass=SingletonMeta):
        def __init__(self, value):
            self.value = value

    instance1 = SingletonClass(10)
    instance2 = SingletonClass(20)

    assert instance1 is instance2
    assert instance1.value == 10
    assert instance2.value == 10