+++
title = "GetCompanionPassivePerkAbilityId"
api_version = "101051"
category = "General"
+++

# GetCompanionPassivePerkAbilityId

Returns the ability ID associated with the passive perk of the specified companion.

## Signature

```lua
GetCompanionPassivePerkAbilityId(integer companionId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| companionId | integer | The ID of the companion. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID of the passive perk. |

## Example

```lua
local abilityId = GetCompanionPassivePerkAbilityId(companionId)
