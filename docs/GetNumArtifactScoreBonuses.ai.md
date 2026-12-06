+++
title = "GetNumArtifactScoreBonuses"
api_version = "101051"
category = "General"
+++

# GetNumArtifactScoreBonuses

Returns the number of artifact score bonuses for a specific alliance and objective type.

## Signature

```lua
GetNumArtifactScoreBonuses(*[Alliance|#Alliance]* _alliance_, *[ObjectiveType|#ObjectiveType]* _artifactType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| alliance | Alliance | The alliance to check. |
| artifactType | ObjectiveType | The type of artifact objective. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numBonuses | integer | The number of artifact score bonuses. |

## Example

```lua
local count = GetNumArtifactScoreBonuses(GetUnitAlliance("player"), OBJECTIVE_ARTIFACT_DEFENSIVE)
