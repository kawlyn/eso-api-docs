+++
title = "GetCurrentChainedAbility"
api_version = "101051"
category = "General"
+++

# GetCurrentChainedAbility

Returns the ID of the chained ability associated with the given ability ID and caster unit tag.

## Signature

```lua
GetCurrentChainedAbility(abilityId, casterUnitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability. |
| casterUnitTag | string | The unit tag of the caster. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| chainedAbilityId | integer | The ID of the chained ability. |

## Example

```lua
local costAbility = GetCurrentChainedAbility(abilityId)
