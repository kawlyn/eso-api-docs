+++
title = "ClearForceDisabledAddOnNotification"
api_version = "101051"
category = "General"
+++

# ClearForceDisabledAddOnNotification

Clears the force-disabled notification for a specific add-on.

## Signature

```lua
ClearForceDisabledAddOnNotification(luaindex disabledAddonIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| disabledAddonIndex | luaindex | The index of the add-on for which to clear the force-disabled notification. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local disabledAddonIndex = 42
ClearForceDisabledAddOnNotification(disabledAddonIndex)
