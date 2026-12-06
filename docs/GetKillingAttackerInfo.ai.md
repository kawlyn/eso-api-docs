+++
title = "GetKillingAttackerInfo"
api_version = "101051"
category = "General"
+++

# GetKillingAttackerInfo

Retrieves detailed information about the attacker associated with a specific killing attack index.

## Signature

```lua
GetKillingAttackerInfo(*luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the killing attack. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| attackerRawName | string | The raw name of the attacker. |
| attackerChampionPoints | integer | The champion points of the attacker. |
| attackerLevel | integer | The level of the attacker. |
| attackerAvARank | integer | The average rank of the attacker. |
| isPlayer | bool | True if the attacker is a player. |
| isBoss | bool | True if the attacker is a boss. |
| alliance | [Alliance|#Alliance] | The alliance of the attacker. |
| minionName | string | The name of the minion. |
| attackerDisplayName | string | The display name of the attacker. |

## Example

```lua
local attackerRawName, attackerChampionPoints, attackerLevel, attackerAvARank, isPlayer, isBoss, alliance, minionName, attackerDisplayName = GetKillingAttackerInfo(attackInfo.index)
