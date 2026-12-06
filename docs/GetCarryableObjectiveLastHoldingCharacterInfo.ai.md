+++
title = "GetCarryableObjectiveLastHoldingCharacterInfo"
api_version = "101051"
category = "General"
+++

# GetCarryableObjectiveLastHoldingCharacterInfo

Returns information about the character who last held a specific objective on a keep.

## Signature

```lua
GetCarryableObjectiveLastHoldingCharacterInfo(*integer* _keepId_, *integer* _objectiveId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| objectiveId | integer | The ID of the objective. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rawCharacterName | string | The raw character name. |
| displayName | string | The display name. |
| classId | integer | The class ID. |

## Example

No examples found in call sites.
