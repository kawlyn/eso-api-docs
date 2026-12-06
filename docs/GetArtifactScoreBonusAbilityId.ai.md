+++
title = "GetArtifactScoreBonusAbilityId"
api_version = "101051"
category = "General"
+++

# GetArtifactScoreBonusAbilityId

Returns the ability ID for a specific artifact score bonus based on alliance, objective type, and index.

## Signature

```lua
GetArtifactScoreBonusAbilityId([Alliance|#Alliance] alliance, [ObjectiveType|#ObjectiveType] artifactType, luaindex index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | Alliance | The alliance to query. |
| artifactType | ObjectiveType | The type of artifact objective. |
| index | luaindex | The index of the bonus ability. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| abilityId | integer | The ability ID of the bonus. |

## Example

```lua
local abilityId = GetArtifactScoreBonusAbilityId(GetUnitAlliance("player"), OBJECTIVE_ARTIFACT_DEFENSIVE, 1)
local abilityName = GetAbilityName(abilityId)
