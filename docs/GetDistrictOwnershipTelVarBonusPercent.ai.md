+++
title = "GetDistrictOwnershipTelVarBonusPercent"
api_version = "101051"
category = "General"
+++

# GetDistrictOwnershipTelVarBonusPercent

Calculates the percentage bonus for district ownership based on the keep ID and battleground context.

## Signature

```lua
GetDistrictOwnershipTelVarBonusPercent(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| districtOwnershipTelVarBonusPercent | integer | The district ownership Tel Var bonus percentage. |

## Example

```lua
local telVarBonus = GetDistrictOwnershipTelVarBonusPercent(keepId, battlegroundContext)
