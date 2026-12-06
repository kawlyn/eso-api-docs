+++
title = "GetCompanionAbilityRankRequired"
api_version = "101051"
category = "General"
+++

# GetCompanionAbilityRankRequired

Returns the rank required for a specific companion ability ID.

## Signature

```lua
GetCompanionAbilityRankRequired(*integer* _abilityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ID of the companion ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rankRequired | luaindex | The rank required for the ability. |

## Example

```lua
local abilityId = 12345
local rankRequired = GetCompanionAbilityRankRequired(abilityId)
