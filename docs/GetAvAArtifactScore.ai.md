+++
title = "GetAvAArtifactScore"
api_version = "101051"
category = "General"
+++

# GetAvAArtifactScore

Retrieves the score for a specific campaign artifact objective, indicating which alliance holds the objective and the number of enemy-held artifacts.

## Signature

```lua
GetAvAArtifactScore(*integer* _campaignId_, *[Alliance|#Alliance]* _alliance_, *[ObjectiveType|#ObjectiveType]* _artifactType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| campaignId | integer | The ID of the campaign. |
| alliance | [Alliance|#Alliance] | The alliance to check. |
| artifactType | [ObjectiveType|#ObjectiveType] | The type of artifact objective. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| allOwnHeld | bool | Indicates if the specified alliance holds the objective. |
| enemyHeld | integer | The number of enemy-held artifacts. |

## Example

```lua
local _, enemyScrollsHeld = GetAvAArtifactScore(CAMPAIGN_BONUSES_GAMEPAD.campaignId, GetUnitAlliance("player"), OBJECTIVE_ARTIFACT_DEFENSIVE)
