+++
title = "GetBackgroundListFilterResult64"
api_version = "101051"
category = "General"
+++

# GetBackgroundListFilterResult64

Retrieves a 64-bit identifier for a specific result within a background list filter task.

## Signature

```lua
GetBackgroundListFilterResult64(*integer* _taskId_, *luaindex* _resultIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the background list filter task. |
| resultIndex | luaindex | The index of the result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value | id64 | The 64-bit identifier of the result. |

## Example

```lua
for filterResultIndex = 1, GetNumBackgroundListFilterResults(taskId) do
    local primaryKey64 = GetBackgroundListFilterResult64(taskId, filterResultIndex)
end
