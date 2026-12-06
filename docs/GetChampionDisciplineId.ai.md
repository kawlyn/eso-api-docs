+++
title = "GetChampionDisciplineId"
api_version = "101051"
category = "General"
+++

# GetChampionDisciplineId

Returns the unique ID of the champion discipline at the specified index.

## Signature

```lua
GetChampionDisciplineId(*luaindex* _disciplineIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineIndex | luaindex | The index of the champion discipline. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| disciplineId | integer | The unique ID of the champion discipline. |

## Example

```lua
for i = 1, GetNumChampionDisciplines() do
    local disciplineId = GetChampionDisciplineId(i)
end
