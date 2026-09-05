# Copyright (c) 2026 zyros-dev

type JsonValue = str | int | float | bool | list[JsonValue] | dict[str, JsonValue] | None
type JsonObject = dict[str, JsonValue]


type StateData = JsonObject
