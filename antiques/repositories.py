from abc import ABC, abstractmethod
from typing import List, Optional
from .models import AntiqueExhibit, Collector


# --- Interfaces ---

class IRepository(ABC):
    @abstractmethod
    def get_all(self): pass

    @abstractmethod
    def get_by_id(self, id: int): pass

    @abstractmethod
    def add(self, entity): pass

    @abstractmethod
    def delete(self, id: int): pass


class IExhibitRepository(IRepository):
    @abstractmethod
    def get_by_collector(self, collector_id: int): pass


# --- Implementations ---

class CollectorRepository(IRepository):
    def get_all(self) -> List[Collector]:
        return list(Collector.objects.all())

    def get_by_id(self, id: int) -> Optional[Collector]:
        return Collector.objects.filter(id=id).first()

    def add(self, collector: Collector):
        collector.save()

    def delete(self, id: int):
        Collector.objects.filter(id=id).delete()


class ExhibitRepository(IExhibitRepository):
    def get_all(self) -> List[AntiqueExhibit]:
        return list(AntiqueExhibit.objects.all())

    def get_by_id(self, id: int) -> Optional[AntiqueExhibit]:
        return AntiqueExhibit.objects.filter(id=id).first()

    def add(self, exhibit: AntiqueExhibit):
        exhibit.save()

    def delete(self, id: int):
        AntiqueExhibit.objects.filter(id=id).delete()

    def get_by_collector(self, collector_id: int) -> List[AntiqueExhibit]:
        return list(AntiqueExhibit.objects.filter(collector_id=collector_id))