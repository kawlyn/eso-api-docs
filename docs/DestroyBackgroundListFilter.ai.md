+++
title = "DestroyBackgroundListFilter"
api_version = "101051"
category = "General"
+++

# DestroyBackgroundListFilter

Destroys a background list filter for a specific task ID.

## Signature

```lua
DestroyBackgroundListFilter(taskId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the search task to destroy. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
for _, searchTaskId in pairs(contextSearch.inProgressSearchTasks) do
    DestroyBackgroundListFilter(searchTaskId)
end
