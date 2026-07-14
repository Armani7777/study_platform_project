from __future__ import annotations

from rest_framework.exceptions import APIException
from rest_framework.status import HTTP_409_CONFLICT


class WorkflowConflict(APIException):
    status_code = HTTP_409_CONFLICT
    default_detail = "This operation conflicts with existing academic data."
    default_code = "workflow_conflict"

    def __init__(self, detail=None, conflicts=None):
        payload = detail if detail is not None else self.default_detail
        if conflicts is not None:
            payload = {"detail": payload, "conflicts": conflicts}
        super().__init__(detail=payload)
