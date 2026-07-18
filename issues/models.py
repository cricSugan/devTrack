

from abc import ABC, abstractmethod

class BaseEntity(ABC):
    @abstractmethod
    def validate(self):
        pass

    def to_dict(self):
        return {
            key: value
            for key, value in self.__dict__.items()
        }

class Reporter(BaseEntity):
    def __init__(self, id, name,email,team):
        self.id = id
        self.name = name
        self.email = email
        self.team = team


    def validate(self):

        if not self.name:
            raise ValueError ('name is empty, please enter the name')
        if "@" not in self.email:
            raise ValueError('invalid email')


class Issue(BaseEntity):

    def __init__(self, id, title, description, status, priority, reporter_id):
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id

    def validate(self):
        if not self.title:
            raise ValueError ('title of the issue is mandatory')

        if not self.description:
            raise ValueError ('description of the issue is mandatory')

        if self.status not in ['open','in_progress','resolved','closed']:
            raise ValueError ('Invalid Status')

        if self.priority not in ['low','medium','high','critical']:
            raise ValueError ('Invalid Priority')

        if not self.reporter_id:
            raise ValueError ('reporter_id of the issue is mandatory')


    def describe(self):
        return f"{self.title} [{self.priority}]"


class CriticalIssue(Issue):

    def describe(self):
        return (f"[CRITICAL] {self.title} - Needs Immediate Attention")

class LowPriorityIssue(Issue):

    def describe(self):
        return (f"[NORMAL] {self.title} - not Immediage but needs attention")
