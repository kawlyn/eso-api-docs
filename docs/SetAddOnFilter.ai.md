+++
title = "SetAddOnFilter"
api_version = "101051"
category = "General"
+++

# SetAddOnFilter

Sets the AddOn filter to the specified string, typically used to display AddOns for a specific character.

## Signature

```lua
SetAddOnFilter(string settingFilter)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| settingFilter | string | The filter string to apply. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local filter = CreateAddOnFilter("CharacterName")
AddOnManager:SetAddOnFilter(filter)
