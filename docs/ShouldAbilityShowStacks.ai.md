+++
title = "ShouldAbilityShowStacks"
api_version = "101051"
category = "General"
+++

# ShouldAbilityShowStacks

Determines whether stack information should be displayed for a specific ability.

## Signature

```lua
ShouldAbilityShowStacks(abilityId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldShowStacks | bool | True if stacks should be shown, false otherwise. |

## Example

```lua
local showStacks = ShouldAbilityShowStacks(12345)
