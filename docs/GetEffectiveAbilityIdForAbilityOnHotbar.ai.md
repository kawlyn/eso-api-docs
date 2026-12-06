+++
title = "GetEffectiveAbilityIdForAbilityOnHotbar"
api_version = "101051"
category = "General"
+++

# GetEffectiveAbilityIdForAbilityOnHotbar

Returns the effective ability ID for a given ability ID and hotbar category.

## Signature

```lua
GetEffectiveAbilityIdForAbilityOnHotbar(*integer* _abilityId_, *[HotBarCategory|#HotBarCategory]:nilable* _hotbarCategory_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID to look up. |
| hotbarCategory | [HotBarCategory|#HotBarCategory]:nilable | The hotbar category to look up, or nil. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| effectiveAbilityId | integer | The effective ability ID. |

## Example

```lua
local effectiveId = GetEffectiveAbilityIdForAbilityOnHotbar(12345, HOTBAR_CATEGORY_MAIN)
