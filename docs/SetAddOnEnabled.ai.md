+++
title = "SetAddOnEnabled"
api_version = "101051"
category = "General"
+++

# SetAddOnEnabled

Enables or disables an addon at the specified index.

## Signature

```lua
SetAddOnEnabled(*luaindex* _addOnIndex_, *bool* _enabled_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| addOnIndex | luaindex | The index of the addon to enable or disable. |
| enabled | bool | True to enable the addon, false to disable it. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
AddOnManager:SetAddOnEnabled(1, true)
