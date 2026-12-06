+++
title = "GetKillingAttackerBattlegroundTeam"
api_version = "101051"
category = "General"
+++

# GetKillingAttackerBattlegroundTeam

Returns the battleground team associated with a specific killing attacker index.

## Signature

```lua
GetKillingAttackerBattlegroundTeam(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the killing attacker. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | [BattlegroundTeam|#BattlegroundTeam] | The battleground team. |

## Example

```lua
local battlegroundTeam = GetKillingAttackerBattlegroundTeam(attackInfo.index)
