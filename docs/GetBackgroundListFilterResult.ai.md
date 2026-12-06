+++
title = "GetBackgroundListFilterResult"
api_version = "101051"
category = "General"
+++

# GetBackgroundListFilterResult

Retrieves filter results for a background list task, returning four keys used for indexing.

## Signature

```lua
GetBackgroundListFilterResult(integer taskId, luaindex resultIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The task identifier. |
| resultIndex | luaindex | The index of the result to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| value1 | integer | The first key. |
| value2 | integer | The second key. |
| value3 | integer | The third key. |
| value4 | integer | The fourth key. |

## Example

```lua
for filterResultIndex = 1, GetNumBackgroundListFilterResults(taskId) do
    local primaryKey, secondaryKey, tertiaryKey, quaternaryKey = GetBackgroundListFilterResult(taskId, filterResultIndex)
end
