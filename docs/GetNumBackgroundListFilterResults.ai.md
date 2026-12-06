+++
title = "GetNumBackgroundListFilterResults"
api_version = "101051"
category = "General"
+++

# GetNumBackgroundListFilterResults

Returns the number of background list filter results for a specified task ID.

## Signature

```lua
GetNumBackgroundListFilterResults(*integer* _taskId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the task to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numResults | integer | The number of filter results for the specified task. |

## Example

```lua
local taskId = 1
for filterResultIndex = 1, GetNumBackgroundListFilterResults(taskId) do
    -- Process result
end
