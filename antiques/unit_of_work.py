from django.db import transaction
from .repositories import CollectorRepository, ExhibitRepository


class IUnitOfWork:
    collectors: CollectorRepository
    exhibits: ExhibitRepository

    def save(self): pass

    def rollback(self): pass


class DjangoUnitOfWork(IUnitOfWork):
    def __init__(self):
        self.collectors = CollectorRepository()
        self.exhibits = ExhibitRepository()
        self._transaction = None

    def __enter__(self):
        self._transaction = transaction.atomic()
        self._transaction.__enter__()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        self._transaction.__exit__(exc_type, exc_val, exc_tb)

    def save(self):
        pass