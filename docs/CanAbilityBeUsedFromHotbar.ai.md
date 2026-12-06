+++
title = "CanAbilityBeUsedFromHotbar"
api_version = "101051"
category = "General"
+++

# CanAbilityBeUsedFromHotbar

Determines whether the specified ability can be used from the specified hotbar category.

## Signature

```lua
CanAbilityBeUsedFromHotbar(*integer* _abilityId_, *[HotBarCategory|#HotBarCategory]* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |
| hotbarCategory | [HotBarCategory|#HotBarCategory] | The category of the hotbar slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeUsed | bool | True if the ability can be used from the hotbar category, otherwise false. |

## Example

```lua
local canUse = CanAbilityBeUsedFromHotbar(12345, HOTBAR_CATEGORY_MAIN)
