from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class EndpointCreationType(Enum):
    LocalDocker = 1
    Agent = 2

    def __str__(self):
        return self.name

    @staticmethod
    def from_string(s):
        try:
            return EndpointCreationType[s]
        except KeyError:
            raise ValueError()


@dataclass
class EndpointCreationRequest:
    name: str = ""
    type: EndpointCreationType = EndpointCreationType.LocalDocker
    url: str | None = None
    tagIds: list[int] = field(default_factory=list)
    groupId: int = 0


@dataclass
class DeploymentRequest:
    name: str = ""
    compose: str = ""
    configs: dict[str, str] = field(default_factory=dict)
    secrets: dict[str, str] = field(default_factory=dict)
    variables: dict[str, str] = field(default_factory=dict)
