+++
title = "GetAbilityProgressionRankFromAbilityId"
api_version = "101051"
category = "General"
+++

# GetAbilityProgressionRankFromAbilityId

Returns the progression rank for a given ability ID, or nil if the skill has not been purchased.

## Signature

```lua
GetAbilityProgressionRankFromAbilityId(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the ability to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rank | integer:nilable | The current rank of the ability, or nil if the skill has not been purchased. |

## Example

```lua
local abilityId = 12345
local rank = GetAbilityProgressionRankFromAbilityId(abilityId)
