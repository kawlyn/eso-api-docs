+++
title = "StartBackgroundListFilter"
api_version = "101051"
category = "General"
+++

# StartBackgroundListFilter

Initiates a background filtering operation for a specific search task ID.

## Signature

```lua
StartBackgroundListFilter(*integer* _taskId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the search task to filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
for _, searchTaskId in pairs(contextSearch.inProgressSearchTasks) do
    StartBackgroundListFilter(searchTaskId)
end
