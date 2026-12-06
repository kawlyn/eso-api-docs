+++
title = "AddBackgroundListFilterEntry64"
api_version = "101051"
category = "General"
+++

# AddBackgroundListFilterEntry64

Adds a 64-bit identifier to a background search task.

## Signature

```lua
AddBackgroundListFilterEntry64(integer taskId, id64 value)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the background search task. |
| value | id64 | The 64-bit identifier to add to the filter. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local searchTaskId = 1
local primaryKey = 12345678901234567890
AddBackgroundListFilterEntry64(searchTaskId, primaryKey)
