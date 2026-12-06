+++
title = "GetCraftedAbilityIcon"
api_version = "101051"
category = "General"
+++

# GetCraftedAbilityIcon

Returns the icon texture for a specific crafted ability ID.

## Signature

```lua
GetCraftedAbilityIcon(integer craftedAbilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| craftedAbilityId | integer | The ID of the crafted ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture name for the ability. |

## Example

```lua
local icon = GetCraftedAbilityIcon(craftedAbilityId)
