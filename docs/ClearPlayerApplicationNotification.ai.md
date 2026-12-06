+++
title = "ClearPlayerApplicationNotification"
api_version = "101051"
category = "General"
+++

# ClearPlayerApplicationNotification

Removes a player application notification from the UI.

## Signature

```lua
ClearPlayerApplicationNotification(luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the notification to clear. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local index = 1
ClearPlayerApplicationNotification(index)
