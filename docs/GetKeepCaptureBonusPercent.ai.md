+++
title = "GetKeepCaptureBonusPercent"
api_version = "101051"
category = "General"
+++

# GetKeepCaptureBonusPercent

Returns the capture bonus percentage for a keep.

## Signature

```lua
GetKeepCaptureBonusPercent(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| keepCaptureBonusPercent | integer | The capture bonus percentage. |

## Example

```lua
local pointBonus = GetKeepCaptureBonusPercent(keepId, battlegroundContext)
if pointBonus > 0 then
    local pointBonusText = zo_strformat(KEEP_CAPTURE_BONUS_VALUE_FORMAT, pointBonus)
end
