+++
title = "GetKeepScoreBonusAbilityId"
api_version = "101051"
category = "General"
+++

# GetKeepScoreBonusAbilityId

Returns the ability ID for a keep score bonus entry.

## Signature

```lua
GetKeepScoreBonusAbilityId(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | Selects a keep score bonus entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | Returns the ability ID for the keep score bonus. |

## Example

```lua
local abilityId = GetKeepScoreBonusAbilityId(index)
local name = GetAbilityName(abilityId)
local icon = GetAbilityIcon(abilityId)
local description = GetAbilityDescription(abilityId)
return name, icon, description
