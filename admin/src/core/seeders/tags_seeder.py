from src.core.factories.tag_factory import TagFactory


def run():
    TagFactory.create_batch(60)
